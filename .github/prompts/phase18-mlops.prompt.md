---
mode: agent
description: 'Phase 18 · MLOps for Robotics — generate the complete learning module (MLflow tracking, registry, CI/CD eval gates, drift monitoring, retraining, safety sign-off) with runnable pipelines.'
---

# Phase 18 · MLOps for Robotics

Run Phase 18 of the **Robotics Platform Engineer Learning** curriculum.

Read the full phase prompt and treat its fenced instruction block (ROLE … DELIVERABLE FORMAT) as your task: [Phase 18 prompt](../../prompts/Phase18/Prompt.md)

Instructions:
- Open and read `prompts/Phase18/Prompt.md`, then execute the instruction block inside it fully. You ARE the assistant it addresses — ignore any meta-text telling a human to "copy the block into Copilot Chat".
- Produce ALL 15 required sections in order: Overview, Theory, Practical, Architecture (Mermaid), Real World, Code, Labs, Exercises (Easy/Medium/Hard), Assignments, Mini Project, Assessment, References, Best Practices, Common Mistakes, Completion Checklist.
- Honor the global constraints: latest 2026 open-source (MLflow, DVC optional, MinIO, GitHub Actions, Docker, ONNX), runnable locally. Map to my CI/data-pipeline experience. Deliver an end-to-end pipeline: train → track → CI eval gate → register → package ONNX → (mock) deploy + drift monitoring. Emphasize safety sign-off for models that drive physical robots. Explain WHY not only HOW.
- Keep strictly to Phase 18 scope. End with 3 reflection questions.
- **Document for future reference:** after generating, persist everything into the repo — save the full module to `docs/notes/Phase18-MLOps.md`, the **Theory** section to `docs/notes/phase18-theory.md`, and the **Practical** work (commands, configs, results, screenshots) to `docs/notes/phase18-practical.md`. Put runnable code under `scripts/`, diagrams/exports under `assets/`, and fill in `docs/notes/phase18-phase-notes.md` from `templates/phase-notes-template.md`.

Learner profile (self-contained): 8+ years Data Engineer (Azure/Databricks/ADF) with strong pipeline/CI intuition, comfortable with Python/Docker/ROS2/computer vision/a data platform/edge optimization. Goal: MLOps / AI Platform / Robotics Platform Engineer.
