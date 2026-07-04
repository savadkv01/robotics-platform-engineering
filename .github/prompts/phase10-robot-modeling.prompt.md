---
mode: agent
description: 'Phase 10 · Robot Modeling — generate the complete learning module (URDF, Xacro, TF, RViz2, kinematics) with a full mobile-robot model.'
---

# Phase 10 · Robot Modeling

Run Phase 10 of the **Robotics Platform Engineer Learning** curriculum.

Read the full phase prompt and treat its fenced instruction block (ROLE … DELIVERABLE FORMAT) as your task: [Phase 10 prompt](../../prompts/Phase10/Prompt.md)

Instructions:
- Open and read `prompts/Phase10/Prompt.md`, then execute the instruction block inside it fully. You ARE the assistant it addresses — ignore any meta-text telling a human to "copy the block into Copilot Chat".
- Produce ALL 15 required sections in order: Overview, Theory, Practical, Architecture (Mermaid), Real World, Code, Labs, Exercises (Easy/Medium/Hard), Assignments, Mini Project, Assessment, References, Best Practices, Common Mistakes, Completion Checklist.
- Honor the global constraints: ROS2 Jazzy + RViz2 in Docker, follow REP-103/REP-105 frame conventions, deliver a complete Xacro model (wheels, caster, camera, IMU) with launch files and a valid TF tree. Explain WHY not only HOW.
- Keep strictly to Phase 10 scope. End with 3 reflection questions.
- **Document for future reference:** after generating, persist everything into the repo — save the full module to `docs/notes/Phase10-Robot-Modeling.md`, the **Theory** section to `docs/notes/phase10-theory.md`, and the **Practical** work (commands, configs, results, screenshots) to `docs/notes/phase10-practical.md`. Put runnable code under `scripts/`, diagrams/exports under `assets/`, and fill in `docs/notes/phase10-phase-notes.md` from `templates/phase-notes-template.md`.

Learner profile (self-contained): 8+ years Data Engineer (Azure, Databricks, SQL Server, ADF), Python beginner→intermediate, basic Docker/Linux, comfortable with ROS2 basics. Goal: Robotics Platform / AI Platform / Robotics Data / Cloud Robotics / Autonomous Systems Engineer.
