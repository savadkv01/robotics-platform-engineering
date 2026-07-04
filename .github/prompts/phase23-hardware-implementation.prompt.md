---
mode: agent
description: 'Phase 23 · Hardware Implementation — generate the complete, safety-first build guide to assemble and program a real small mobile robot from zero hardware knowledge.'
---

# Phase 23 · Hardware Implementation

Run Phase 23 of the **Robotics Platform Engineer Learning** curriculum.

Read the full phase prompt and treat its fenced instruction block (ROLE … DELIVERABLE FORMAT) as your task: [Phase 23 prompt](../../prompts/Phase23/Prompt.md)

Instructions:
- Open and read `prompts/Phase23/Prompt.md`, then execute the instruction block inside it fully. You ARE the assistant it addresses — ignore any meta-text telling a human to "copy the block into Copilot Chat".
- Produce ALL 15 required sections in order: Overview, Theory, Practical, Architecture (Mermaid), Real World, Code, Labs, Exercises (Easy/Medium/Hard), Assignments, Mini Project, Assessment, References, Best Practices, Common Mistakes, Completion Checklist.
- Honor the global constraints: assume I have NEVER touched hardware — explain EVERYTHING from zero, SAFETY FIRST at every step (measure before powering, check polarity, common ground, level shifting, emergency stop). Latest 2026: Raspberry Pi 5 + ROS2 Jazzy, ESP32/micro-ROS optional, minimum-viable BOM. Bring up ONE subsystem at a time with tests. Include pinout tables and complete real-robot ROS2 config. Explain WHY not only HOW.
- Keep strictly to Phase 23 scope. End with 3 reflection questions + a safety self-quiz.
- **Document for future reference:** after generating, persist everything into the repo — save the full module to `docs/notes/Phase23-Hardware-Implementation.md`, the **Theory** section to `docs/notes/phase23-theory.md`, and the **Practical** work (wiring, pinouts, bring-up steps, commands, configs, results, photos) to `docs/notes/phase23-practical.md`. Put runnable code under `scripts/`, diagrams/exports under `assets/`, and fill in `docs/notes/phase23-phase-notes.md` from `templates/phase-notes-template.md`.

Learner profile (self-contained): 8+ years Data Engineer (Azure), now strong in software/ROS2/simulation/AI/data/cloud/MLOps with a simulated capstone; did Phase 05–07 basics but still a hardware beginner. Goal: Robotics Platform / Autonomous Systems Engineer; eventually build products.
