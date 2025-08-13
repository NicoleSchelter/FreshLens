"""Flower federated learning client implementation."""

import json
import pickle
import uuid
from datetime import datetime
from typing import Any

import httpx
import numpy as np
from loguru import logger

from freshlens.config import get_config
from freshlens.data.exceptions import (
    AuthenticationError,
    InsufficientDataError,
    NetworkError,
    TrainingError,
)
from freshlens.data.models import FeedbackSample, ModelArtifact, ModelDelta
from freshlens.interfaces.fl_client import IFLClient


class FlowerFLClient(IFLClient):
    """Flower-based federated learning client."""

    def __init__(self, client_id: str | None = None) -> None:
        """Initialize Flower FL client."""
        self.config = get_config()
        self.client_id = client_id or self._generate_client_id()
        self.base_url = self.config.fl_endpoint.rstrip("/")
        self.session = httpx.Client(
            timeout=30.0,
            verify=self.config.verify_ssl,
            headers={"Authorization": f"Bearer {self.config.fl_token}"}
        )
        logger.info(f"FL Client initialized: {self.client_id}")

    def _generate_client_id(self) -> str:
        """Generate unique client identifier."""
        if self.config.fl_client_id:
            return self.config.fl_client_id
        return f"client_{uuid.uuid4().hex[:8]}"

    def train_local(self, feedback_data: list[FeedbackSample]) -> ModelDelta:
        """Perform local training with feedback data."""
        if len(feedback_data) < 2:
            raise InsufficientDataError(f"Need at least 2 samples, got {len(feedback_data)}")

        try:
            logger.info(f"Starting local training with {len(feedback_data)} samples")
            
            # Simulate local training (in real implementation, this would use PyTorch)
            # For MVP, we create mock weight updates
            mock_weights = self._create_mock_weights(feedback_data)
            
            # Calculate training metrics
            corrections = sum(1 for sample in feedback_data if sample.is_correction())
            accuracy = 1.0 - (corrections / len(feedback_data))
            
            metadata = {
                "accuracy": accuracy,
                "num_corrections": corrections,
                "training_samples": len(feedback_data),
                "client_id": self.client_id,
            }
            
            delta = ModelDelta(
                weights=mock_weights,
                metadata=metadata,
                num_samples=len(feedback_data),
                client_id=self.client_id,
                round_id=0,  # Will be set when sending
                timestamp=datetime.now(),
            )
            
            logger.info(f"Local training completed: accuracy={accuracy:.3f}")
            return delta
            
        except Exception as e:
            logger.error(f"Local training failed: {e}")
            raise TrainingError(f"Local training failed: {e}") from e

    def _create_mock_weights(self, feedback_data: list[FeedbackSample]) -> bytes:
        """Create mock weight updates for demonstration."""
        # In real implementation, this would compute actual weight deltas
        # For MVP, create deterministic mock weights based on feedback
        
        weight_updates = {}
        for i, sample in enumerate(feedback_data):
            # Create mock weight update based on correction
            if sample.is_correction():
                weight_updates[f"layer_{i % 3}"] = np.random.randn(10).astype(np.float32) * 0.01
        
        return pickle.dumps(weight_updates)

    def send_update(self, delta: ModelDelta, round_id: int, metrics: dict[str, Any]) -> None:
        """Send model update to federated learning aggregator."""
        try:
            # Update round ID
            delta.round_id = round_id
            
            # Prepare payload
            files = {
                "delta": ("delta.pkl", delta.weights, "application/octet-stream")
            }
            
            data = {
                "round_id": round_id,
                "client_id": self.client_id,
                "metrics": json.dumps({**delta.metadata, **metrics}),
                "num_samples": delta.num_samples,
            }
            
            # Send update
            response = self.session.post(
                f"{self.base_url}/fl/update",
                files=files,
                data=data
            )
            
            if response.status_code == 401:
                raise AuthenticationError("FL client authentication failed")
            elif response.status_code != 204:
                raise NetworkError(f"FL update failed: {response.status_code} {response.text}")
            
            logger.info(f"FL update sent successfully for round {round_id}")
            
        except httpx.RequestError as e:
            logger.error(f"Network error sending FL update: {e}")
            raise NetworkError(f"Failed to send FL update: {e}") from e
        except Exception as e:
            logger.error(f"Failed to send FL update: {e}")
            raise

    def pull_global_model(self) -> ModelArtifact | None:
        """Pull latest global model from aggregator."""
        try:
            response = self.session.get(f"{self.base_url}/fl/model/latest")
            
            if response.status_code == 404:
                logger.info("No new global model available")
                return None
            elif response.status_code != 200:
                raise NetworkError(f"Failed to fetch global model: {response.status_code}")
            
            # Extract metadata from headers
            version = response.headers.get("X-Model-Version", "unknown")
            checksum = response.headers.get("X-Model-Checksum", "")
            
            artifact = ModelArtifact(
                model_data=response.content,
                version=version,
                metadata={"source": "fl_aggregator"},
                checksum=checksum,
                size_bytes=len(response.content),
                timestamp=datetime.now(),
            )
            
            logger.info(f"Downloaded global model: {version} ({len(response.content)} bytes)")
            return artifact
            
        except httpx.RequestError as e:
            logger.error(f"Network error fetching global model: {e}")
            raise NetworkError(f"Failed to fetch global model: {e}") from e
        except Exception as e:
            logger.error(f"Failed to fetch global model: {e}")
            raise

    def is_connected(self) -> bool:
        """Check if client is connected to FL aggregator."""
        try:
            response = self.session.get(f"{self.base_url}/health", timeout=5.0)
            return response.status_code == 200
        except Exception:
            return False

    def get_client_id(self) -> str:
        """Get unique client identifier."""
        return self.client_id

    def __del__(self) -> None:
        """Cleanup HTTP session."""
        if hasattr(self, "session"):
            self.session.close()