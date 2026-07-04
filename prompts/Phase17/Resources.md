# Phase 17 – Resources

## Docs
- ONNX — https://onnx.ai ; ONNX Runtime — https://onnxruntime.ai
- PyTorch export/quantization — https://pytorch.org/docs
- OpenVINO (optional, Intel) — https://docs.openvino.ai
- NVIDIA TensorRT / Jetson (optional) — https://developer.nvidia.com
- Ultralytics export docs (YOLO -> ONNX/TensorRT)

## Concepts / Papers
- Quantization (post-training & QAT) surveys
- Knowledge distillation (Hinton et al.)
- Efficient architectures (MobileNet, EfficientNet families)

## Benchmarking
- Measure warmup, p50/p95 latency, throughput, memory, and (on device) power/thermals.

## Interview Angle
- Explain INT8 calibration, execution providers, and how you meet an FPS/accuracy budget on edge.

Hardware upgrade path (Jetson): [../../HARDWARE.md](../../HARDWARE.md).
