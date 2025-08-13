"""Metrics collection and performance tracking."""

import json
import time
from collections import defaultdict, deque
from datetime import datetime
from pathlib import Path
from typing import Any, Deque

from loguru import logger

from freshlens.config import get_config
from freshlens.data.models import PredictionResult


class MetricsCollector:
    """Collects and tracks system performance metrics."""

    def __init__(self) -> None:
        """Initialize metrics collector."""
        self.config = get_config()
        self.metrics_file = self.config.get_cache_dir() / "metrics.json"
        
        # In-memory metrics storage
        self.prediction_history: Deque[dict[str, Any]] = deque(maxlen=1000)
        self.performance_metrics: dict[str, Deque[float]] = defaultdict(lambda: deque(maxlen=100))
        self.counters: dict[str, int] = defaultdict(int)
        self.start_time = datetime.now()
        
        # Load existing metrics
        self._load_metrics()
        
        logger.info("Metrics collector initialized")

    def record_prediction(self, prediction: PredictionResult, processing_time_ms: float) -> None:
        """Record a prediction result."""
        try:
            record = {
                "timestamp": prediction.timestamp.isoformat(),
                "label": prediction.label.value,
                "confidence": prediction.confidence,
                "processing_time_ms": processing_time_ms,
                "model_version": prediction.model_version,
            }
            
            self.prediction_history.append(record)
            self.performance_metrics["inference_time_ms"].append(processing_time_ms)
            self.counters["total_predictions"] += 1
            self.counters[f"predictions_{prediction.label.value}"] += 1
            
            # Track performance against targets
            if processing_time_ms <= self.config.max_inference_time_ms:
                self.counters["predictions_within_target"] += 1
            
            logger.debug(f"Recorded prediction: {prediction.label.value} in {processing_time_ms:.1f}ms")
            
        except Exception as e:
            logger.error(f"Failed to record prediction: {e}")

    def record_feedback(self, is_correction: bool, original_label: str, correct_label: str) -> None:
        """Record user feedback."""
        try:
            self.counters["total_feedback"] += 1
            
            if is_correction:
                self.counters["feedback_corrections"] += 1
                self.counters[f"correction_{original_label}_to_{correct_label}"] += 1
            else:
                self.counters["feedback_confirmations"] += 1
                self.counters[f"confirmation_{correct_label}"] += 1
            
            logger.debug(f"Recorded feedback: {'correction' if is_correction else 'confirmation'}")
            
        except Exception as e:
            logger.error(f"Failed to record feedback: {e}")

    def record_fl_round(self, round_id: int, participants: int, duration_ms: float) -> None:
        """Record federated learning round metrics."""
        try:
            self.counters["fl_rounds_completed"] += 1
            self.performance_metrics["fl_round_duration_ms"].append(duration_ms)
            self.performance_metrics["fl_participants"].append(float(participants))
            
            logger.debug(f"Recorded FL round {round_id}: {participants} participants, {duration_ms:.1f}ms")
            
        except Exception as e:
            logger.error(f"Failed to record FL round: {e}")

    def record_error(self, error_type: str, error_message: str) -> None:
        """Record system errors."""
        try:
            self.counters[f"error_{error_type}"] += 1
            self.counters["total_errors"] += 1
            
            # Store recent errors (without PII)
            error_record = {
                "timestamp": datetime.now().isoformat(),
                "type": error_type,
                "message": error_message[:200],  # Truncate long messages
            }
            
            if not hasattr(self, "recent_errors"):
                self.recent_errors: Deque[dict[str, Any]] = deque(maxlen=50)
            
            self.recent_errors.append(error_record)
            
            logger.debug(f"Recorded error: {error_type}")
            
        except Exception as e:
            logger.error(f"Failed to record error: {e}")

    def get_performance_summary(self) -> dict[str, Any]:
        """Get performance summary statistics."""
        try:
            inference_times = list(self.performance_metrics["inference_time_ms"])
            
            if not inference_times:
                return {"status": "no_data"}
            
            # Calculate percentiles
            sorted_times = sorted(inference_times)
            n = len(sorted_times)
            
            summary = {
                "total_predictions": self.counters["total_predictions"],
                "inference_stats": {
                    "count": n,
                    "avg_ms": sum(sorted_times) / n,
                    "min_ms": min(sorted_times),
                    "max_ms": max(sorted_times),
                    "p50_ms": sorted_times[n // 2],
                    "p95_ms": sorted_times[int(n * 0.95)] if n > 20 else max(sorted_times),
                    "p99_ms": sorted_times[int(n * 0.99)] if n > 100 else max(sorted_times),
                },
                "target_compliance": {
                    "target_ms": self.config.max_inference_time_ms,
                    "within_target": self.counters["predictions_within_target"],
                    "compliance_rate": (
                        self.counters["predictions_within_target"] / 
                        max(self.counters["total_predictions"], 1)
                    ),
                },
                "uptime_seconds": (datetime.now() - self.start_time).total_seconds(),
            }
            
            return summary
            
        except Exception as e:
            logger.error(f"Failed to get performance summary: {e}")
            return {"error": str(e)}

    def get_accuracy_metrics(self) -> dict[str, Any]:
        """Get accuracy metrics from feedback."""
        try:
            total_feedback = self.counters["total_feedback"]
            if total_feedback == 0:
                return {"status": "no_feedback"}
            
            confirmations = self.counters["feedback_confirmations"]
            corrections = self.counters["feedback_corrections"]
            
            accuracy = confirmations / total_feedback
            
            # Label-wise accuracy
            label_stats = {}
            for label in ["fresh", "borderline", "spoiled"]:
                label_confirmations = self.counters.get(f"confirmation_{label}", 0)
                label_total = (
                    label_confirmations + 
                    sum(self.counters.get(f"correction_{label}_to_{other}", 0) 
                        for other in ["fresh", "borderline", "spoiled"])
                )
                
                if label_total > 0:
                    label_stats[label] = {
                        "accuracy": label_confirmations / label_total,
                        "total_feedback": label_total,
                    }
            
            return {
                "overall_accuracy": accuracy,
                "total_feedback": total_feedback,
                "confirmations": confirmations,
                "corrections": corrections,
                "label_accuracy": label_stats,
            }
            
        except Exception as e:
            logger.error(f"Failed to get accuracy metrics: {e}")
            return {"error": str(e)}

    def get_fl_metrics(self) -> dict[str, Any]:
        """Get federated learning metrics."""
        try:
            fl_durations = list(self.performance_metrics["fl_round_duration_ms"])
            fl_participants = list(self.performance_metrics["fl_participants"])
            
            if not fl_durations:
                return {"status": "no_fl_data"}
            
            return {
                "rounds_completed": self.counters["fl_rounds_completed"],
                "avg_duration_ms": sum(fl_durations) / len(fl_durations),
                "avg_participants": sum(fl_participants) / len(fl_participants),
                "last_round_duration_ms": fl_durations[-1] if fl_durations else 0,
                "last_round_participants": int(fl_participants[-1]) if fl_participants else 0,
            }
            
        except Exception as e:
            logger.error(f"Failed to get FL metrics: {e}")
            return {"error": str(e)}

    def get_dashboard_data(self) -> dict[str, Any]:
        """Get comprehensive data for dashboard display."""
        return {
            "performance": self.get_performance_summary(),
            "accuracy": self.get_accuracy_metrics(),
            "federated_learning": self.get_fl_metrics(),
            "system": {
                "start_time": self.start_time.isoformat(),
                "total_errors": self.counters["total_errors"],
                "recent_predictions": len(self.prediction_history),
            },
        }

    def _save_metrics(self) -> None:
        """Save metrics to disk."""
        try:
            metrics_data = {
                "counters": dict(self.counters),
                "start_time": self.start_time.isoformat(),
                "last_saved": datetime.now().isoformat(),
            }
            
            with open(self.metrics_file, "w") as f:
                json.dump(metrics_data, f, indent=2)
                
        except Exception as e:
            logger.error(f"Failed to save metrics: {e}")

    def _load_metrics(self) -> None:
        """Load metrics from disk."""
        try:
            if not self.metrics_file.exists():
                return
            
            with open(self.metrics_file) as f:
                metrics_data = json.load(f)
            
            # Restore counters
            self.counters.update(metrics_data.get("counters", {}))
            
            # Restore start time if available
            if "start_time" in metrics_data:
                self.start_time = datetime.fromisoformat(metrics_data["start_time"])
            
            logger.info("Metrics loaded from disk")
            
        except Exception as e:
            logger.warning(f"Failed to load metrics: {e}")

    def save_and_reset(self) -> None:
        """Save current metrics and reset for new session."""
        self._save_metrics()
        
        # Reset in-memory data but keep counters
        self.prediction_history.clear()
        self.performance_metrics.clear()
        
        logger.info("Metrics saved and reset")