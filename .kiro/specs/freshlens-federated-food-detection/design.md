# FreshLens System Design

## Overview

FreshLens implements a privacy-first federated learning system for food freshness detection. The system uses a strict layered architecture with local inference via ONNX Runtime and federated learning via Flower framework. All raw images remain on the client device, with only model updates transmitted for collaborative learning.

## Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────┐
│              FreshLens Client           │
├─────────────────────────────────────────┤
│  UI Layer (Streamlit)                   │
│  ├─ Photo Capture/Upload                │
│  ├─ Result Display & Heatmap            │
│  ├─ Feedback Interface                  │
│  └─ Settings & Privacy Controls         │
├─────────────────────────────────────────┤
│  Logic Layer                            │
│  ├─ Inference Orchestrator              │
│  ├─ Preprocessing Pipeline              │
│  ├─ Feedback Handler                    │
│  ├─ FL Coordinator                      │
│  └─ Metrics Collector                   │
├─────────────────────────────────────────┤
│  Service Layer                          │
│  ├─ ONNX Runtime Adapter                │
│  ├─ Flower FL Client                    │
│  ├─ Model Registry Client               │
│  ├─ Explainability Service              │
│  └─ Optional Providers (Tips/CO₂)       │
├─────────────────────────────────────────┤
│  Data Layer                             │
│  ├─ Local Model Cache                   │
│  ├─ Settings Store                      │
│  └─ Temporary Tensor Store              │
└─────────────────────────────────────────┘
                    │
                    │ HTTPS/TLS
                    │ (Model Updates Only)
                    ▼
┌─────────────────────────────────────────┐
│           FL Aggregator                 │
│  ├─ Client Sampling                     │
│  ├─ FedAvg Aggregation                  │
│  ├─ Model Versioning                    │
│  └─ Metrics Collection                  │
└─────────────────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────┐
│         Model Registry                  │
│  ├─ Model Artifacts (ONNX/PT)           │
│  ├─ Version Metadata                    │
│  └─ Performance Metrics                 │
└─────────────────────────────────────────┘
```

### Layer Responsibilities

#### UI Layer (Streamlit)
- Photo capture/upload interface
- Classification result display with color coding
- Optional heatmap visualization
- Feedback collection ("correct/incorrect")
- Privacy settings and FL opt-in/out
- Demo dashboard for metrics visualization

#### Logic Layer
- **Inference Orchestrator**: Coordinates the full prediction pipeline
- **Preprocessing**: Image resizing, normalization, tensor conversion
- **Postprocessing**: Label mapping, confidence calculation
- **Feedback Handler**: Manages user corrections and local fine-tuning
- **FL Coordinator**: Manages federated learning participation
- **Metrics Collector**: Tracks performance and accuracy metrics

#### Service Layer
- **ONNX Runtime Adapter**: Handles model loading and inference
- **Flower FL Client**: Manages federated learning communication
- **Model Registry Client**: Downloads and caches model updates
- **Explainability Service**: Generates Grad-CAM heatmaps
- **Optional Providers**: Tips/recipes and CO₂ estimation services

#### Data Layer
- **Local Model Cache**: Stores ONNX models and metadata
- **Settings Store**: User preferences and privacy settings
- **Temporary Tensor Store**: Intermediate processing artifacts (no raw images)

## Components and Interfaces

### Core Interfaces

```python
# Service Layer Interfaces
class IInferenceService(Protocol):
    def predict(self, image: np.ndarray) -> PredictionResult: ...
    def load_model(self, model_path: str) -> None: ...

class IExplainabilityService(Protocol):
    def generate_heatmap(self, image: np.ndarray, prediction: str) -> np.ndarray: ...

class IFLClient(Protocol):
    def train_local(self, feedback_data: List[FeedbackSample]) -> ModelDelta: ...
    def send_update(self, delta: ModelDelta, metrics: Dict) -> None: ...
    def pull_global_model(self) -> ModelArtifact: ...

class IModelRegistry(Protocol):
    def get_latest_model(self) -> Tuple[str, Dict]: ...
    def download_model(self, version: str, target_path: str) -> None: ...

# Data Models
@dataclass
class PredictionResult:
    label: str  # "fresh", "borderline", "spoiled"
    confidence: float  # 0.0 to 1.0
    processing_time_ms: int
    model_version: str

@dataclass
class FeedbackSample:
    image_tensor: np.ndarray  # Preprocessed tensor, not raw image
    predicted_label: str
    correct_label: str
    timestamp: datetime

@dataclass
class ModelDelta:
    weights: bytes  # Serialized weight updates
    metadata: Dict[str, Any]
    num_samples: int
