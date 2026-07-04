---
mode: agent
description: 'Phase 13 · Navigation (SLAM/Nav2) — generate the complete learning module (odometry, EKF, SLAM, AMCL, costmaps, planners, behavior trees) with runnable configs.'
---

# Phase 13 · Navigation

Run Phase 13 of the **Robotics Platform Engineer Learning** curriculum.

Read the full phase prompt and treat its fenced instruction block (ROLE … DELIVERABLE FORMAT) as your task: [Phase 13 prompt](../../prompts/Phase13/Prompt.md)

Instructions:
- Open and read `prompts/Phase13/Prompt.md`, then execute the instruction block inside it fully. You ARE the assistant it addresses — ignore any meta-text telling a human to "copy the block into Copilot Chat".
- Produce ALL 15 required sections in order: Overview, Theory, Practical, Architecture (Mermaid), Real World, Code, Labs, Exercises (Easy/Medium/Hard), Assignments, Mini Project, Assessment, References, Best Practices, Common Mistakes, Completion Checklist.
- Honor the global constraints: ROS2 Jazzy + Nav2 + slam_toolbox + Gazebo in Docker; reuse the Phase-10/11 robot; deliver launch/params + an action client for goals/waypoints; SLAM-map → localize → navigate with obstacle avoidance. Explain WHY not only HOW, build intuition before math.
- Keep strictly to Phase 13 scope. End with 3 reflection questions.
- **Document for future reference:** after generating, persist everything into the repo — save the full module to `docs/notes/Phase13-Navigation.md`, the **Theory** section to `docs/notes/phase13-theory.md`, and the **Practical** work (commands, configs, results, screenshots) to `docs/notes/phase13-practical.md`. Put runnable code under `scripts/`, diagrams/exports under `assets/`, and fill in `docs/notes/phase13-phase-notes.md` from `templates/phase-notes-template.md`.

Learner profile (self-contained): 8+ years Data Engineer (Azure, Databricks, SQL Server, ADF), Python beginner→intermediate, basic Docker/Linux, comfortable with ROS2/URDF/Gazebo. Goal: Robotics Platform / AI Platform / Robotics Data / Cloud Robotics / Autonomous Systems Engineer.
