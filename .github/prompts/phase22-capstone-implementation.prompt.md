---
mode: agent
description: 'Phase 22 · Capstone Implementation — generate the complete build module: a running enterprise robotics platform (sim fleet + data + AI/MLOps + cloud + observability), locally in Docker.'
---

# Phase 22 · Capstone Implementation

Run Phase 22 of the **Robotics Platform Engineer Learning** curriculum.

Read the full phase prompt and treat its fenced instruction block (ROLE … DELIVERABLE FORMAT) as your task: [Phase 22 prompt](../../prompts/Phase22/Prompt.md)

Instructions:
- Open and read `prompts/Phase22/Prompt.md`, then execute the instruction block inside it fully. You ARE the assistant it addresses — ignore any meta-text telling a human to "copy the block into Copilot Chat".
- Produce ALL 15 required sections in order: Overview, Theory, Practical, Architecture (Mermaid), Real World, Code, Labs, Exercises (Easy/Medium/Hard), Assignments, Mini Project, Assessment, References, Best Practices, Common Mistakes, Completion Checklist.
- Honor the global constraints: latest 2026, open-source first, EVERYTHING runs locally with Docker (and k3s/kind) using SIMULATED robots — no physical hardware. Build INCREMENTALLY (walking skeleton first). Integrate prior phases (sim fleet, perception, nav, data platform, MLOps, cloud/OTA, observability). Deliver runnable scaffolding for each subsystem + a single one-command bring-up + a recorded demo script. Explain WHY not only HOW.
- Keep strictly to Phase 22 scope. End with 3 reflection questions.
- **Document for future reference:** after generating, persist everything into the repo — save the full module to `docs/notes/Phase22-Capstone-Implementation.md`, the **Theory** section to `docs/notes/phase22-theory.md`, and the **Practical** work (bring-up steps, commands, configs, results, screenshots) to `docs/notes/phase22-practical.md`. Put runnable code under `scripts/` (or `docker/`), diagrams/exports under `assets/`, and fill in `docs/notes/phase22-phase-notes.md` from `templates/phase-notes-template.md`.

Learner profile (self-contained): 8+ years Data Engineer (Azure) with a completed Phase-21 design and working knowledge across ROS2/simulation/perception/navigation/AI/data/cloud/edge AI/MLOps/platform engineering. Goal: Robotics Platform / Cloud Robotics Engineer; possibly a startup.
