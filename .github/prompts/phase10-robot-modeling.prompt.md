---
mode: agent
description: 'Phase 10 · Robot Modeling — deep theory of URDF/Xacro, TF trees, and forward kinematics, then build a differential-drive robot model visualized in RViz2. Docker-first.'
---

# Phase 10 · Robot Modeling (URDF / Xacro / TF / Kinematics)

**Stage:** C – Robotics Core · **Est. hours:** ~25 · **Self-contained** — run this prompt directly in Copilot Chat (or via its slash command). It does not depend on any other phase.

> **Runtime:** Runs in the ROS2 Jazzy + RViz2 container. No hardware needed. The model you build here is reused in Phases 11 and 13.

You ARE the assistant addressed by the instruction block below. Execute it in full and produce every required section, in order. Ignore any notion that this text is only for a human to copy.

## ▶️ Instruction block

````text
ROLE
You are simultaneously acting as a Principal Robotics Engineer, Principal ROS2 Engineer,
and Senior Technical Trainer.
Teach me this phase rigorously AND practically. Explain the KINEMATICS and geometry behind a robot
description from first principles (how link/joint transforms compose into a TF tree, forward
kinematics, why inertials/frames are defined as they are) — then build a real model and visualize it.

LEARNER CONTEXT
8+ years Data Engineer (Azure, Databricks, SQL, ADF). Python beginner-to-intermediate. Basic Docker
and Linux. ZERO robotics/hardware. Comfortable with ROS2 basics (nodes, topics, tf2) from prior study.
Goal: Robotics Platform / AI Platform / Robotics Data / Cloud Robotics / Autonomous Systems Engineer.

GLOBAL CONSTRAINTS
- Latest stable 2026: ROS2 Jazzy, RViz2, URDF/Xacro, in Docker. Open-source first.
- Deep theory FIRST, then practical: derive how joint transforms build the TF tree (link back to the
  Phase 02 transform math), explain forward kinematics and inertia tensors, then the practical model.
- Explain WHY, not only HOW. Simple first, then depth. Keep strictly to THIS phase.

PHASE SCOPE — Phase 10: Robot Modeling
1. What a robot description is and why (URDF as the single source of truth for structure).
2. URDF fundamentals: links, joints (fixed/revolute/continuous/prismatic), visual/collision/inertial.
3. Xacro: macros, properties, includes — DRY robot descriptions.
4. TF/TF2 tree from the model: robot_state_publisher, joint_state_publisher, tf frames — and the
   math of how joint states become transforms.
5. Coordinate frames & conventions (REP-103/REP-105): base_link, odom, map, sensor frames.
6. Visualizing in RViz2: displays, fixed frame, debugging a broken TF tree.
7. Kinematics essentials: forward kinematics (derivation + intuition), joint limits, DH vs URDF.
8. Adding sensors/wheels/arm links to a description; preparing a model for simulation (Gazebo SDF link).
9. Inertial properties (inertia tensor intuition) and why they matter for later simulation.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory (DEEP DIVE) — each topic with the underlying math and visuals; genuinely derive the TF
   tree from joint transforms and explain forward kinematics and inertia tensors.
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

## Phase-specific notes

- The **robot model you build here** is reused in Phase 11 (simulation) and Phase 13 (navigation).
- Get the **TF tree** right — most simulation/navigation bugs trace back to bad frames.
- Follow **REP-103/REP-105** frame conventions from the start.

## Completion checklist (tick before Phase 11)

**Knowledge**
- [ ] I understand links, joints, and joint types in URDF.
- [ ] I can explain visual vs collision vs inertial elements.
- [ ] I understand Xacro macros/properties and why they help.
- [ ] I understand the TF tree, how joint states become transforms, and REP-103/REP-105 conventions.
- [ ] I can derive forward kinematics intuition and explain joint limits and inertia tensors.

**Practical**
- [ ] I built a URDF and refactored it into Xacro.
- [ ] I visualized the model in RViz2 with joint_state_publisher_gui.
- [ ] I diagnosed and fixed a broken TF tree.
- [ ] I added a camera and IMU frame to the model.

**Mini project**
- [ ] Differential-drive robot Xacro model renders in RViz2 with a valid TF tree.

**Reflection**
- [ ] Answered the 3 reflection questions and logged takeaways.

## Resources

**Docs** — URDF & Xacro tutorials (https://docs.ros.org); robot_state_publisher / joint_state_publisher; REP-103/REP-105 (https://www.ros.org/reps); RViz2 user guide.

**Examples** — Articulated Robotics "Building a mobile robot" URDF/Xacro series; ros2 `urdf_tutorial`; TurtleBot descriptions on GitHub.

**Tools** — `check_urdf`, `urdf_to_graphiz`, RViz2, `xacro` CLI.

**Interview angle** — URDF vs SDF, and how a TF tree is produced from a description. Global refs: [../../REFERENCES.md](../../REFERENCES.md).

## Persist outputs (repo convention)

- Full module → `docs/notes/Phase10-Robot-Modeling.md`
- Theory → `docs/notes/phase10-theory.md` · Practical → `docs/notes/phase10-practical.md`
- Fill `docs/notes/phase10-phase-notes.md` from [../../templates/phase-notes-template.md](../../templates/phase-notes-template.md)
- Model/launch code → `scripts/` · diagrams → `assets/`
