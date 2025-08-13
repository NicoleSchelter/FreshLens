"""Interface for inference services."""

from abc import ABC, abstractmethod
from typing import Protocol

import numpy as np

from freshlens.data.models import PredictionResult


class IInferenceService(Protocol):
    """Interface for food freshness inference services."""

    @abstractmethod
    def predict(self, image: np.ndarray) -> PredictionResult:
        """
        Predict food freshness from preprocessed image tensor.
        
        Args:
            image: Preprocessed image tensor in HWC format (224, 224, 3)
            
        Returns:
            PredictionResult with label, confidence, and metadata
            
        Raises:
            InferenceError: If prediction fails
            ModelNotLoadedError: If no model is loaded
        """
        ...

    @abstractmethod
    def load_model(self, model_path: str) -> None:
        """
        Load ONNX model from specified path.
        
        Args:
            model_path: Path to ONNX model file
            
        Raises:
            ModelLoadError: If model loading fails
            FileNotFoundError: If model file doesn't exist
        """
        ...

    @abstractmethod
    def is_model_loaded(self) -> bool:
        """Check if a model is currently loaded."""
        ...

    @abstractmethod
    def get_model_info(self) -> dict[str, str]:
        """Get information about the currently loaded model."""
        ...