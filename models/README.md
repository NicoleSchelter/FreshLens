# FreshLens Models

This directory contains ONNX models for food freshness detection.

## Model Requirements

- **Format**: ONNX (Open Neural Network Exchange)
- **Input**: 224x224x3 RGB images, normalized to [0, 1] range
- **Output**: 3-class probabilities (fresh, borderline, spoiled)
- **Size**: ≤ 100 MB (quantized INT8 preferred)

## Model Structure

```
Input: [batch_size, 3, 224, 224] (NCHW format)
Output: [batch_size, 3] (class probabilities)
```

## Classes

- **0**: Fresh
- **1**: Borderline
- **2**: Spoiled

## Creating a Model

To create a compatible ONNX model:

1. **Train with PyTorch**:
   ```python
   import torch
   import torch.nn as nn
   from torchvision import models
   
   # Create model
   model = models.resnet18(pretrained=True)
   model.fc = nn.Linear(model.fc.in_features, 3)
   
   # Train your model...
   
   # Export to ONNX
   dummy_input = torch.randn(1, 3, 224, 224)
   torch.onnx.export(
       model,
       dummy_input,
       "food_classifier.onnx",
       input_names=["input"],
       output_names=["output"],
       dynamic_axes={"input": {0: "batch_size"}, "output": {0: "batch_size"}}
   )
   ```

2. **Quantize for Edge Deployment**:
   ```python
   import onnx
   from onnxruntime.quantization import quantize_dynamic, QuantType
   
   quantize_dynamic(
       "food_classifier.onnx",
       "food_classifier_int8.onnx",
       weight_type=QuantType.QInt8
   )
   ```

## Example Models

For development and testing, you can use:

- **ResNet18-based**: Good balance of accuracy and speed
- **MobileNetV2**: Optimized for mobile/edge devices
- **EfficientNet-B0**: High accuracy with reasonable size

## Model Validation

Test your model with:

```bash
freshlens predict test_image.jpg --model-path your_model.onnx
```

## Performance Targets

- **Inference Time**: < 3 seconds (95th percentile)
- **Model Size**: < 100 MB
- **Accuracy**: > 80% on validation set
- **CPU Compatible**: Must run on CPU-only systems