# Tech Stack for FreshLens

- Python 3.11+
- UI: Streamlit
- ML Training: PyTorch + TorchVision
- Edge Inference: ONNX Runtime (INT8 when possible)
- Federated Learning: Flower (flwr)
- Optional XAI: Grad-CAM
- Registry: filesystem or MinIO (S3 compatible)
- Package manager: uv or poetry
- Tooling: ruff, black, mypy, bandit, pytest
- Observability: JSON logs, request IDs, `/health`, simple metrics panel
- Environments: cpu (default), gpu (optional)
