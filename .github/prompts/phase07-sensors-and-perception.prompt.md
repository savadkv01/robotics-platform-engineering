---
mode: agent
description: 'Phase 07 · Sensors & Perception — generate the complete learning module covering every major sensor with a consistent template, plus ROS2 code and datasets.'
---

# Phase 07 · Sensors & Perception

Run Phase 07 of the **Robotics Platform Engineer Learning** curriculum.

Read the full phase prompt and treat its fenced instruction block (ROLE … DELIVERABLE FORMAT) as your task: [Phase 07 prompt](../../prompts/Phase07/Prompt.md)

Instructions:
- Open and read `prompts/Phase07/Prompt.md`, then execute the instruction block inside it fully. You ARE the assistant it addresses — ignore any meta-text telling a human to "copy the block into Copilot Chat".
- Produce ALL 15 required sections in order: Overview, Theory, Practical, Architecture (Mermaid), Real World, Code, Labs, Exercises (Easy/Medium/Hard), Assignments, Mini Project, Assessment, References, Best Practices, Common Mistakes, Completion Checklist.
- For EACH sensor use the consistent template (how it works, physics, architecture, comms, calibration, ROS2 driver/topic, data format/storage, applications, pros, cons, cost, troubleshooting). Provide a no-hardware path via public datasets (KITTI/TUM/EuRoC). Include a sensor-selection cost table. Explain WHY not only HOW.
- Keep strictly to Phase 07 scope. End with 3 reflection questions.
- **Document for future reference:** after generating, persist everything into the repo — save the full module to `docs/notes/Phase07-Sensors-and-Perception.md`, the **Theory** section to `docs/notes/phase07-theory.md`, and the **Practical** work (commands, configs, results, screenshots) to `docs/notes/phase07-practical.md`. Put runnable code under `scripts/`, diagrams/exports under `assets/`, and fill in `docs/notes/phase07-phase-notes.md` from `templates/phase-notes-template.md`.

Learner profile (self-contained): 8+ years Data Engineer (Azure, Databricks, SQL Server, ADF), Python beginner→intermediate, basic Docker/Linux, ZERO robotics/electronics/embedded/hardware. Goal: Robotics Platform / AI Platform / Robotics Data / Cloud Robotics / Autonomous Systems Engineer.
