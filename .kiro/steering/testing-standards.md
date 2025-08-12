# Testing Standards — FreshLens

- Test pyramid: Unit → Integration → E2E
- Coverage goals: 85% global, 90% for `services/` and `logic/`
- Deterministic fixtures; no live HTTP in tests (use adapters/mocks)
- Markers: slow, gpu, e2e
- CI excludes gpu and slow markers by default
- Smoke tests: ONNX model load + single-image inference
- FL sim tests: 3–5 clients, 2–3 rounds, deterministic aggregation
