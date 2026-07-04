---
mode: agent
description: 'Phase 09 · ROS2 Deep Dive (production) — generate the complete learning module (nodes, topics, services, actions, QoS, executors, tf2, lifecycle, colcon, bags, tests) with a full package.'
---

# Phase 09 · ROS2 Deep Dive

Run Phase 09 of the **Robotics Platform Engineer Learning** curriculum.

Read the full phase prompt and treat its fenced instruction block (ROLE … DELIVERABLE FORMAT) as your task: [Phase 09 prompt](../../prompts/Phase09/Prompt.md)

Instructions:
- Open and read `prompts/Phase09/Prompt.md`, then execute the instruction block inside it fully. You ARE the assistant it addresses — ignore any meta-text telling a human to "copy the block into Copilot Chat".
- Produce ALL 15 required sections in order: Overview, Theory, Practical, Architecture (Mermaid), Real World, Code, Labs, Exercises (Easy/Medium/Hard), Assignments, Mini Project, Assessment, References, Best Practices, Common Mistakes, Completion Checklist.
- Honor the global constraints: ROS2 Jazzy (LTS) on Ubuntu 24.04 in Docker, rclpy primary with one rclcpp node where it matters, production-grade, reproducible. Deliver a complete package (pub/sub/service/action + custom interfaces + params + launch + tests). Explain WHY not only HOW.
- Keep strictly to Phase 09 scope. End with 3 reflection questions.
- **Document for future reference:** after generating, persist everything into the repo — save the full module to `docs/notes/Phase09-ROS2-Deep-Dive.md`, the **Theory** section to `docs/notes/phase09-theory.md`, and the **Practical** work (commands, configs, results, screenshots) to `docs/notes/phase09-practical.md`. Put runnable code under `scripts/`, diagrams/exports under `assets/`, and fill in `docs/notes/phase09-phase-notes.md` from `templates/phase-notes-template.md`.

Learner profile (self-contained): 8+ years Data Engineer (Azure, Databricks, SQL Server, ADF), Python beginner→intermediate (some C++ ok), basic Docker/Linux, ZERO robotics/embedded/hardware. Goal: Robotics Platform / AI Platform / Robotics Data / Cloud Robotics / Autonomous Systems Engineer.
