"""Interface for explainability services."""

from abc import abstractmethod
from typing import Protocol

import numpy as np


class IExplainabilityService(Protocol):
    """Interface for generating explanation heatmaps."""

    @abstractmethod
    def generate_heatmap(
        self, 
        image: np.ndarray, 
        predicted_label: str,
        model_path: str | None = None
    ) -> np.ndarray:
        """
        Generate Grad-CAM heatmap for the prediction.
        
        Args:
            image: Original image tensor in HWC format (224, 224, 3)
            predicted_label: The predicted class label
            model_path: Optional path to model (uses loaded model if None)
            
        Returns:
            Heatmap as numpy array in HWC format (224, 224, 3)
            
        Raises:
            ExplainabilityError: If heatmap generation fails
            ModelNotFoundError: If model is not available
        """
        ...

    @abstractmethod
    def is_available(self) -> bool:
        """Check if explainability service is available and configured."""
        ...