"""Tests for ONNX inference service."""

import numpy as np
import pytest
from unittest.mock import Mock, patch

from freshlens.data.exceptions import (
    InferenceError,
    ModelLoadError,
    ModelNotLoadedError,
    ValidationError,
)
from freshlens.data.models import FoodClass
from freshlens.services.onnx_inference import ONNXInferenceService


class TestONNXInferenceService:
    """Test ONNXInferenceService class."""

    def test_init(self):
        """Test service initialization."""
        service = ONNXInferenceService()
        
        assert service.session is None
        assert service.model_version == "unknown"
        assert not service.is_model_loaded()

    @patch("freshlens.services.onnx_inference.ort.InferenceSession")
    def test_load_model_success(self, mock_session, mock_model_file):
        """Test successful model loading."""
        # Mock ONNX session
        mock_session_instance = Mock()
        mock_session_instance.get_inputs.return_value = [Mock(name="input")]
        mock_session_instance.get_outputs.return_value = [Mock(name="output")]
        mock_session.return_value = mock_session_instance
        
        service = ONNXInferenceService()
        service.load_model(str(mock_model_file))
        
        assert service.is_model_loaded()
        assert service.session == mock_session_instance
        assert service.input_name == "input"
        assert service.output_name == "output"

    def test_load_model_file_not_found(self):
        """Test model loading with non-existent file."""
        service = ONNXInferenceService()
        
        with pytest.raises(ModelLoadError, match="Failed to load model"):
            service.load_model("non_existent_model.onnx")

    @patch("freshlens.services.onnx_inference.ort.InferenceSession")
    def test_load_model_onnx_error(self, mock_session, mock_model_file):
        """Test model loading with ONNX error."""
        mock_session.side_effect = Exception("ONNX error")
        
        service = ONNXInferenceService()
        
        with pytest.raises(ModelLoadError, match="Failed to load model"):
            service.load_model(str(mock_model_file))

    def test_predict_no_model_loaded(self):
        """Test prediction without loaded model."""
        service = ONNXInferenceService()
        
        # Create valid input
        image = np.random.rand(224, 224, 3).astype(np.float32)
        
        with pytest.raises(ModelNotLoadedError, match="No model loaded"):
            service.predict(image)

    @patch("freshlens.services.onnx_inference.ort.InferenceSession")
    def test_predict_success(self, mock_session, mock_model_file):
        """Test successful prediction."""
        # Mock ONNX session
        mock_session_instance = Mock()
        mock_session_instance.get_inputs.return_value = [Mock(name="input")]
        mock_session_instance.get_outputs.return_value = [Mock(name="output")]
        
        # Mock prediction output (3-class probabilities)
        mock_outputs = [np.array([[0.8, 0.15, 0.05]])]  # Batch dimension included
        mock_session_instance.run.return_value = mock_outputs
        
        mock_session.return_value = mock_session_instance
        
        service = ONNXInferenceService()
        service.load_model(str(mock_model_file))
        
        # Create valid input
        image = np.random.rand(224, 224, 3).astype(np.float32)
        
        result = service.predict(image)
        
        assert result.label == FoodClass.FRESH  # Highest probability
        assert result.confidence == 0.8
        assert result.processing_time_ms > 0
        assert result.model_version is not None
        assert result.raw_probabilities is not None

    def test_predict_invalid_input_dimensions(self):
        """Test prediction with invalid input dimensions."""
        service = ONNXInferenceService()
        service.session = Mock()  # Mock loaded model
        
        # Wrong dimensions
        image = np.random.rand(100, 100, 3).astype(np.float32)
        
        with pytest.raises(ValidationError, match="Expected image shape"):
            service.predict(image)

    def test_predict_invalid_input_dtype(self):
        """Test prediction with invalid input dtype."""
        service = ONNXInferenceService()
        service.session = Mock()  # Mock loaded model
        
        # Wrong dtype
        image = np.random.randint(0, 255, (224, 224, 3), dtype=np.uint8)
        
        with pytest.raises(ValidationError, match="Expected float32 dtype"):
            service.predict(image)

    def test_predict_invalid_input_range(self):
        """Test prediction with invalid input range."""
        service = ONNXInferenceService()
        service.session = Mock()  # Mock loaded model
        
        # Values outside [0, 1] range
        image = np.random.rand(224, 224, 3).astype(np.float32) * 2  # [0, 2] range
        
        with pytest.raises(ValidationError, match="Image values should be normalized"):
            service.predict(image)

    @patch("freshlens.services.onnx_inference.ort.InferenceSession")
    def test_predict_inference_error(self, mock_session, mock_model_file):
        """Test prediction with inference error."""
        # Mock ONNX session
        mock_session_instance = Mock()
        mock_session_instance.get_inputs.return_value = [Mock(name="input")]
        mock_session_instance.get_outputs.return_value = [Mock(name="output")]
        mock_session_instance.run.side_effect = Exception("Inference failed")
        
        mock_session.return_value = mock_session_instance
        
        service = ONNXInferenceService()
        service.load_model(str(mock_model_file))
        
        # Create valid input
        image = np.random.rand(224, 224, 3).astype(np.float32)
        
        with pytest.raises(InferenceError, match="Prediction failed"):
            service.predict(image)

    def test_get_model_info_no_model(self):
        """Test getting model info without loaded model."""
        service = ONNXInferenceService()
        
        info = service.get_model_info()
        
        assert info["status"] == "no_model_loaded"

    @patch("freshlens.services.onnx_inference.ort.InferenceSession")
    def test_get_model_info_with_model(self, mock_session, mock_model_file):
        """Test getting model info with loaded model."""
        # Mock ONNX session
        mock_session_instance = Mock()
        mock_session_instance.get_inputs.return_value = [Mock(name="test_input")]
        mock_session_instance.get_outputs.return_value = [Mock(name="test_output")]
        mock_session.return_value = mock_session_instance
        
        service = ONNXInferenceService()
        service.load_model(str(mock_model_file))
        
        info = service.get_model_info()
        
        assert info["status"] == "loaded"
        assert info["input_name"] == "test_input"
        assert info["output_name"] == "test_output"
        assert "providers" in info

    @patch("freshlens.services.onnx_inference.ort.get_available_providers")
    def test_get_providers_gpu_available(self, mock_get_providers):
        """Test provider selection with GPU available."""
        mock_get_providers.return_value = ["CUDAExecutionProvider", "CPUExecutionProvider"]
        
        service = ONNXInferenceService()
        
        assert "CUDAExecutionProvider" in service.providers
        assert "CPUExecutionProvider" in service.providers

    @patch("freshlens.services.onnx_inference.ort.get_available_providers")
    def test_get_providers_cpu_only(self, mock_get_providers):
        """Test provider selection with CPU only."""
        mock_get_providers.return_value = ["CPUExecutionProvider"]
        
        service = ONNXInferenceService()
        
        assert service.providers == ["CPUExecutionProvider"]