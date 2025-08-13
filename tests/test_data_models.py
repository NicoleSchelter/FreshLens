"""Tests for data models."""

from datetime import datetime

import numpy as np
import pytest

from freshlens.data.models import (
    FOOD_CLASS_MAPPING,
    FOOD_CLASS_REVERSE_MAPPING,
    FeedbackSample,
    FoodClass,
    ModelMetadata,
    PredictionResult,
)


class TestFoodClass:
    """Test FoodClass enum."""

    def test_food_class_values(self):
        """Test food class enum values."""
        assert FoodClass.FRESH.value == "fresh"
        assert FoodClass.BORDERLINE.value == "borderline"
        assert FoodClass.SPOILED.value == "spoiled"

    def test_food_class_mapping(self):
        """Test food class mapping."""
        assert FOOD_CLASS_MAPPING[0] == FoodClass.FRESH
        assert FOOD_CLASS_MAPPING[1] == FoodClass.BORDERLINE
        assert FOOD_CLASS_MAPPING[2] == FoodClass.SPOILED

    def test_reverse_mapping(self):
        """Test reverse food class mapping."""
        assert FOOD_CLASS_REVERSE_MAPPING[FoodClass.FRESH] == 0
        assert FOOD_CLASS_REVERSE_MAPPING[FoodClass.BORDERLINE] == 1
        assert FOOD_CLASS_REVERSE_MAPPING[FoodClass.SPOILED] == 2


class TestPredictionResult:
    """Test PredictionResult model."""

    def test_prediction_result_creation(self):
        """Test creating prediction result."""
        timestamp = datetime.now()
        probabilities = np.array([0.8, 0.15, 0.05])
        
        result = PredictionResult(
            label=FoodClass.FRESH,
            confidence=0.8,
            processing_time_ms=150,
            model_version="v1.0",
            timestamp=timestamp,
            raw_probabilities=probabilities,
        )
        
        assert result.label == FoodClass.FRESH
        assert result.confidence == 0.8
        assert result.processing_time_ms == 150
        assert result.model_version == "v1.0"
        assert result.timestamp == timestamp
        assert np.array_equal(result.raw_probabilities, probabilities)

    def test_prediction_result_to_dict(self):
        """Test converting prediction result to dictionary."""
        timestamp = datetime.now()
        
        result = PredictionResult(
            label=FoodClass.BORDERLINE,
            confidence=0.65,
            processing_time_ms=200,
            model_version="v2.0",
            timestamp=timestamp,
        )
        
        result_dict = result.to_dict()
        
        assert result_dict["label"] == "borderline"
        assert result_dict["confidence"] == 0.65
        assert result_dict["processing_time_ms"] == 200
        assert result_dict["model_version"] == "v2.0"
        assert result_dict["timestamp"] == timestamp.isoformat()


class TestFeedbackSample:
    """Test FeedbackSample model."""

    def test_feedback_sample_creation(self):
        """Test creating feedback sample."""
        image_tensor = np.random.rand(224, 224, 3).astype(np.float32)
        timestamp = datetime.now()
        
        sample = FeedbackSample(
            image_tensor=image_tensor,
            predicted_label=FoodClass.FRESH,
            correct_label=FoodClass.BORDERLINE,
            confidence=0.7,
            timestamp=timestamp,
        )
        
        assert np.array_equal(sample.image_tensor, image_tensor)
        assert sample.predicted_label == FoodClass.FRESH
        assert sample.correct_label == FoodClass.BORDERLINE
        assert sample.confidence == 0.7
        assert sample.timestamp == timestamp

    def test_is_correction_true(self):
        """Test is_correction when labels differ."""
        sample = FeedbackSample(
            image_tensor=np.zeros((224, 224, 3)),
            predicted_label=FoodClass.FRESH,
            correct_label=FoodClass.SPOILED,
            confidence=0.8,
            timestamp=datetime.now(),
        )
        
        assert sample.is_correction() is True

    def test_is_correction_false(self):
        """Test is_correction when labels match."""
        sample = FeedbackSample(
            image_tensor=np.zeros((224, 224, 3)),
            predicted_label=FoodClass.FRESH,
            correct_label=FoodClass.FRESH,
            confidence=0.9,
            timestamp=datetime.now(),
        )
        
        assert sample.is_correction() is False


class TestModelMetadata:
    """Test ModelMetadata model."""

    def test_model_metadata_creation(self):
        """Test creating model metadata."""
        created_at = datetime.now()
        
        metadata = ModelMetadata(
            version="v1.0",
            accuracy=0.85,
            val_loss=0.25,
            created_at=created_at,
            model_size_mb=45.2,
            onnx_opset=17,
            input_shape=(224, 224, 3),
            num_classes=3,
            training_samples=1000,
        )
        
        assert metadata.version == "v1.0"
        assert metadata.accuracy == 0.85
        assert metadata.val_loss == 0.25
        assert metadata.created_at == created_at
        assert metadata.model_size_mb == 45.2
        assert metadata.onnx_opset == 17
        assert metadata.input_shape == (224, 224, 3)
        assert metadata.num_classes == 3
        assert metadata.training_samples == 1000

    def test_model_metadata_to_dict(self):
        """Test converting metadata to dictionary."""
        created_at = datetime.now()
        
        metadata = ModelMetadata(
            version="v2.0",
            accuracy=0.90,
            val_loss=0.15,
            created_at=created_at,
            model_size_mb=50.0,
            onnx_opset=18,
            input_shape=(224, 224, 3),
            num_classes=3,
        )
        
        metadata_dict = metadata.to_dict()
        
        assert metadata_dict["version"] == "v2.0"
        assert metadata_dict["accuracy"] == 0.90
        assert metadata_dict["val_loss"] == 0.15
        assert metadata_dict["created_at"] == created_at.isoformat()
        assert metadata_dict["model_size_mb"] == 50.0
        assert metadata_dict["onnx_opset"] == 18
        assert metadata_dict["input_shape"] == [224, 224, 3]
        assert metadata_dict["num_classes"] == 3
        assert metadata_dict["training_samples"] is None

    def test_model_metadata_from_dict(self):
        """Test creating metadata from dictionary."""
        created_at = datetime.now()
        
        metadata_dict = {
            "version": "v3.0",
            "accuracy": 0.88,
            "val_loss": 0.20,
            "created_at": created_at.isoformat(),
            "model_size_mb": 48.5,
            "onnx_opset": 17,
            "input_shape": [224, 224, 3],
            "num_classes": 3,
            "training_samples": 1500,
        }
        
        metadata = ModelMetadata.from_dict(metadata_dict)
        
        assert metadata.version == "v3.0"
        assert metadata.accuracy == 0.88
        assert metadata.val_loss == 0.20
        assert metadata.created_at == created_at
        assert metadata.model_size_mb == 48.5
        assert metadata.onnx_opset == 17
        assert metadata.input_shape == (224, 224, 3)
        assert metadata.num_classes == 3
        assert metadata.training_samples == 1500