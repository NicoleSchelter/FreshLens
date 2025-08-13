"""Feedback handling and local training coordination."""

import json
from datetime import datetime
from pathlib import Path
from typing import Any

import numpy as np
from loguru import logger

from freshlens.config import get_config
from freshlens.data.exceptions import InsufficientDataError, TrainingError
from freshlens.data.models import FeedbackSample, FoodClass, ModelDelta, PredictionResult
from freshlens.interfaces.fl_client import IFLClient


class FeedbackHandler:
    """Handles user feedback and coordinates local training."""

    def __init__(self, fl_client: IFLClient | None = None) -> None:
        """Initialize feedback handler."""
        self.config = get_config()
        self.fl_client = fl_client
        self.feedback_buffer: list[FeedbackSample] = []
        self.feedback_file = self.config.get_cache_dir() / "feedback.json"
        
        # Load existing feedback
        self._load_feedback()
        
        logger.info(f"Feedback handler initialized with {len(self.feedback_buffer)} samples")

    def add_feedback(
        self,
        image_tensor: np.ndarray,
        prediction: PredictionResult,
        user_feedback: str,
        corrected_label: str | None = None,
    ) -> None:
        """
        Add user feedback to the buffer.
        
        Args:
            image_tensor: Preprocessed image tensor (NOT raw image)
            prediction: Original prediction result
            user_feedback: "correct" or "incorrect"
            corrected_label: Correct label if feedback is "incorrect"
        """
        try:
            # Determine correct label
            if user_feedback.lower() == "correct":
                correct_label = prediction.label
            elif user_feedback.lower() == "incorrect" and corrected_label:
                correct_label = FoodClass(corrected_label)
            else:
                logger.warning(f"Invalid feedback: {user_feedback}, {corrected_label}")
                return

            # Create feedback sample
            sample = FeedbackSample(
                image_tensor=image_tensor,
                predicted_label=prediction.label,
                correct_label=correct_label,
                confidence=prediction.confidence,
                timestamp=datetime.now(),
            )
            
            self.feedback_buffer.append(sample)
            
            # Save to disk (without image tensors for privacy)
            self._save_feedback_metadata()
            
            logger.info(
                f"Feedback added: {prediction.label.value} -> {correct_label.value} "
                f"({'correction' if sample.is_correction() else 'confirmation'})"
            )
            
            # Trigger local training if we have enough samples
            if len(self.feedback_buffer) >= self.config.batch_size:
                self._trigger_local_training()
                
        except Exception as e:
            logger.error(f"Failed to add feedback: {e}")

    def _save_feedback_metadata(self) -> None:
        """Save feedback metadata (without image tensors)."""
        try:
            metadata = []
            for sample in self.feedback_buffer:
                metadata.append({
                    "predicted_label": sample.predicted_label.value,
                    "correct_label": sample.correct_label.value,
                    "confidence": sample.confidence,
                    "timestamp": sample.timestamp.isoformat(),
                    "is_correction": sample.is_correction(),
                })
            
            with open(self.feedback_file, "w") as f:
                json.dump(metadata, f, indent=2)
                
        except Exception as e:
            logger.error(f"Failed to save feedback metadata: {e}")

    def _load_feedback(self) -> None:
        """Load feedback metadata from disk."""
        try:
            if not self.feedback_file.exists():
                return
            
            with open(self.feedback_file) as f:
                metadata = json.load(f)
            
            logger.info(f"Loaded {len(metadata)} feedback records from disk")
            
        except Exception as e:
            logger.warning(f"Failed to load feedback: {e}")

    def _trigger_local_training(self) -> None:
        """Trigger local training with accumulated feedback."""
        if not self.fl_client:
            logger.info("No FL client configured, skipping local training")
            return
        
        if len(self.feedback_buffer) < 2:
            logger.info("Insufficient feedback for training")
            return
        
        try:
            logger.info(f"Starting local training with {len(self.feedback_buffer)} samples")
            
            # Perform local training
            model_delta = self.fl_client.train_local(self.feedback_buffer)
            
            # Clear buffer after successful training
            corrections = sum(1 for sample in self.feedback_buffer if sample.is_correction())
            total_samples = len(self.feedback_buffer)
            
            self.feedback_buffer.clear()
            self._save_feedback_metadata()
            
            logger.info(
                f"Local training completed: {corrections}/{total_samples} corrections, "
                f"delta size: {len(model_delta.weights)} bytes"
            )
            
        except (TrainingError, InsufficientDataError) as e:
            logger.warning(f"Local training failed: {e}")
        except Exception as e:
            logger.error(f"Unexpected error in local training: {e}")

    def get_feedback_stats(self) -> dict[str, Any]:
        """Get feedback statistics."""
        if not self.feedback_buffer:
            return {"status": "no_feedback"}
        
        total = len(self.feedback_buffer)
        corrections = sum(1 for sample in self.feedback_buffer if sample.is_correction())
        confirmations = total - corrections
        
        # Calculate accuracy from feedback
        accuracy = confirmations / total if total > 0 else 0.0
        
        # Label distribution
        label_counts = {}
        for sample in self.feedback_buffer:
            label = sample.correct_label.value
            label_counts[label] = label_counts.get(label, 0) + 1
        
        return {
            "total_samples": total,
            "corrections": corrections,
            "confirmations": confirmations,
            "accuracy": accuracy,
            "label_distribution": label_counts,
            "ready_for_training": total >= self.config.batch_size,
        }

    def force_training(self) -> ModelDelta | None:
        """Force local training with current feedback buffer."""
        if not self.fl_client:
            logger.warning("No FL client configured")
            return None
        
        if len(self.feedback_buffer) < 2:
            logger.warning("Need at least 2 feedback samples for training")
            return None
        
        try:
            logger.info("Forcing local training")
            model_delta = self.fl_client.train_local(self.feedback_buffer)
            
            # Clear buffer
            self.feedback_buffer.clear()
            self._save_feedback_metadata()
            
            return model_delta
            
        except Exception as e:
            logger.error(f"Forced training failed: {e}")
            return None

    def clear_feedback(self) -> None:
        """Clear all feedback data."""
        self.feedback_buffer.clear()
        self._save_feedback_metadata()
        logger.info("Feedback buffer cleared")