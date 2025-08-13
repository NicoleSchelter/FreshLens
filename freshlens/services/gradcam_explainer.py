"""Grad-CAM explainability service implementation."""

from pathlib import Path
from typing import Any

import cv2
import numpy as np
import torch
import torch.nn as nn
from grad_cam import GradCAM
from grad_cam.utils.model_targets import ClassifierOutputTarget
from loguru import logger
from torchvision import models, transforms

from freshlens.config import get_config
from freshlens.data.exceptions import ExplainabilityError, ModelNotFoundError
from freshlens.data.models import FOOD_CLASS_REVERSE_MAPPING, FoodClass
from freshlens.interfaces.explainability import IExplainabilityService


class GradCAMExplainer(IExplainabilityService):
    """Grad-CAM based explainability service."""

    def __init__(self) -> None:
        """Initialize Grad-CAM explainer."""
        self.config = get_config()
        self.model: nn.Module | None = None
        self.grad_cam: GradCAM | None = None
        self.transform = transforms.Compose([
            transforms.ToPILImage(),
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
        ])

    def _load_pytorch_model(self, model_path: str | None = None) -> None:
        """Load PyTorch model for Grad-CAM analysis."""
        try:
            if model_path and Path(model_path).exists():
                # Load custom model if provided
                logger.info(f"Loading custom model from {model_path}")
                self.model = torch.load(model_path, map_location="cpu")
            else:
                # Use pretrained ResNet18 as fallback for demo
                logger.info("Loading pretrained ResNet18 for Grad-CAM")
                self.model = models.resnet18(pretrained=True)
                
                # Modify final layer for 3-class classification
                self.model.fc = nn.Linear(self.model.fc.in_features, 3)
            
            self.model.eval()
            
            # Initialize Grad-CAM with the last convolutional layer
            target_layers = [self.model.layer4[-1]]
            self.grad_cam = GradCAM(model=self.model, target_layers=target_layers)
            
            logger.info("Grad-CAM model loaded successfully")
            
        except Exception as e:
            logger.error(f"Failed to load model for Grad-CAM: {e}")
            raise ModelNotFoundError(f"Could not load model for explainability: {e}") from e

    def generate_heatmap(
        self, 
        image: np.ndarray, 
        predicted_label: str,
        model_path: str | None = None
    ) -> np.ndarray:
        """Generate Grad-CAM heatmap for the prediction."""
        try:
            # Load model if not already loaded
            if self.model is None or self.grad_cam is None:
                self._load_pytorch_model(model_path)
            
            # Convert label to class index
            if isinstance(predicted_label, str):
                food_class = FoodClass(predicted_label)
            else:
                food_class = predicted_label
                
            class_idx = FOOD_CLASS_REVERSE_MAPPING[food_class]
            
            # Prepare input tensor
            input_tensor = self._prepare_input(image)
            
            # Generate Grad-CAM
            targets = [ClassifierOutputTarget(class_idx)]
            grayscale_cam = self.grad_cam(input_tensor=input_tensor, targets=targets)
            
            # Convert to heatmap overlay
            heatmap = self._create_heatmap_overlay(image, grayscale_cam[0])
            
            logger.debug(f"Generated heatmap for class {predicted_label}")
            return heatmap
            
        except Exception as e:
            logger.error(f"Heatmap generation failed: {e}")
            raise ExplainabilityError(f"Failed to generate heatmap: {e}") from e

    def _prepare_input(self, image: np.ndarray) -> torch.Tensor:
        """Prepare input tensor for Grad-CAM."""
        # Convert from [0,1] float to [0,255] uint8 for transform
        image_uint8 = (image * 255).astype(np.uint8)
        
        # Apply transforms
        input_tensor = self.transform(image_uint8)
        input_tensor = input_tensor.unsqueeze(0)  # Add batch dimension
        
        return input_tensor

    def _create_heatmap_overlay(self, original_image: np.ndarray, cam: np.ndarray) -> np.ndarray:
        """Create heatmap overlay on original image."""
        # Resize CAM to match original image size
        cam_resized = cv2.resize(cam, (224, 224))
        
        # Normalize CAM to [0, 1]
        cam_normalized = (cam_resized - cam_resized.min()) / (cam_resized.max() - cam_resized.min())
        
        # Create heatmap
        heatmap = cv2.applyColorMap(np.uint8(255 * cam_normalized), cv2.COLORMAP_JET)
        heatmap = cv2.cvtColor(heatmap, cv2.COLOR_BGR2RGB)
        heatmap = heatmap.astype(np.float32) / 255.0
        
        # Convert original image to proper format
        original_normalized = original_image.astype(np.float32)
        
        # Blend heatmap with original image
        alpha = 0.4  # Transparency factor
        blended = alpha * heatmap + (1 - alpha) * original_normalized
        
        # Ensure values are in [0, 1] range
        blended = np.clip(blended, 0, 1)
        
        return blended

    def is_available(self) -> bool:
        """Check if explainability service is available and configured."""
        if not self.config.heatmap_enabled:
            return False
        
        try:
            # Try to import required dependencies
            import torch
            import torchvision
            from grad_cam import GradCAM
            return True
        except ImportError:
            logger.warning("Grad-CAM dependencies not available")
            return False