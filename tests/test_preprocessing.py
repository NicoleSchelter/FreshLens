"""Tests for image preprocessing."""

import numpy as np
import pytest
from PIL import Image

from freshlens.data.exceptions import ValidationError
from freshlens.logic.preprocessing import ImagePreprocessor


class TestImagePreprocessor:
    """Test ImagePreprocessor class."""

    def test_preprocess_numpy_array(self):
        """Test preprocessing numpy array input."""
        preprocessor = ImagePreprocessor()
        
        # Create test image (300x300x3 RGB)
        input_image = np.random.randint(0, 255, (300, 300, 3), dtype=np.uint8)
        
        result = preprocessor.preprocess(input_image)
        
        # Check output shape (should be resized to 224x224x3)
        assert result.shape == (224, 224, 3)
        assert result.dtype == np.float32
        assert 0.0 <= result.min() <= result.max() <= 1.0

    def test_preprocess_pil_image(self):
        """Test preprocessing PIL Image input."""
        preprocessor = ImagePreprocessor()
        
        # Create test PIL image
        input_image = Image.new("RGB", (300, 300), color="red")
        
        result = preprocessor.preprocess(input_image)
        
        assert result.shape == (224, 224, 3)
        assert result.dtype == np.float32
        assert 0.0 <= result.min() <= result.max() <= 1.0

    def test_preprocess_grayscale_conversion(self):
        """Test preprocessing grayscale image."""
        preprocessor = ImagePreprocessor()
        
        # Create grayscale image
        input_image = np.random.randint(0, 255, (300, 300), dtype=np.uint8)
        
        result = preprocessor.preprocess(input_image)
        
        # Should be converted to RGB
        assert result.shape == (224, 224, 3)
        assert result.dtype == np.float32

    def test_preprocess_rgba_conversion(self):
        """Test preprocessing RGBA image."""
        preprocessor = ImagePreprocessor()
        
        # Create RGBA image
        input_image = np.random.randint(0, 255, (300, 300, 4), dtype=np.uint8)
        
        result = preprocessor.preprocess(input_image)
        
        # Should be converted to RGB
        assert result.shape == (224, 224, 3)
        assert result.dtype == np.float32

    def test_preprocess_already_normalized(self):
        """Test preprocessing already normalized float32 image."""
        preprocessor = ImagePreprocessor()
        
        # Create normalized float32 image
        input_image = np.random.rand(300, 300, 3).astype(np.float32)
        
        result = preprocessor.preprocess(input_image)
        
        assert result.shape == (224, 224, 3)
        assert result.dtype == np.float32
        assert 0.0 <= result.min() <= result.max() <= 1.0

    def test_preprocess_validation_empty_image(self):
        """Test validation with empty image."""
        preprocessor = ImagePreprocessor()
        
        empty_image = np.array([])
        
        with pytest.raises(ValidationError, match="Empty image"):
            preprocessor.preprocess(empty_image)

    def test_preprocess_validation_wrong_dimensions(self):
        """Test validation with wrong dimensions."""
        preprocessor = ImagePreprocessor()
        
        # 1D array
        wrong_image = np.random.randint(0, 255, (100,), dtype=np.uint8)
        
        with pytest.raises(ValidationError, match="Expected 2D or 3D image"):
            preprocessor.preprocess(wrong_image)

    def test_preprocess_validation_too_small(self):
        """Test validation with too small image."""
        preprocessor = ImagePreprocessor()
        
        # Very small image
        small_image = np.random.randint(0, 255, (10, 10, 3), dtype=np.uint8)
        
        with pytest.raises(ValidationError, match="Image too small"):
            preprocessor.preprocess(small_image)

    def test_preprocess_validation_too_large(self):
        """Test validation with too large image."""
        preprocessor = ImagePreprocessor()
        
        # Very large image (this would be memory intensive, so we mock the validation)
        # In practice, we'd create a smaller image and patch the validation
        large_image = np.random.randint(0, 255, (5000, 5000, 3), dtype=np.uint8)
        
        with pytest.raises(ValidationError, match="Image too large"):
            preprocessor.preprocess(large_image)

    def test_postprocess_for_display(self):
        """Test postprocessing for display."""
        preprocessor = ImagePreprocessor()
        
        # Create normalized float32 image
        input_image = np.random.rand(224, 224, 3).astype(np.float32)
        
        result = preprocessor.postprocess_for_display(input_image)
        
        assert result.shape == (224, 224, 3)
        assert result.dtype == np.uint8
        assert 0 <= result.min() <= result.max() <= 255

    def test_postprocess_uint8_passthrough(self):
        """Test postprocessing with uint8 input."""
        preprocessor = ImagePreprocessor()
        
        # Create uint8 image
        input_image = np.random.randint(0, 255, (224, 224, 3), dtype=np.uint8)
        
        result = preprocessor.postprocess_for_display(input_image)
        
        assert result.shape == (224, 224, 3)
        assert result.dtype == np.uint8
        assert np.array_equal(result, input_image)

    def test_preprocess_bytes_input(self):
        """Test preprocessing bytes input (JPEG/PNG data)."""
        preprocessor = ImagePreprocessor()
        
        # Create a simple image and convert to bytes
        pil_image = Image.new("RGB", (300, 300), color="blue")
        import io
        img_bytes = io.BytesIO()
        pil_image.save(img_bytes, format="PNG")
        img_bytes = img_bytes.getvalue()
        
        result = preprocessor.preprocess(img_bytes)
        
        assert result.shape == (224, 224, 3)
        assert result.dtype == np.float32
        assert 0.0 <= result.min() <= result.max() <= 1.0

    def test_preprocess_invalid_bytes(self):
        """Test preprocessing with invalid bytes."""
        preprocessor = ImagePreprocessor()
        
        invalid_bytes = b"not_an_image"
        
        with pytest.raises(ValidationError, match="Could not decode image from bytes"):
            preprocessor.preprocess(invalid_bytes)

    def test_preprocess_unsupported_type(self):
        """Test preprocessing with unsupported input type."""
        preprocessor = ImagePreprocessor()
        
        with pytest.raises(ValidationError, match="Unsupported image type"):
            preprocessor.preprocess("not_an_image")  # type: ignore