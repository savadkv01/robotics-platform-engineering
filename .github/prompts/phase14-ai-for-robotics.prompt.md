---
mode: agent
description: 'Phase 14 · AI for Robotics — generate the complete learning module (ML, DL, RL, behavior trees, LLM planning, voice AI, embodied AI) with runnable code and safety guardrails.'
---

# Phase 14 · AI for Robotics

Run Phase 14 of the **Robotics Platform Engineer Learning** curriculum.

Read the full phase prompt and treat its fenced instruction block (ROLE … DELIVERABLE FORMAT) as your task: [Phase 14 prompt](../../prompts/Phase14/Prompt.md)

Instructions:
- Open and read `prompts/Phase14/Prompt.md`, then execute the instruction block inside it fully. You ARE the assistant it addresses — ignore any meta-text telling a human to "copy the block into Copilot Chat".
- Produce ALL 15 required sections in order: Overview, Theory, Practical, Architecture (Mermaid), Real World, Code, Labs, Exercises (Easy/Medium/Hard), Assignments, Mini Project, Assessment, References, Best Practices, Common Mistakes, Completion Checklist.
- Honor the global constraints: latest 2026 (PyTorch, Gymnasium, Stable-Baselines3, py_trees, open-source LLMs/VLMs, ROS2 Jazzy), CPU-friendly with GPU optional, run in Docker. Deliver an RL training script, a behavior tree, an LLM planner with SAFETY guardrails, and a voice command node. Emphasize safety/guardrails for physical actions. Explain WHY not only HOW.
- Keep strictly to Phase 14 scope. End with 3 reflection questions.
- **Document for future reference:** after generating, persist everything into the repo — save the full module to `docs/notes/Phase14-AI-for-Robotics.md`, the **Theory** section to `docs/notes/phase14-theory.md`, and the **Practical** work (commands, configs, results, screenshots) to `docs/notes/phase14-practical.md`. Put runnable code under `scripts/`, diagrams/exports under `assets/`, and fill in `docs/notes/phase14-phase-notes.md` from `templates/phase-notes-template.md`.

Learner profile (self-contained): 8+ years Data Engineer (Azure, Databricks, SQL Server, ADF), strong data skills, Python beginner→intermediate, basic Docker/Linux, comfortable with ROS2/simulation/navigation, ZERO ML theory depth. Goal: Robotics Platform / AI Platform / Robotics Data / Cloud Robotics / Autonomous Systems Engineer.
