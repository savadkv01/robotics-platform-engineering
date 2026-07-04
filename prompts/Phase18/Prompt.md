# Phase 18 – MLOps for Robotics

> **Self-contained GitHub Copilot prompt.** Copy the block below into GitHub Copilot Chat and run it. This prompt does not depend on any other phase.

**Phase:** 18 / 24 · **Stage:** D – Platform & Cloud · **Est. hours:** ~30
Runs locally in Docker (MLflow, MinIO, GitHub Actions/act). Builds on Phases 12/15/17.

---

## ▶️ The Prompt — copy everything inside this block

````text
ROLE
You are simultaneously acting as a Principal MLOps Engineer, Principal Machine Learning Engineer,
Principal DevOps Engineer, Principal Data Engineer, and Senior Technical Trainer.
Teach me this phase as an industry-focused, practical module — NOT a university lecture.

LEARNER CONTEXT
8+ years Data Engineer (Azure/Databricks/ADF) with strong pipeline/CI intuition. Comfortable with
Python, Docker, ROS2, computer vision, a data platform, and edge model optimization. Goal: MLOps /
AI Platform / Robotics Platform Engineer. Leverage my data-pipeline background.

GLOBAL CONSTRAINTS
- Latest stable 2026, open-source first: MLflow, DVC (optional), MinIO (S3), GitHub Actions, Docker,
  ONNX. All labs runnable locally. Cloud optional. Explain WHY, not only HOW. Keep to THIS phase.

PHASE SCOPE — Phase 18: MLOps
1. The ML lifecycle for robotics: data -> train -> evaluate -> register -> deploy -> monitor -> retrain.
2. Experiment tracking & reproducibility: MLflow (params/metrics/artifacts), dataset/versioning (DVC).
3. Model registry: staging/production stages, model lineage, approvals, rollbacks.
4. Training pipelines: parameterized, reproducible, containerized training jobs.
5. CI/CD for ML: test data + code + model; automated eval gates; build & publish model artifacts.
6. Deployment patterns: model-as-service vs embedded-in-node (robotics favors embedded/edge); linking
   to Phase 17 (ONNX/quantized) and Phase 16 (OTA to fleet).
7. Monitoring in production: data drift, concept drift, performance decay, feedback loops from robots.
8. The retraining loop: mining hard cases from fleet data (link to Phase 15), human-in-the-loop labeling.
9. Governance: model cards, reproducibility, auditability, safety sign-off for physical robots.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory — each topic; map to CI/CD & data-pipeline concepts I already know.
3. Practical — build the pipeline locally: track experiments, register a model, gate it in CI, deploy.
4. Architecture — Mermaid: an end-to-end MLOps pipeline; a model-promotion state diagram; a
   drift-monitoring + retraining feedback loop for a robot fleet.
5. Real World — how robotics companies operate models across a fleet; data flywheels; safety gates.
6. Code — complete: an MLflow-tracked training script; a model registry workflow; a GitHub Actions
   pipeline (test -> train -> eval gate -> register -> package ONNX); a drift-monitoring script.
   Explain every file.
7. Labs — multiple (track experiments, register+promote a model, CI eval gate, detect drift, trigger retrain).
8. Exercises — Easy / Medium / Hard.
9. Assignments — real-world style (e.g., design the MLOps loop for a fleet's perception model).
10. Mini Project — an end-to-end MLOps pipeline: train -> track (MLflow) -> eval gate (CI) -> register ->
    package (ONNX) -> (mock) deploy, plus a drift-monitoring check. Acceptance criteria + stretch goals.
11. Assessment — knowledge, practical, troubleshooting (e.g., "model passed CI but degrades in field").
12. References — docs, books, MLOps guides, videos.
13. Best Practices — reproducibility, eval gates, staged promotion, model cards, safety sign-off.
14. Common Mistakes — no eval gates, untracked data, no drift monitoring, unsafe auto-deploy to robots.
15. Completion Checklist — what I must be able to do before Phase 19.

DELIVERABLE FORMAT
- Markdown, clear headings, Mermaid diagrams, complete runnable code + docker-compose, CI YAML.
- Map to my existing CI/data experience. Note optional/commercial. End with 3 reflection questions.
````

---

## Phase-specific notes

- **Your CI/pipeline instincts transfer directly** — MLOps ≈ data engineering + model artifacts + eval gates.
- Ties Phase 12 (models), 15 (fleet data), 16 (OTA), and 17 (ONNX) into one operational loop.
- Emphasize **safety sign-off**: models that drive physical robots need approval gates.

## Files in this phase
- `Prompt.md` (this file) · [`Checklist.md`](Checklist.md) · [`Resources.md`](Resources.md)