```

### FL Aggregator API

```yaml
# REST API Specification
/fl/round:
  get:
    summary: Get current round information
    responses:
      200:
        schema:
          type: object
          properties:
            round_id: {type: integer}
            status: {type: string}
            participants_needed: {type: integer}

/fl/update:
  post:
    summary: Submit model update
    requestBody:
      content:
        multipart/form-data:
          schema:
            type: object
            properties:
              round_id: {type: integer}
              client_id: {type: string}
              delta: {type: string, format: binary}
              metrics: {type: string}
    responses:
      204: {description: Update accepted}

/fl/model/latest:
  get:
    summary: Download latest global model
    responses:
      200:
        content:
          application/octet-stream: {}
```

## Data Models

### Food Classification Schema
```python
FOOD_CLASSES = {
    "fresh": 0,
    "borderline": 1, 
    "spoiled": 2
}

# Model Input: 224x224x3 RGB images, normalized to [0,1]
# Model Output: 3-class softmax probabilities
```

### Privacy-Preserving Data Flow
1. **Image Capture**: Raw JPEG/PNG stored temporarily in memory
2. **Preprocessing**: Convert to tensor, resize to 224x224, normalize
3. **Inference**: Process tensor through ONNX model
4. **Result Display**: Show classification with confidence
5. **Feedback Collection**: Store tensor + labels locally (no raw image)
6. **FL Update**: Send only model weight deltas, never raw data
7. **Cleanup**: Clear temporary tensors, never persist raw images

## Error Handling

### Error Categories and Responses

1. **Invalid Image Input**
   - Detection: Image format validation, size checks
   - Response: Clear error message with retry suggestion
   - Logging: Error type and timestamp (no image data)

2. **Model Loading Failures**
   - Detection: ONNX runtime exceptions, file corruption
   - Response: Fallback to cached model or error state
   - Recovery: Automatic model re-download attempt

3. **Network Connectivity Issues**
   - Detection: HTTP timeouts, connection errors
   - Response: Continue offline operation, queue FL updates
   - Recovery: Retry with exponential backoff when online

4. **Low Confidence Predictions**
   - Detection: Confidence score below threshold (e.g., 0.6)
   - Response: Display uncertainty warning, suggest retaking photo
   - Handling: Optional heatmap to show decision factors

## Testing Strategy

### Unit Testing
- **Logic Layer**: Test preprocessing, postprocessing, feedback handling
- **Service Layer**: Mock external dependencies, test adapters
- **Data Layer**: Test caching, serialization, cleanup

### Integration Testing
- **End-to-End Inference**: Load model, process test images, verify outputs
- **FL Simulation**: Multi-client aggregation with deterministic results
- **Privacy Compliance**: Verify no raw image transmission

### Performance Testing
- **Inference Latency**: Measure p95 response times under load
- **Model Size**: Verify ONNX models stay under 100MB limit
- **Memory Usage**: Monitor tensor lifecycle and cleanup

### Security Testing
- **Data Privacy**: Network traffic analysis to verify no image leaks
- **TLS Enforcement**: Verify encrypted communication with aggregator
- **Input Validation**: Test with malformed images and payloads

## Deployment Architecture

### Development Environment
```yaml
# docker-compose.dev.yml
services:
  freshlens-client:
    build: ./client
    ports: ["8501:8501"]
    volumes: ["./models:/app/models"]
    environment:
      - FL_ENABLED=true
      - HEATMAP_ENABLED=true
  
  fl-aggregator:
    build: ./aggregator
    ports: ["8080:8080"]
    volumes: ["./models:/app/models"]
  
  model-registry:
    image: minio/minio
    ports: ["9000:9000"]
    volumes: ["./registry-data:/data"]
```

### Production Considerations
- **Horizontal Scaling**: Aggregator can run multiple instances
- **Model CDN**: Registry backed by S3/CloudFront for global distribution
- **Monitoring**: Prometheus metrics for inference latency, FL participation
- **Security**: mTLS for production, API rate limiting

## Privacy and Security Design

### Privacy-by-Design Principles
1. **Data Minimization**: Only model updates transmitted, never raw images
2. **Purpose Limitation**: Data used only for model improvement
3. **Transparency**: Clear UI indicators for data usage and FL participation
4. **User Control**: Easy opt-in/opt-out for federated learning
5. **Security**: TLS encryption for all network communication

### Federated Learning Security
- **Gradient Clipping**: Prevent gradient explosion attacks
- **Differential Privacy**: Optional noise addition to updates
- **Secure Aggregation**: Future enhancement for cryptographic privacy
- **Client Sampling**: Random selection to prevent targeting

This design ensures FreshLens meets all requirements while maintaining strict privacy standards and enabling effective federated learning for continuous model improvement.