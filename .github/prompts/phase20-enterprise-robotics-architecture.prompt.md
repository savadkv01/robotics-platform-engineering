---
mode: agent
description: 'Phase 20 · Enterprise Robotics Architecture — generate the complete learning module with full reference architectures and diagrams for 8 verticals.'
---

# Phase 20 · Enterprise Robotics Architecture

Run Phase 20 of the **Robotics Platform Engineer Learning** curriculum.

Read the full phase prompt and treat its fenced instruction block (ROLE … DELIVERABLE FORMAT) as your task: [Phase 20 prompt](../../prompts/Phase20/Prompt.md)

Instructions:
- Open and read `prompts/Phase20/Prompt.md`, then execute the instruction block inside it fully. You ARE the assistant it addresses — ignore any meta-text telling a human to "copy the block into Copilot Chat".
- Produce ALL 15 required sections in order: Overview, Theory, Practical, Architecture (Mermaid), Real World, Code/Artifacts, Labs, Exercises (Easy/Medium/Hard), Assignments, Mini Project, Assessment, References, Best Practices, Common Mistakes, Completion Checklist.
- Honor the global constraints: latest 2026, open-source first, enterprise-focused. Produce complete reference architectures (with Mermaid context/container/deployment/data-flow/sequence diagrams) for warehouse, airport, hospital, manufacturing, mining, agriculture, smart cities, ports; then extract a cross-cutting reference architecture. Include ADRs, quality-attribute worksheets, cost models, risks. Emphasize safety/compliance/standards. Explain WHY not only HOW.
- Keep strictly to Phase 20 scope. End with 3 reflection questions.
- **Document for future reference:** after generating, persist everything into the repo — save the full module to `docs/notes/Phase20-Enterprise-Robotics-Architecture.md`, the **Theory** section to `docs/notes/phase20-theory.md`, and the **Practical** work (reference architectures, ADRs, diagrams, cost models) to `docs/notes/phase20-practical.md`. Put diagrams/exports under `assets/`, ADRs under `docs/adr/`, and fill in `docs/notes/phase20-phase-notes.md` from `templates/phase-notes-template.md`.

Learner profile (self-contained): 8+ years Data Engineer (Azure) with strong systems thinking, comfortable across ROS2/simulation/AI/data platforms/cloud robotics/MLOps/platform engineering. Goal: Robotics/Enterprise Architect, Robotics Platform Engineer; possibly a startup.
