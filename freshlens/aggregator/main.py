"""Main FL aggregator service using FastAPI."""

import asyncio
import hashlib
import json
import pickle
import time
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

import uvicorn
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import FileResponse, JSONResponse
from loguru import logger

from freshlens.config import get_config
from freshlens.data.models import ModelMetadata
from freshlens.services.model_registry_client import ModelRegistryClient


class FLAggregator:
    """Federated Learning aggregator implementation."""

    def __init__(self) -> None:
        """Initialize FL aggregator."""
        self.config = get_config()
        self.model_registry = ModelRegistryClient()
        
        # FL state
        self.current_round = 1
        self.round_updates: Dict[int, List[Dict[str, Any]]] = {}
        self.round_metrics: Dict[int, Dict[str, Any]] = {}
        self.clients: Dict[str, Dict[str, Any]] = {}
        
        # Aggregation parameters
        self.min_clients = 2
        self.max_wait_time = 30  # seconds
        self.target_clients = 5
        
        logger.info("FL Aggregator initialized")

    def register_client_update(
        self, 
        round_id: int, 
        client_id: str, 
        delta: bytes, 
        metrics: Dict[str, Any]
    ) -> None:
        """Register a client update for aggregation."""
        if round_id not in self.round_updates:
            self.round_updates[round_id] = []
            self.round_metrics[round_id] = {
                "participants": [],
                "start_time": time.time(),
                "total_samples": 0,
                "avg_accuracy": 0.0,
            }
        
        # Store update
        update = {
            "client_id": client_id,
            "delta": delta,
            "metrics": metrics,
            "timestamp": time.time(),
        }
        
        self.round_updates[round_id].append(update)
        
        # Update round metrics
        round_meta = self.round_metrics[round_id]
        round_meta["participants"].append(client_id)
        round_meta["total_samples"] += metrics.get("num_samples", 0)
        
        # Update client info
        self.clients[client_id] = {
            "last_seen": time.time(),
            "last_round": round_id,
            "total_updates": self.clients.get(client_id, {}).get("total_updates", 0) + 1,
        }
        
        logger.info(f"Registered update from {client_id} for round {round_id}")

    async def try_aggregate_round(self, round_id: int) -> bool:
        """Try to aggregate a round if conditions are met."""
        if round_id not in self.round_updates:
            return False
        
        updates = self.round_updates[round_id]
        round_meta = self.round_metrics[round_id]
        
        # Check if we should aggregate
        elapsed_time = time.time() - round_meta["start_time"]
        should_aggregate = (
            len(updates) >= self.min_clients and (
                len(updates) >= self.target_clients or 
                elapsed_time > self.max_wait_time
            )
        )
        
        if not should_aggregate:
            return False
        
        logger.info(f"Starting aggregation for round {round_id} with {len(updates)} clients")
        
        try:
            # Perform FedAvg aggregation
            aggregated_weights = self._federated_average(updates)
            
            # Calculate global metrics
            global_metrics = self._calculate_global_metrics(updates, round_meta)
            
            # Create new model version
            new_version = f"v{round_id}"
            
            # Save aggregated model (mock implementation)
            model_path = await self._save_aggregated_model(
                aggregated_weights, 
                new_version, 
                global_metrics
            )
            
            # Update round metrics
            round_meta.update({
                "completed_at": time.time(),
                "duration_ms": (time.time() - round_meta["start_time"]) * 1000,
                "final_participants": len(updates),
                "model_version": new_version,
                "global_metrics": global_metrics,
            })
            
            logger.info(f"Round {round_id} aggregation completed: {new_version}")
            
            # Cleanup old round data
            if round_id > 5:  # Keep last 5 rounds
                old_round = round_id - 5
                self.round_updates.pop(old_round, None)
                self.round_metrics.pop(old_round, None)
            
            return True
            
        except Exception as e:
            logger.error(f"Aggregation failed for round {round_id}: {e}")
            return False

    def _federated_average(self, updates: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Perform federated averaging of model updates."""
        # In a real implementation, this would aggregate actual model weights
        # For MVP, we create a mock aggregated result
        
        total_samples = sum(update["metrics"].get("num_samples", 1) for update in updates)
        
        # Mock aggregated weights (in real implementation, would aggregate actual tensors)
        aggregated = {
            "aggregation_method": "fedavg",
            "num_clients": len(updates),
            "total_samples": total_samples,
            "round_timestamp": time.time(),
            "client_weights": {},
        }
        
        # Calculate client weights based on number of samples
        for update in updates:
            client_id = update["client_id"]
            num_samples = update["metrics"].get("num_samples", 1)
            weight = num_samples / total_samples
            aggregated["client_weights"][client_id] = weight
        
        return aggregated

    def _calculate_global_metrics(
        self, 
        updates: List[Dict[str, Any]], 
        round_meta: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Calculate global metrics from client updates."""
        if not updates:
            return {}
        
        # Aggregate metrics weighted by number of samples
        total_samples = sum(update["metrics"].get("num_samples", 1) for update in updates)
        weighted_accuracy = 0.0
        
        for update in updates:
            metrics = update["metrics"]
            num_samples = metrics.get("num_samples", 1)
            accuracy = metrics.get("accuracy", 0.0)
            weight = num_samples / total_samples
            weighted_accuracy += accuracy * weight
        
        return {
            "global_accuracy": weighted_accuracy,
            "total_participants": len(updates),
            "total_samples": total_samples,
            "round_duration_ms": round_meta.get("duration_ms", 0),
            "aggregation_timestamp": datetime.now().isoformat(),
        }

    async def _save_aggregated_model(
        self, 
        aggregated_weights: Dict[str, Any], 
        version: str, 
        metrics: Dict[str, Any]
    ) -> str:
        """Save aggregated model to registry."""
        # Create mock model file (in real implementation, would save actual ONNX model)
        model_data = {
            "version": version,
            "weights": aggregated_weights,
            "metrics": metrics,
            "created_at": datetime.now().isoformat(),
        }
        
        # Save to temporary file
        temp_model_path = Path(f"/tmp/model_{version}.json")
        with open(temp_model_path, "w") as f:
            json.dump(model_data, f, indent=2)
        
        # Create metadata
        metadata = ModelMetadata(
            version=version,
            accuracy=metrics.get("global_accuracy", 0.0),
            val_loss=0.0,  # Would be calculated in real implementation
            created_at=datetime.now(),
            model_size_mb=temp_model_path.stat().st_size / (1024 * 1024),
            onnx_opset=17,
            input_shape=(224, 224, 3),
            num_classes=3,
            training_samples=metrics.get("total_samples"),
        )
        
        # Upload to registry
        try:
            self.model_registry.upload_model(str(temp_model_path), metadata)
            logger.info(f"Model {version} uploaded to registry")
        except Exception as e:
            logger.error(f"Failed to upload model to registry: {e}")
        
        return str(temp_model_path)

    def get_round_info(self) -> Dict[str, Any]:
        """Get current round information."""
        return {
            "current_round": self.current_round,
            "status": "active",
            "participants_needed": max(0, self.min_clients - len(
                self.round_updates.get(self.current_round, [])
            )),
            "target_participants": self.target_clients,
            "max_wait_time_seconds": self.max_wait_time,
        }

    def get_global_metrics(self) -> Dict[str, Any]:
        """Get global aggregation metrics."""
        if not self.round_metrics:
            return {"status": "no_rounds_completed"}
        
        latest_round = max(self.round_metrics.keys())
        latest_metrics = self.round_metrics[latest_round]
        
        return {
            "latest_round": latest_round,
            "total_rounds": len(self.round_metrics),
            "total_clients": len(self.clients),
            "latest_metrics": latest_metrics.get("global_metrics", {}),
            "active_clients": sum(
                1 for client_info in self.clients.values()
                if time.time() - client_info["last_seen"] < 300  # 5 minutes
            ),
        }


# FastAPI application
app = FastAPI(
    title="FreshLens FL Aggregator",
    description="Federated Learning aggregator for FreshLens",
    version="0.1.0",
)

# Global aggregator instance
aggregator = FLAggregator()


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}


