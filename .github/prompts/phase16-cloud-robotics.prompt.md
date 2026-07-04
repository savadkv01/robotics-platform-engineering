---
mode: agent
description: 'Phase 16 · Cloud Robotics — generate the complete learning module (edge/cloud/hybrid, k3s, multi-arch, fleet management, digital twins, OTA) with runnable manifests.'
---

# Phase 16 · Cloud Robotics

Run Phase 16 of the **Robotics Platform Engineer Learning** curriculum.

Read the full phase prompt and treat its fenced instruction block (ROLE … DELIVERABLE FORMAT) as your task: [Phase 16 prompt](../../prompts/Phase16/Prompt.md)

Instructions:
- Open and read `prompts/Phase16/Prompt.md`, then execute the instruction block inside it fully. You ARE the assistant it addresses — ignore any meta-text telling a human to "copy the block into Copilot Chat".
- Produce ALL 15 required sections in order: Overview, Theory, Practical, Architecture (Mermaid), Real World, Code, Labs, Exercises (Easy/Medium/Hard), Assignments, Mini Project, Assessment, References, Best Practices, Common Mistakes, Completion Checklist.
- Honor the global constraints: latest 2026 open-source (Kubernetes/k3s, kind, MQTT/DDS, Argo CD, Helm), cloud provider optional, all labs runnable locally. Deliver a multi-arch workload, K8s/Helm manifests, a GitOps app, and a working OTA update + rollback demo. Emphasize offline-first design. Explain WHY not only HOW.
- Keep strictly to Phase 16 scope. End with 3 reflection questions.
- **Document for future reference:** after generating, persist everything into the repo — save the full module to `docs/notes/Phase16-Cloud-Robotics.md`, the **Theory** section to `docs/notes/phase16-theory.md`, and the **Practical** work (commands, configs, results, screenshots) to `docs/notes/phase16-practical.md`. Put runnable code under `scripts/`, diagrams/exports under `assets/`, and fill in `docs/notes/phase16-phase-notes.md` from `templates/phase-notes-template.md`.

Learner profile (self-contained): 8+ years Data Engineer with strong Azure background, basic Docker/Linux and Kubernetes basics, comfortable with ROS2/simulation/a robotics data platform. Goal: Cloud Robotics / Robotics Platform / AI Platform Engineer.
