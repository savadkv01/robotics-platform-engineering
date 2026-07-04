---
mode: agent
description: 'Phase 08 · Industrial Communication — generate the complete learning module (UART/SPI/I2C, CAN, RS485, Modbus, EtherCAT, DDS, MQTT, OPC UA) with runnable Python + Docker labs.'
---

# Phase 08 · Industrial Communication

Run Phase 08 of the **Robotics Platform Engineer Learning** curriculum.

Read the full phase prompt and treat its fenced instruction block (ROLE … DELIVERABLE FORMAT) as your task: [Phase 08 prompt](../../prompts/Phase08/Prompt.md)

Instructions:
- Open and read `prompts/Phase08/Prompt.md`, then execute the instruction block inside it fully. You ARE the assistant it addresses — ignore any meta-text telling a human to "copy the block into Copilot Chat".
- Produce ALL 15 required sections in order: Overview, Theory, Practical, Architecture (Mermaid), Real World, Code, Labs, Exercises (Easy/Medium/Hard), Assignments, Mini Project, Assessment, References, Best Practices, Common Mistakes, Completion Checklist.
- For EACH protocol use the template (architecture, frame/packet, speed, latency, reliability, topology, examples, tradeoffs, when to choose). Provide simulation/loopback options (Linux vcan, local Mosquitto) so no special hardware is needed; run in Docker. Include a full protocol comparison matrix. Explain WHY not only HOW.
- Keep strictly to Phase 08 scope. End with 3 reflection questions.
- **Document for future reference:** after generating, persist everything into the repo — save the full module to `docs/notes/Phase08-Industrial-Communication.md`, the **Theory** section to `docs/notes/phase08-theory.md`, and the **Practical** work (commands, configs, results, screenshots) to `docs/notes/phase08-practical.md`. Put runnable code under `scripts/`, diagrams/exports under `assets/`, and fill in `docs/notes/phase08-phase-notes.md` from `templates/phase-notes-template.md`.

Learner profile (self-contained): 8+ years Data Engineer (Azure, Databricks, SQL Server, ADF), Python beginner→intermediate, basic Docker/Linux, ZERO robotics/electronics/embedded/hardware. Goal: Robotics Platform / AI Platform / Robotics Data / Cloud Robotics / Autonomous Systems Engineer.