@app.get("/fl/round")
async def get_round_info():
    """Get current round information."""
    return aggregator.get_round_info()


@app.post("/fl/update")
async def submit_update(
    round_id: int = Form(...),
    client_id: str = Form(...),
    metrics: str = Form(...),
    delta: UploadFile = File(...),
):
    """Submit client update for aggregation."""
    try:
        # Parse metrics
        metrics_data = json.loads(metrics)
        
        # Read delta data
        delta_data = await delta.read()
        
        # Register update
        aggregator.register_client_update(
            round_id=round_id,
            client_id=client_id,
            delta=delta_data,
            metrics=metrics_data,
        )
        
        # Try to aggregate if conditions are met
        aggregated = await aggregator.try_aggregate_round(round_id)
        
        if aggregated:
            # Move to next round
            aggregator.current_round += 1
        
        return JSONResponse(
            status_code=204,
            content=None,
        )
        
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail="Invalid metrics JSON")
    except Exception as e:
        logger.error(f"Update submission failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/fl/model/latest")
async def get_latest_model():
    """Download latest global model."""
    try:
        # Get latest model from registry
        model_url, metadata = aggregator.model_registry.get_latest_model()
        
        # For local registry, return file directly
        if model_url.startswith("/"):
            return FileResponse(
                model_url,
                media_type="application/octet-stream",
                headers={
                    "X-Model-Version": metadata.version,
                    "X-Model-Checksum": "mock_checksum",
                }
            )
        else:
            # For remote registry, redirect to download URL
            return JSONResponse({
                "download_url": model_url,
                "metadata": metadata.to_dict(),
            })
            
    except Exception as e:
        logger.error(f"Failed to get latest model: {e}")
        raise HTTPException(status_code=404, detail="No model available")


@app.get("/fl/metrics")
async def get_global_metrics():
    """Get global aggregation metrics."""
    return aggregator.get_global_metrics()


@app.get("/fl/status")
async def get_aggregator_status():
    """Get detailed aggregator status."""
    return {
        "aggregator": {
            "current_round": aggregator.current_round,
            "active_rounds": list(aggregator.round_updates.keys()),
            "total_clients": len(aggregator.clients),
            "completed_rounds": len(aggregator.round_metrics),
        },
        "configuration": {
            "min_clients": aggregator.min_clients,
            "target_clients": aggregator.target_clients,
            "max_wait_time": aggregator.max_wait_time,
        },
        "metrics": aggregator.get_global_metrics(),
    }


def main() -> None:
    """Run the FL aggregator service."""
    config = get_config()
    
    # Configure logging
    logger.info("Starting FreshLens FL Aggregator")
    
    # Run FastAPI server
    uvicorn.run(
        "freshlens.aggregator.main:app",
        host="0.0.0.0",
        port=8080,
        log_level="info",
        reload=config.debug,
    )


if __name__ == "__main__":
    main()