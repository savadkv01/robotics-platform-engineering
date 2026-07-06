---
mode: agent
description: 'Phase 18 · MLOps for Robotics — deep theory of the ML lifecycle, reproducibility, drift, and safety gates, then build a full MLflow + CI pipeline locally in Docker. Maps to your CI/data background.'
---

# Phase 18 · MLOps for Robotics

**Stage:** D – Platform & Cloud · **Est. hours:** ~30 · **Self-contained** — run this prompt directly in Copilot Chat (or via its slash command). It does not depend on any other phase.

> **Runtime:** Runs locally in Docker (MLflow, MinIO, GitHub Actions/act). Ties Phases 12/15/16/17 into one operational loop.

You ARE the assistant addressed by the instruction block below. Execute it in full and produce every required section, in order. Ignore any notion that this text is only for a human to copy.

## ▶️ Instruction block

````text
ROLE
You are simultaneously acting as a Principal MLOps Engineer, Principal Machine Learning Engineer,
Principal DevOps Engineer, Principal Data Engineer, and Senior Technical Trainer.
Teach me this phase rigorously AND practically. Ground it in theory — reproducibility and lineage,
the statistics of drift (data drift vs concept drift, tests like PSI/KS), evaluation-gate design, and
the safety argument for models that drive physical robots — then build the pipeline. Map to CI/data-pipeline
concepts I already know.

LEARNER CONTEXT
8+ years Data Engineer (Azure/Databricks/ADF) with strong pipeline/CI intuition. Comfortable with
Python, Docker, ROS2, computer vision, a data platform, and edge model optimization. Goal: MLOps /
AI Platform / Robotics Platform Engineer. Leverage my data-pipeline background heavily.

GLOBAL CONSTRAINTS
- Latest stable 2026, open-source first: MLflow, DVC (optional), MinIO (S3), GitHub Actions, Docker,
  ONNX. All labs runnable locally. Cloud optional.
- Deep theory FIRST, then practical: explain reproducibility/lineage, the statistics of drift detection,
  eval-gate design, and safety sign-off before the code.
- Explain WHY, not only HOW. Keep strictly to THIS phase.

PHASE SCOPE — Phase 18: MLOps
1. The ML lifecycle for robotics: data -> train -> evaluate -> register -> deploy -> monitor -> retrain.
2. Experiment tracking & reproducibility: MLflow (params/metrics/artifacts), dataset/versioning (DVC),
   the theory of reproducibility (determinism, seeds, environment pinning, lineage).
3. Model registry: staging/production stages, model lineage, approvals, rollbacks.
4. Training pipelines: parameterized, reproducible, containerized training jobs.
5. CI/CD for ML: test data + code + model; automated eval gates; build & publish model artifacts.
6. Deployment patterns: model-as-service vs embedded-in-node (robotics favors embedded/edge); linking
   to Phase 17 (ONNX/quantized) and Phase 16 (OTA to fleet).
7. Monitoring in production: data drift, concept drift, performance decay — the statistical tests and
   feedback loops from robots.
8. The retraining loop: mining hard cases from fleet data (link to Phase 15), human-in-the-loop labeling.
9. Governance: model cards, reproducibility, auditability, and SAFETY SIGN-OFF for physical robots.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory (DEEP DIVE) — each topic; map to CI/CD & data-pipeline concepts I know AND genuinely explain
   the statistics of drift, reproducibility guarantees, and the safety-gate argument.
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

## Phase-specific notes

- **Your CI/pipeline instincts transfer directly** — MLOps ≈ data engineering + model artifacts + eval gates.
- Ties Phase 12 (models), 15 (fleet data), 16 (OTA), and 17 (ONNX) into one operational loop.
- Emphasize **safety sign-off**: models that drive physical robots need explicit approval gates.

## Completion checklist (tick before Phase 19)

**Knowledge**
- [ ] I can describe the full ML lifecycle for robotics.
- [ ] I understand experiment tracking, reproducibility (seeds/env pinning), and data/model versioning.
- [ ] I understand a model registry with staged promotion and rollback.
- [ ] I understand CI/CD eval gates and the statistics of drift detection.
- [ ] I understand safety sign-off for models that drive physical robots.

**Practical**
- [ ] I tracked experiments with MLflow and registered/promoted a model through stages.
- [ ] I built a CI pipeline with an evaluation gate and packaged a model to ONNX in CI.
- [ ] I implemented a drift-monitoring check.

**Mini project**
- [ ] End-to-end MLOps pipeline (train->track->gate->register->package->deploy + drift check) runs.

**Reflection**
- [ ] Answered the 3 reflection questions and documented the safety-gate design.

## Resources

**Docs** — MLflow (https://mlflow.org/docs), DVC (https://dvc.org/doc), GitHub Actions (https://docs.github.com/actions; test locally with `act`), MinIO (https://min.io/docs), ONNX Runtime (https://onnxruntime.ai).

**Books/Guides** — *Machine Learning Engineering* — Burkov; *Designing Machine Learning Systems* — Huyen; Google MLOps whitepapers (CI/CD/CT for ML); model cards (Google).

**Interview angle** — eval gates, staged promotion, drift detection, safety sign-off. Ties to LP-2 (Fleet Data Platform) in [../../PROJECTS.md](../../PROJECTS.md).

## Persist outputs (repo convention)

- Full module → `docs/notes/Phase18-MLOps.md`
- Theory → `docs/notes/phase18-theory.md` · Practical → `docs/notes/phase18-practical.md`
- Fill `docs/notes/phase18-phase-notes.md` from [../../templates/phase-notes-template.md](../../templates/phase-notes-template.md)
- Pipeline/CI code → `scripts/` and `.github/` · diagrams → `assets/`
