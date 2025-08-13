"""Federated learning coordination logic."""

import asyncio
import time
from datetime import datetime
from typing import Any

from loguru import logger

from freshlens.config import get_config
from freshlens.data.exceptions import NetworkError
from freshlens.interfaces.fl_client import IFLClient
from freshlens.interfaces.model_registry import IModelRegistry
from freshlens.logic.feedback_handler import FeedbackHandler


class FLCoordinator:
    """Coordinates federated learning operations."""

    def __init__(
        self,
        fl_client: IFLClient,
        model_registry: IModelRegistry,
        feedback_handler: FeedbackHandler,
    ) -> None:
        """Initialize FL coordinator."""
        self.config = get_config()
        self.fl_client = fl_client
        self.model_registry = model_registry
        self.feedback_handler = feedback_handler
        
        # FL state
        self.current_round = 0
        self.last_update_time: datetime | None = None
        self.is_participating = False
        self.participation_enabled = self.config.fl_enabled and not self.config.offline_only
        
        # Background task
        self._background_task: asyncio.Task | None = None
        
        logger.info(f"FL Coordinator initialized: participation={self.participation_enabled}")

    async def start(self) -> None:
        """Start federated learning coordination."""
        if not self.participation_enabled:
            logger.info("FL participation disabled")
            return
        
        if self._background_task and not self._background_task.done():
            logger.warning("FL coordinator already running")
            return
        
        logger.info("Starting FL coordination")
        self._background_task = asyncio.create_task(self._coordination_loop())

    async def stop(self) -> None:
        """Stop federated learning coordination."""
        if self._background_task:
            self._background_task.cancel()
            try:
                await self._background_task
            except asyncio.CancelledError:
                pass
        
        logger.info("FL coordination stopped")

    async def _coordination_loop(self) -> None:
        """Main coordination loop."""
        while True:
            try:
                await self._coordination_cycle()
                await asyncio.sleep(30)  # Check every 30 seconds
                
            except asyncio.CancelledError:
                logger.info("FL coordination loop cancelled")
                break
            except Exception as e:
                logger.error(f"FL coordination error: {e}")
                await asyncio.sleep(60)  # Wait longer on error

    async def _coordination_cycle(self) -> None:
        """Single coordination cycle."""
        try:
            # Check if we can participate
            if not self._can_participate():
                return
            
            # Check for new global model
            await self._check_for_model_updates()
            
            # Participate in FL round if we have feedback
            if self._should_participate():
                await self._participate_in_round()
                
        except NetworkError:
            logger.debug("Network unavailable for FL coordination")
        except Exception as e:
            logger.error(f"FL coordination cycle failed: {e}")

    def _can_participate(self) -> bool:
        """Check if we can participate in FL."""
        if not self.participation_enabled:
            return False
        
        if not self.fl_client.is_connected():
            return False
        
        return True

    def _should_participate(self) -> bool:
        """Check if we should participate in current round."""
        feedback_stats = self.feedback_handler.get_feedback_stats()
        
        # Need sufficient feedback data
        if feedback_stats.get("total_samples", 0) < 2:
            return False
        
        # Don't participate too frequently
        if self.last_update_time:
            time_since_last = datetime.now() - self.last_update_time
            if time_since_last.total_seconds() < 300:  # 5 minutes minimum
                return False
        
        return True

    async def _check_for_model_updates(self) -> None:
        """Check for and download new global models."""
        try:
            # Check if new model is available
            latest_artifact = await asyncio.get_event_loop().run_in_executor(
                None, self.fl_client.pull_global_model
            )
            
            if latest_artifact:
                logger.info(f"New global model available: {latest_artifact.version}")
                # In a full implementation, we would update the local model here
                # For MVP, we just log the availability
                
        except Exception as e:
            logger.debug(f"Model update check failed: {e}")

    async def _participate_in_round(self) -> None:
        """Participate in a federated learning round."""
        try:
            logger.info("Participating in FL round")
            start_time = time.perf_counter()
            
            # Force local training to get model delta
            model_delta = self.feedback_handler.force_training()
            if not model_delta:
                logger.warning("No model delta available for FL")
                return
            
            # Prepare metrics
            feedback_stats = self.feedback_handler.get_feedback_stats()
            metrics = {
                "accuracy": feedback_stats.get("accuracy", 0.0),
                "corrections": feedback_stats.get("corrections", 0),
                "total_samples": feedback_stats.get("total_samples", 0),
                "client_id": self.fl_client.get_client_id(),
            }
            
            # Send update to aggregator
            await asyncio.get_event_loop().run_in_executor(
                None,
                self.fl_client.send_update,
                model_delta,
                self.current_round,
                metrics,
            )
            
            # Update state
            self.current_round += 1
            self.last_update_time = datetime.now()
            self.is_participating = True
            
            duration = time.perf_counter() - start_time
            logger.info(f"FL round completed in {duration:.2f}s")
            
        except Exception as e:
            logger.error(f"FL participation failed: {e}")
            self.is_participating = False

    def enable_participation(self) -> None:
        """Enable FL participation."""
        self.participation_enabled = True
        logger.info("FL participation enabled")

    def disable_participation(self) -> None:
        """Disable FL participation."""
        self.participation_enabled = False
        logger.info("FL participation disabled")

    def get_status(self) -> dict[str, Any]:
        """Get FL coordination status."""
        return {
            "participation_enabled": self.participation_enabled,
            "is_participating": self.is_participating,
            "current_round": self.current_round,
            "last_update_time": self.last_update_time.isoformat() if self.last_update_time else None,
            "client_connected": self.fl_client.is_connected() if self.fl_client else False,
            "client_id": self.fl_client.get_client_id() if self.fl_client else None,
            "background_task_running": (
                self._background_task is not None and 
                not self._background_task.done()
            ),
        }

    def get_metrics(self) -> dict[str, Any]:
        """Get FL metrics for dashboard."""
        feedback_stats = self.feedback_handler.get_feedback_stats()
        status = self.get_status()
        
        return {
            **status,
            "feedback_stats": feedback_stats,
            "ready_for_round": self._should_participate(),
        }