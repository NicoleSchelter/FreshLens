"""Image preprocessing utilities."""

import cv2
import numpy as np
from PIL import Image
from loguru import logger

from freshlens.config import get_config
from freshlens.data.exceptions import ValidationError


class ImagePreprocessor:
    """Handles image preprocessing for inference."""

    def __init__(self) -> None:
        """Initialize image preprocessor."""
        self.config = get_config()
        self.target_size = self.config.model_input_size
        
    def preprocess(self, image_input: np.ndarray | Image.Image | bytes) -> np.ndarray:
        """
        Preprocess image for model inference.
        
        Args:
            image_input: Input image in various formats
            
        Returns:
            Preprocessed image tensor (H, W, C) in float32 [0, 1] range
            
        Raises:
            ValidationError: If image processing fails
        """
        try:
            # Convert to numpy array
            image_array = self._to_numpy_array(image_input)
            
            # Validate input
            self._validate_image(image_array)
            
            # Resize to target size
            resized = self._resize_image(image_array)
            
            # Normalize to [0, 1] range
            normalized = self._normalize_image(resized)
            
            logger.debug(f"Preprocessed image: {normalized.shape}, dtype={normalized.dtype}")
            return normalized
            
        except Exception as e:
            logger.error(f"Image preprocessing failed: {e}")
            raise ValidationError(f"Image preprocessing failed: {e}") from e

    def _to_numpy_array(self, image_input: np.ndarray | Image.Image | bytes) -> np.ndarray:
        """Convert various image formats to numpy array."""
        if isinstance(image_input, np.ndarray):
            return image_input
        elif isinstance(image_input, Image.Image):
            return np.array(image_input)
        elif isinstance(image_input, bytes):
            # Decode bytes to image
            nparr = np.frombuffer(image_input, np.uint8)
            image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            if image is None:
                raise ValidationError("Could not decode image from bytes")
            return cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        else:
            raise ValidationError(f"Unsupported image type: {type(image_input)}")

    def _validate_image(self, image: np.ndarray) -> None:
        """Validate input image."""
        if image.size == 0:
            raise ValidationError("Empty image")
        
        if image.ndim not in [2, 3]:
            raise ValidationError(f"Expected 2D or 3D image, got {image.ndim}D")
        
        if image.ndim == 3 and image.shape[2] not in [1, 3, 4]:
            raise ValidationError(f"Expected 1, 3, or 4 channels, got {image.shape[2]}")
        
        # Check for reasonable image size
        height, width = image.shape[:2]
        if height < 32 or width < 32:
            raise ValidationError(f"Image too small: {width}x{height}")
        if height > 4096 or width > 4096:
            raise ValidationError(f"Image too large: {width}x{height}")

    def _resize_image(self, image: np.ndarray) -> np.ndarray:
        """Resize image to target size."""
        target_height, target_width = self.target_size
        
        # Convert grayscale to RGB if needed
        if image.ndim == 2:
            image = cv2.cvtColor(image, cv2.COLOR_GRAY2RGB)
        elif image.ndim == 3 and image.shape[2] == 4:
            # Convert RGBA to RGB
            image = cv2.cvtColor(image, cv2.COLOR_RGBA2RGB)
        
        # Resize using high-quality interpolation
        resized = cv2.resize(
            image, 
            (target_width, target_height), 
            interpolation=cv2.INTER_LANCZOS4
        )
        
        return resized

    def _normalize_image(self, image: np.ndarray) -> np.ndarray:
        """Normalize image to [0, 1] range."""
        if image.dtype == np.uint8:
            normalized = image.astype(np.float32) / 255.0
        elif image.dtype == np.float32:
            # Assume already in [0, 1] or [0, 255] range
            if image.max() > 1.0:
                normalized = image / 255.0
            else:
                normalized = image
        else:
            # Convert to float32 and normalize
            normalized = image.astype(np.float32)
            if normalized.max() > 1.0:
                normalized = normalized / 255.0
        
        # Ensure values are in [0, 1] range
        normalized = np.clip(normalized, 0.0, 1.0)
        
        return normalized

    def postprocess_for_display(self, image: np.ndarray) -> np.ndarray:
        """Convert processed image back to display format."""
        if image.dtype == np.float32:
            # Convert from [0, 1] to [0, 255] uint8
            display_image = (image * 255).astype(np.uint8)
        else:
            display_image = image.astype(np.uint8)
        
        return display_image