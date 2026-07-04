---
mode: agent
description: 'Phase 21 · Capstone Design — generate the complete enterprise robotics platform design document (C4 diagrams, ADRs, tech selection, cost model, delivery plan).'
---

# Phase 21 · Capstone Design

Run Phase 21 of the **Robotics Platform Engineer Learning** curriculum.

Read the full phase prompt and treat its fenced instruction block (ROLE … DELIVERABLE FORMAT) as your task: [Phase 21 prompt](../../prompts/Phase21/Prompt.md)

Instructions:
- Open and read `prompts/Phase21/Prompt.md`, then execute the instruction block inside it fully. You ARE the assistant it addresses — ignore any meta-text telling a human to "copy the block into Copilot Chat".
- Produce ALL 15 required sections in order: Overview, Theory, Practical, Architecture (Mermaid), Real World, Code/Artifacts, Labs, Exercises (Easy/Medium/Hard), Assignments, Mini Project, Assessment, References, Best Practices, Common Mistakes, Completion Checklist.
- Honor the global constraints: latest 2026, open-source first, must be implementable LOCALLY with Docker + simulation in Phase 22. Design ONE end-to-end enterprise robotics platform: full C4 diagram set, ≥5 ADRs, interface/contract spec, risk register, cost model, and an incremental delivery plan. Explain WHY, tradeoffs, cost.
- Keep strictly to Phase 21 scope. End with 3 reflection questions.
- **Document for future reference:** after generating, persist everything into the repo — save the full module to `docs/notes/Phase21-Capstone-Design.md`, the **Theory** section to `docs/notes/phase21-theory.md`, and the **Practical** work (design doc, C4 diagrams, cost model) to `docs/notes/phase21-practical.md`. Put diagrams/exports under `assets/`, ADRs under `docs/adr/`, and fill in `docs/notes/phase21-phase-notes.md` from `templates/phase-notes-template.md`.

Learner profile (self-contained): 8+ years Data Engineer (Azure) who has studied ROS2, simulation, perception, navigation, AI, robotics data engineering, cloud robotics, edge AI, MLOps, platform engineering, and enterprise architecture. Goal: Robotics Platform / Cloud Robotics / Enterprise Architect; possibly a startup.
