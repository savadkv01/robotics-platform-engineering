# Phase 10 – Robot Modeling (URDF / Xacro / TF / Kinematics)

> **Self-contained GitHub Copilot prompt.** Copy the block below into GitHub Copilot Chat and run it. This prompt does not depend on any other phase.

**Phase:** 10 / 24 · **Stage:** C – Robotics Core · **Est. hours:** ~25
Runs in the ROS2 Jazzy + RViz2 container. No hardware needed.

---

## ▶️ The Prompt — copy everything inside this block

````text
ROLE
You are simultaneously acting as a Principal Robotics Engineer, Principal ROS2 Engineer,
and Senior Technical Trainer.
Teach me this phase as an industry-focused, practical module — NOT a university lecture.

LEARNER CONTEXT
8+ years Data Engineer (Azure, Databricks, SQL, ADF). Python beginner-to-intermediate. Basic Docker
and Linux. ZERO robotics/hardware. Comfortable with ROS2 basics (nodes, topics, tf2) from prior study.
Goal: Robotics Platform / AI Platform / Robotics Data / Cloud Robotics / Autonomous Systems Engineer.

GLOBAL CONSTRAINTS
- Latest stable 2026: ROS2 Jazzy, RViz2, URDF/Xacro, in Docker. Open-source first.
- Explain WHY, not only HOW. Simple first, then depth. Keep strictly to THIS phase.

PHASE SCOPE — Phase 10: Robot Modeling
1. What a robot description is and why (URDF as the single source of truth for structure).
2. URDF fundamentals: links, joints (fixed/revolute/continuous/prismatic), visual/collision/inertial.
3. Xacro: macros, properties, includes — DRY robot descriptions.
4. TF/TF2 tree from the model: robot_state_publisher, joint_state_publisher, tf frames.
5. Coordinate frames & conventions (REP-103/REP-105): base_link, odom, map, sensor frames.
6. Visualizing in RViz2: displays, fixed frame, debugging a broken TF tree.
7. Kinematics essentials for modeling: forward kinematics intuition, joint limits, DH vs URDF.
8. Adding sensors/wheels/arm links to a description; preparing a model for simulation (Gazebo SDF link).
9. Inertial properties and why they matter for later simulation.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory — each topic explained with visuals.
3. Practical — build a URDF step by step, then refactor to Xacro; visualize each step in RViz2.
4. Architecture — Mermaid: the link/joint tree of a differential-drive robot; the resulting TF tree;
   a data flow from joint_states -> robot_state_publisher -> TF -> RViz.
5. Real World — how teams manage robot descriptions, versioning, and reuse across a product line.
6. Code — a complete Xacro model of a 2-wheel differential-drive robot with a caster, a camera link,
   and an IMU link; launch files to view it in RViz2 with joint_state_publisher_gui. Explain every file.
7. Labs — multiple (build a URDF arm, convert to Xacro, fix a broken TF tree, add a sensor frame).
8. Exercises — Easy / Medium / Hard.
9. Assignments — real-world style (e.g., model a specific robot from its dimensions).
10. Mini Project — a clean Xacro model of a mobile robot (with wheels, caster, camera, IMU) that
    visualizes correctly in RViz2 with a valid TF tree. Acceptance criteria + stretch goals.
11. Assessment — knowledge, practical, troubleshooting questions (e.g., "link not showing / TF error").
12. References — docs, GitHub examples, videos.
13. Best Practices — frame naming (REP-103), Xacro structure, realistic inertials, meshes vs primitives.
14. Common Mistakes — wrong joint axes, missing inertials, broken TF tree, bad frame conventions.
15. Completion Checklist — what I must be able to do before Phase 11.

DELIVERABLE FORMAT
- Markdown, clear headings, Mermaid diagrams, complete Xacro/launch code, RViz2 instructions.
- Note optional/commercial tools. End with 3 reflection questions.
````

---

## Phase-specific notes

- The **robot model you build here** is reused in Phase 11 (simulation) and Phase 13 (navigation).
- Get the **TF tree** right — most simulation/navigation bugs trace back to bad frames.
- Follow **REP-103/REP-105** frame conventions from the start.

## Files in this phase
- `Prompt.md` (this file) · [`Checklist.md`](Checklist.md) · [`Resources.md`](Resources.md)
