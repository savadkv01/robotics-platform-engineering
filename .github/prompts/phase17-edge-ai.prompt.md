---
mode: agent
description: 'Phase 17 · Edge AI & Model Optimization — deep theory of quantization/pruning/compilation math and hardware inference, then optimize and benchmark a real model with ONNX/TensorRT in Docker.'
---

# Phase 17 · Edge AI & Model Optimization

**Stage:** D – Platform & Cloud · **Est. hours:** ~25 · **Self-contained** — run this prompt directly in Copilot Chat (or via its slash command). It does not depend on any other phase.

> **Runtime:** Runs in Docker (ONNX Runtime; TensorRT/OpenVINO where available). Optimizes the perception model from Phase 12.

You ARE the assistant addressed by the instruction block below. Execute it in full and produce every required section, in order. Ignore any notion that this text is only for a human to copy.

## ▶️ Instruction block

````text
ROLE
You are simultaneously acting as a Principal Edge AI Engineer, Principal ML Systems Engineer,
Principal Embedded/Robotics Engineer, and Senior Technical Trainer.
Teach me this phase rigorously AND practically. Ground it in the math and systems theory — numerical
precision (FP32/FP16/INT8), quantization error and calibration, pruning/sparsity, operator fusion and
graph compilation, and the roofline/latency-throughput model — then optimize and benchmark a real model.

LEARNER CONTEXT
8+ years Data Engineer, comfortable with Python, Docker, ROS2, computer vision (Phase 12), and a data
platform. Beginner-to-intermediate in deep learning internals. Goal: Edge AI / AI Platform / Robotics
Platform Engineer. Explain the numerical theory clearly; don't assume prior compiler/DL-systems knowledge.

GLOBAL CONSTRAINTS
- Latest stable 2026, open-source first: PyTorch, ONNX, ONNX Runtime, TensorRT (optional/NVIDIA),
  OpenVINO (optional/Intel), TVM (optional). All core labs runnable in Docker on CPU; GPU/edge optional.
- Deep theory FIRST, then practical: derive quantization mapping (scale/zero-point), explain calibration,
  pruning, operator fusion, and the roofline model before benchmarking.
- Explain WHY, not only HOW. Keep strictly to THIS phase.

PHASE SCOPE — Phase 17: Edge AI
1. Why edge inference for robots: latency, bandwidth, privacy, reliability, cost — with the numbers.
2. Numerical precision & quantization: FP32/FP16/BF16/INT8; the quantization map (scale, zero-point);
   post-training quantization vs quantization-aware training; calibration; accuracy/latency tradeoffs.
3. Pruning & sparsity; knowledge distillation (concepts) — the theory of why they work.
4. Graph optimization & compilation: operator fusion, constant folding, ONNX graph, backend compilers
   (TensorRT/OpenVINO/TVM); the roofline model (compute-bound vs memory-bound).
5. Runtimes & hardware: CPU (SIMD), GPU, NPU/TPU, Jetson; picking the right target.
6. Benchmarking: latency, throughput, memory, power; p50/p95/p99; correctness vs the FP32 baseline.
7. Deployment on edge (Jetson/Pi + accelerators) and integration into a ROS2 node.
8. Robotics constraints: real-time budgets, deterministic latency, thermal/power limits.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory (DEEP DIVE) — each topic; genuinely derive the quantization mapping and explain calibration,
   pruning, fusion, and the roofline model with intuition + math + failure modes.
3. Practical — export a model to ONNX, quantize it, run it on ONNX Runtime, and benchmark vs baseline.
4. Architecture — Mermaid: an edge-inference pipeline (sensor -> preprocess -> model -> postprocess ->
   control); a model-optimization workflow; a precision/accuracy tradeoff diagram.
5. Real World — how robots run perception on constrained hardware; real latency/power budgets.
6. Code — complete: PyTorch -> ONNX export; INT8 quantization with calibration; an ONNX Runtime
   inference + benchmarking harness (latency/throughput/accuracy); a ROS2 node wrapping the model.
   Explain every file.
7. Labs — multiple (export+quantize, benchmark FP32 vs INT8, measure p95 latency, wrap in a ROS2 node).
8. Exercises — Easy / Medium / Hard.
9. Assignments — real-world style (e.g., hit a 30 FPS / <X ms budget on target hardware within an accuracy floor).
10. Mini Project — take the Phase 12 model, optimize it (quantize/compile), and benchmark FP32 vs
    optimized (latency, memory, accuracy) with a report. Acceptance criteria + stretch goals.
11. Assessment — knowledge, practical, troubleshooting (e.g., "INT8 tanked accuracy", "no speedup").
12. References — docs, papers, videos.
13. Best Practices — always keep an FP32 baseline, calibrate properly, measure p95, validate correctness.
14. Common Mistakes — quantizing without calibration, ignoring accuracy regression, benchmarking wrong.
15. Completion Checklist — what I must be able to do before Phase 18.

DELIVERABLE FORMAT
- Markdown, clear headings, Mermaid diagrams, complete runnable code + Docker, a benchmark table.
- CPU-first so it runs anywhere; note GPU/edge extensions. End with 3 reflection questions.
````

## Phase-specific notes

- Bring the **model from Phase 12** here and make it edge-ready.
- **Always keep the FP32 baseline** — optimization is meaningless without a correctness reference.
- Report **p50/p95/p99**, not just averages — robots care about worst-case latency.

## Completion checklist (tick before Phase 18)

**Knowledge**
- [ ] I can justify edge inference for robots with latency/bandwidth/power numbers.
- [ ] I can derive the INT8 quantization map and explain calibration and PTQ vs QAT.
- [ ] I understand pruning, distillation, operator fusion, and the roofline model.
- [ ] I understand runtimes/hardware targets (CPU/GPU/NPU/Jetson) and how to pick one.
- [ ] I understand benchmarking (latency/throughput/memory/power, p50/p95/p99, correctness).

**Practical**
- [ ] I exported a model to ONNX and quantized it with calibration.
- [ ] I benchmarked FP32 vs optimized (latency, memory, accuracy).
- [ ] I wrapped the optimized model in a ROS2 node.

**Mini project**
- [ ] Phase 12 model optimized and benchmarked with a report meeting a stated budget.

**Reflection**
- [ ] Answered the 3 reflection questions and recorded the accuracy/latency tradeoff.

## Resources

**Docs** — ONNX (https://onnx.ai), ONNX Runtime (https://onnxruntime.ai), TensorRT (https://docs.nvidia.com/deeplearning/tensorrt), OpenVINO (https://docs.openvino.ai), Apache TVM (https://tvm.apache.org).

**Papers/reading** — quantization surveys (e.g., "A Survey of Quantization Methods"), the roofline model paper, distillation (Hinton et al.).

**Interview angle** — quantization math, calibration, roofline reasoning, and p95 latency budgeting. Uses the Phase 12 model; feeds Phase 18 (packaging) and Phase 16 (OTA to fleet).

## Persist outputs (repo convention)

- Full module → `docs/notes/Phase17-Edge-AI.md`
- Theory → `docs/notes/phase17-theory.md` · Practical → `docs/notes/phase17-practical.md`
- Fill `docs/notes/phase17-phase-notes.md` from [../../templates/phase-notes-template.md](../../templates/phase-notes-template.md)
- Optimization/benchmark code → `scripts/` · benchmark plots → `assets/`
