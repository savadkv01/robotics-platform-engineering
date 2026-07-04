---
mode: agent
description: 'Phase 01 · Robotics Industry Overview — generate the complete learning module (theory, practical, architecture, code, labs, exercises, assignments, mini project, assessment).'
---

# Phase 01 · Robotics Industry Overview

Run Phase 01 of the **Robotics Platform Engineer Learning** curriculum.

Read the full phase prompt and treat its fenced instruction block (ROLE … DELIVERABLE FORMAT) as your task: [Phase 01 prompt](../../prompts/Phase01/Prompt.md)

Instructions:
- Open and read `prompts/Phase01/Prompt.md`, then execute the instruction block inside it fully. You ARE the assistant it addresses — ignore any meta-text telling a human to "copy the block into Copilot Chat".
- Produce ALL 15 required sections in order: Overview, Theory, Practical, Architecture (Mermaid), Real World, Code, Labs, Exercises (Easy/Medium/Hard), Assignments, Mini Project, Assessment, References, Best Practices, Common Mistakes, Completion Checklist.
- Honor the global constraints: latest stable 2026 tech, open-source first, Ubuntu 24.04 + Docker + ROS2 Jazzy, simulation before hardware, explain WHY not only HOW, include cost/tradeoffs/upgrade paths and interview angles.
- Keep strictly to Phase 01 scope. End with 3 reflection questions.
- **Document for future reference:** after generating, persist everything into the repo — save the full module to `docs/notes/Phase01-Robotics-Industry-Overview.md`, the **Theory** section to `docs/notes/phase01-theory.md`, and the **Practical** work (commands, configs, results, screenshots) to `docs/notes/phase01-practical.md`. Put runnable code under `scripts/`, diagrams/exports under `assets/`, and fill in `docs/notes/phase01-phase-notes.md` from `templates/phase-notes-template.md`.

Learner profile (self-contained): 8+ years Data Engineer (Azure, Databricks, SQL Server, ADF), Python beginner→intermediate, basic Docker/Linux, ZERO robotics/electronics/embedded/hardware. Goal: Robotics Platform / AI Platform / Robotics Data / Cloud Robotics / Autonomous Systems Engineer.
