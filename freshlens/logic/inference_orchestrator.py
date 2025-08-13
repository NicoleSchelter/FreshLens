"""Main inference orchestration logic."""

import asyncio
import time
from datetime import datetime
from typing import Any

import numpy as np
from loguru import logger

from freshlens.config import get_config
from freshlens.data.exceptions import InferenceError, ValidationError
from freshlens.data.models import PredictionResult
from freshlens.interfaces.explainability import IExplainabilityService
from freshlens.interfaces.inference import IInferenceService
from freshlens.logic.preprocessing import ImagePreprocessor


class InferenceOrchestrator:
    """Orchestrates the complete inference pipeline."""

    def __init__(
        self,
        inference_service: IInferenceService,
        explainability_service: IExplainabilityService | None = None,
    ) -> None:
        """Initialize inference orchestrator."""
        self.config = get_config()
        self.inference_service = inference_service
        self.explainability_service = explainability_service
        self.preprocessor = ImagePreprocessor()
        
        # Performance tracking
        self.inference_times: list[float] = []
        self.max_history = 100

    async def predict_with_explanation(
        self,
        image_input: np.ndarray | bytes,
        generate_heatmap: bool = False,
    ) -> tuple[PredictionResult, np.ndarray | None]:
        """
        Perform inference with optional explainability.
        
        Args:
            image_input: Input image in various formats
            generate_heatmap: Whether to generate explanation heatmap
            
        Returns:
            Tuple of (prediction_result, heatmap_array_or_none)
            
        Raises:
            InferenceError: If inference fails
            ValidationError: If input validation fails
        """
        try:
            start_time = time.perf_counter()
            
            # Preprocess image
            logger.debug("Starting image preprocessing")
            processed_image = self.preprocessor.preprocess(image_input)
            
            # Perform inference
            logger.debug("Starting inference")
            prediction = await self._run_inference(processed_image)
            
            # Track performance
            total_time = time.perf_counter() - start_time
            self._track_performance(total_time)
            
            # Generate heatmap if requested (async to avoid blocking)
            heatmap = None
            if generate_heatmap and self._should_generate_heatmap(prediction):
                logger.debug("Generating explanation heatmap")
                heatmap = await self._generate_heatmap_async(processed_image, prediction)
            
            logger.info(
                f"Inference completed: {prediction.label.value} "
                f"({prediction.confidence:.3f}) in {total_time*1000:.1f}ms"
            )
            
            return prediction, heatmap
            
        except Exception as e:
            logger.error(f"Inference orchestration failed: {e}")
            raise InferenceError(f"Inference failed: {e}") from e

    async def _run_inference(self, processed_image: np.ndarray) -> PredictionResult:
        """Run inference with timeout protection."""
        try:
            # Run inference in thread pool to avoid blocking
            loop = asyncio.get_event_loop()
            prediction = await loop.run_in_executor(
                None, 
                self.inference_service.predict, 
                processed_image
            )
            
            # Check if inference took too long
            if prediction.processing_time_ms > self.config.max_inference_time_ms:
                logger.warning(
                    f"Inference took {prediction.processing_time_ms}ms "
                    f"(limit: {self.config.max_inference_time_ms}ms)"
                )
            
            return prediction
            
        except Exception as e:
            logger.error(f"Inference execution failed: {e}")
            raise InferenceError(f"Inference execution failed: {e}") from e

    def _should_generate_heatmap(self, prediction: PredictionResult) -> bool:
        """Determine if heatmap should be generated."""
        if not self.config.heatmap_enabled:
            return False
        
        if not self.explainability_service or not self.explainability_service.is_available():
            return False
        
        # Generate heatmap for borderline cases or low confidence
        return (
            prediction.label.value == "borderline" or 
            prediction.confidence < 0.8
        )

    async def _generate_heatmap_async(
        self, 
        processed_image: np.ndarray, 
        prediction: PredictionResult
    ) -> np.ndarray | None:
        """Generate heatmap asynchronously."""
        try:
            if not self.explainability_service:
                return None
            
            # Run heatmap generation in thread pool
            loop = asyncio.get_event_loop()
            heatmap = await loop.run_in_executor(
                None,
                self.explainability_service.generate_heatmap,
                processed_image,
                prediction.label.value,
            )
            
            logger.debug("Heatmap generated successfully")
            return heatmap
            
        except Exception as e:
            logger.warning(f"Heatmap generation failed: {e}")
            return None

    def _track_performance(self, inference_time: float) -> None:
        """Track inference performance metrics."""
        self.inference_times.append(inference_time)
        
        # Keep only recent history
        if len(self.inference_times) > self.max_history:
            self.inference_times = self.inference_times[-self.max_history:]

    def get_performance_stats(self) -> dict[str, Any]:
        """Get performance statistics."""
        if not self.inference_times:
            return {"status": "no_data"}
        
        times_ms = [t * 1000 for t in self.inference_times]
        
        return {
            "count": len(times_ms),
            "avg_ms": sum(times_ms) / len(times_ms),
            "min_ms": min(times_ms),
            "max_ms": max(times_ms),
            "p95_ms": sorted(times_ms)[int(len(times_ms) * 0.95)] if len(times_ms) > 20 else max(times_ms),
            "within_target": sum(1 for t in times_ms if t <= self.config.max_inference_time_ms),
            "target_ms": self.config.max_inference_time_ms,
        }

    def is_ready(self) -> bool:
        """Check if orchestrator is ready for inference."""
        return (
            self.inference_service.is_model_loaded() and
            self.preprocessor is not None
        )

    def get_status(self) -> dict[str, Any]:
        """Get current status of the orchestrator."""
        return {
            "ready": self.is_ready(),
            "model_loaded": self.inference_service.is_model_loaded(),
            "model_info": self.inference_service.get_model_info(),
            "explainability_available": (
                self.explainability_service is not None and 
                self.explainability_service.is_available()
            ),
            "performance": self.get_performance_stats(),
        }