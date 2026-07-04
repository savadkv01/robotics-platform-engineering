# Phase 17 – Edge AI (ONNX / TensorRT / Optimization)

> **Self-contained GitHub Copilot prompt.** Copy the block below into GitHub Copilot Chat and run it. This prompt does not depend on any other phase.

**Phase:** 17 / 24 · **Stage:** D – Platform & Cloud · **Est. hours:** ~25
CPU + ONNX Runtime works everywhere. Jetson/TensorRT is an optional upgrade path.

---

## ▶️ The Prompt — copy everything inside this block

````text
ROLE
You are simultaneously acting as a Principal AI Engineer, Principal Machine Learning Engineer,
Principal Embedded Systems Engineer, and Senior Technical Trainer.
Teach me this phase as an industry-focused, practical module — NOT a university lecture.

LEARNER CONTEXT
8+ years Data Engineer. Comfortable with Python, Docker, ROS2, computer vision (Phase 12), and can
export models to ONNX. Basic hardware knowledge. Goal: AI Platform / Robotics Platform / Edge AI Engineer.

GLOBAL CONSTRAINTS
- Latest stable 2026, open-source first: ONNX, ONNX Runtime, PyTorch, OpenVINO (optional), TensorRT
  (optional, NVIDIA/Jetson). CPU path is mandatory; accelerators optional. Everything in Docker.
- Explain WHY, not only HOW. Keep strictly to THIS phase.

PHASE SCOPE — Phase 17: Edge AI
1. Why edge inference: latency, bandwidth, privacy, offline operation, cost — the robotics case.
2. Model formats & portability: PyTorch -> ONNX; the ONNX graph; opsets; ONNX Runtime execution providers.
3. Optimization techniques: operator fusion, graph optimization, pruning (concept), knowledge distillation
   (concept), choosing efficient architectures.
4. Quantization: FP32 -> FP16 -> INT8; post-training vs quantization-aware; calibration; accuracy/latency
   tradeoffs.
5. Accelerators & runtimes: CPU (ONNX Runtime), Intel (OpenVINO), NVIDIA Jetson/TensorRT, Coral/NPU
   (overview). When each is worth it.
6. Benchmarking correctly: warmup, latency vs throughput, p50/p95, memory, thermals/power on edge.
7. Deploying an optimized model inside a ROS2 perception node (tie to Phase 12/22).
8. Managing models on the edge (versioning, size, cold start) — link to Phase 18 MLOps.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory — each topic; be honest about accuracy/latency/power tradeoffs.
3. Practical — export a Phase-12 model to ONNX, optimize + quantize it, and benchmark it.
4. Architecture — Mermaid: a model optimization/deployment pipeline (train -> export -> optimize ->
   quantize -> package -> deploy); a benchmarking harness diagram.
5. Real World — edge AI on AMRs/drones/Jetson; where teams cut latency and cost.
6. Code — complete: PyTorch->ONNX export; ONNX Runtime inference with different execution providers;
   INT8 quantization with calibration; a benchmarking script (p50/p95, throughput, memory); an
   optimized-model ROS2 inference node. Explain every file.
7. Labs — multiple (export, quantize, benchmark CPU vs FP16 vs INT8, deploy to a ROS2 node).
8. Exercises — Easy / Medium / Hard.
9. Assignments — real-world style (e.g., hit a target FPS + accuracy budget on a Raspberry Pi/Jetson).
10. Mini Project — take a detection model from Phase 12, quantize it, and produce a rigorous benchmark
    comparing FP32 vs FP16 vs INT8 across CPU (and optional accelerator), with accuracy deltas.
    Acceptance criteria + stretch goals.
11. Assessment — knowledge, practical, troubleshooting (e.g., "INT8 accuracy dropped too much").
12. References — docs, papers (quantization/distillation), videos.
13. Best Practices — represent-ative calibration data, honest benchmarking, accuracy guardrails.
14. Common Mistakes — no warmup, measuring throughput as latency, over-quantizing, opset mismatches.
15. Completion Checklist — what I must be able to do before Phase 18.

DELIVERABLE FORMAT
- Markdown, clear headings, Mermaid diagrams, complete runnable code, Docker instructions.
- CPU path required; mark Jetson/TensorRT/OpenVINO as optional. End with 3 reflection questions.
````

---

## Phase-specific notes

- Use the **exact model you built in Phase 12** so the before/after comparison is meaningful.
- **Benchmark honestly** (warmup, p50/p95) — sloppy benchmarks are a classic interview red flag.
- Jetson/TensorRT is an **upgrade**; the CPU + ONNX path is enough to master the concepts.

## Files in this phase
- `Prompt.md` (this file) · [`Checklist.md`](Checklist.md) · [`Resources.md`](Resources.md)
