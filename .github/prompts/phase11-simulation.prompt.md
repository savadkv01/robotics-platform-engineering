---
mode: agent
description: 'Phase 11 · Simulation — generate the complete learning module (Gazebo Harmonic, ros_gz bridge, simulated sensors, teleop, digital twins) with runnable worlds and launch files.'
---

# Phase 11 · Simulation

Run Phase 11 of the **Robotics Platform Engineer Learning** curriculum.

Read the full phase prompt and treat its fenced instruction block (ROLE … DELIVERABLE FORMAT) as your task: [Phase 11 prompt](../../prompts/Phase11/Prompt.md)

Instructions:
- Open and read `prompts/Phase11/Prompt.md`, then execute the instruction block inside it fully. You ARE the assistant it addresses — ignore any meta-text telling a human to "copy the block into Copilot Chat".
- Produce ALL 15 required sections in order: Overview, Theory, Practical, Architecture (Mermaid), Real World, Code, Labs, Exercises (Easy/Medium/Hard), Assignments, Mini Project, Assessment, References, Best Practices, Common Mistakes, Completion Checklist.
- Honor the global constraints: ROS2 Jazzy + Gazebo Harmonic in Docker with GUI forwarding; mark Isaac Sim/Isaac ROS as OPTIONAL (GPU-only); reuse the Phase-10 robot; deliver a world + spawn + ros_gz bridge + sensor/drive plugins + teleop + a recorded rosbag. Discuss the sim-to-real gap. Explain WHY not only HOW.
- Keep strictly to Phase 11 scope. End with 3 reflection questions.
- **Document for future reference:** after generating, persist everything into the repo — save the full module to `docs/notes/Phase11-Simulation.md`, the **Theory** section to `docs/notes/phase11-theory.md`, and the **Practical** work (commands, configs, results, screenshots) to `docs/notes/phase11-practical.md`. Put runnable code under `scripts/`, diagrams/exports under `assets/`, and fill in `docs/notes/phase11-phase-notes.md` from `templates/phase-notes-template.md`.

Learner profile (self-contained): 8+ years Data Engineer (Azure, Databricks, SQL Server, ADF), Python beginner→intermediate, basic Docker/Linux, comfortable with ROS2 and can build a URDF/Xacro robot. Goal: Robotics Platform / AI Platform / Robotics Data / Cloud Robotics / Autonomous Systems Engineer.
