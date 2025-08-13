"""ONNX Runtime inference service implementation."""

import time
from datetime import datetime
from pathlib import Path
from typing import Any

import numpy as np
import onnxruntime as ort
from loguru import logger

from freshlens.config import get_config
from freshlens.data.exceptions import (
    InferenceError,
    ModelLoadError,
    ModelNotLoadedError,
    ValidationError,
)
from freshlens.data.models import FOOD_CLASS_MAPPING, FoodClass, PredictionResult
from freshlens.interfaces.inference import IInferenceService


class ONNXInferenceService(IInferenceService):
    """ONNX Runtime-based inference service for food freshness classification."""

    def __init__(self) -> None:
        """Initialize ONNX inference service."""
        self.config = get_config()
        self.session: ort.InferenceSession | None = None
        self.model_version: str = "unknown"
        self.input_name: str = ""
        self.output_name: str = ""
        
        # Configure ONNX Runtime providers
        self.providers = self._get_providers()
        logger.info(f"ONNX Runtime providers: {self.providers}")

    def _get_providers(self) -> list[str]:
        """Get available ONNX Runtime providers."""
        available_providers = ort.get_available_providers()
        
        # Prefer GPU if available, fallback to CPU
        preferred_providers = []
        if "CUDAExecutionProvider" in available_providers:
            preferred_providers.append("CUDAExecutionProvider")
        if "CPUExecutionProvider" in available_providers:
            preferred_providers.append("CPUExecutionProvider")
            
        return preferred_providers or ["CPUExecutionProvider"]

    def load_model(self, model_path: str) -> None:
        """Load ONNX model from specified path."""
        try:
            model_file = Path(model_path)
            if not model_file.exists():
                raise FileNotFoundError(f"Model file not found: {model_path}")

            logger.info(f"Loading ONNX model from {model_path}")
            
            # Create inference session
            session_options = ort.SessionOptions()
            session_options.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
            
            self.session = ort.InferenceSession(
                str(model_file),
                sess_options=session_options,
                providers=self.providers
            )
            
            # Get input/output names
            self.input_name = self.session.get_inputs()[0].name
            self.output_name = self.session.get_outputs()[0].name
            
            # Extract version from filename or use timestamp
            self.model_version = model_file.stem
            
            logger.info(f"Model loaded successfully: {self.model_version}")
            logger.info(f"Input: {self.input_name}, Output: {self.output_name}")
            
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            raise ModelLoadError(f"Failed to load model from {model_path}: {e}") from e

    def predict(self, image: np.ndarray) -> PredictionResult:
        """Predict food freshness from preprocessed image tensor."""
        if not self.is_model_loaded():
            raise ModelNotLoadedError("No model loaded for inference")

        try:
            start_time = time.perf_counter()
            
            # Validate input
            self._validate_input(image)
            
            # Prepare input tensor (add batch dimension)
            input_tensor = np.expand_dims(image, axis=0).astype(np.float32)
            
            # Run inference
            outputs = self.session.run(
                [self.output_name],
                {self.input_name: input_tensor}
            )
            
            # Process outputs
            probabilities = outputs[0][0]  # Remove batch dimension
            predicted_class_idx = int(np.argmax(probabilities))
            confidence = float(np.max(probabilities))
            
            # Map to food class
            predicted_class = FOOD_CLASS_MAPPING.get(predicted_class_idx, FoodClass.FRESH)
            
            processing_time = int((time.perf_counter() - start_time) * 1000)
            
            result = PredictionResult(
                label=predicted_class,
                confidence=confidence,
                processing_time_ms=processing_time,
                model_version=self.model_version,
                timestamp=datetime.now(),
                raw_probabilities=probabilities,
            )
            
            logger.debug(f"Prediction: {predicted_class.value} ({confidence:.3f}) in {processing_time}ms")
            
            return result
            
        except Exception as e:
            logger.error(f"Inference failed: {e}")
            raise InferenceError(f"Prediction failed: {e}") from e

    def _validate_input(self, image: np.ndarray) -> None:
        """Validate input image tensor."""
        if image.ndim != 3:
            raise ValidationError(f"Expected 3D image tensor, got {image.ndim}D")
        
        height, width, channels = image.shape
        expected_height, expected_width = self.config.model_input_size
        
        if (height, width, channels) != (expected_height, expected_width, 3):
            raise ValidationError(
                f"Expected image shape ({expected_height}, {expected_width}, 3), "
                f"got ({height}, {width}, {channels})"
            )
        
        if image.dtype != np.float32:
            raise ValidationError(f"Expected float32 dtype, got {image.dtype}")
        
        if not (0.0 <= image.min() and image.max() <= 1.0):
            raise ValidationError("Image values should be normalized to [0, 1] range")

    def is_model_loaded(self) -> bool:
        """Check if a model is currently loaded."""
        return self.session is not None

    def get_model_info(self) -> dict[str, str]:
        """Get information about the currently loaded model."""
        if not self.is_model_loaded():
            return {"status": "no_model_loaded"}
        
        return {
            "version": self.model_version,
            "input_name": self.input_name,
            "output_name": self.output_name,
            "providers": str(self.providers),
            "status": "loaded",
        }