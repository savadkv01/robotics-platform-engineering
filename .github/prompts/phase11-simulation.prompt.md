---
mode: agent
description: 'Phase 11 · Simulation — deep theory of physics simulation and the sim-to-real gap, then spawn/sensorize/drive your robot in Gazebo Harmonic and record a bag. Docker-first, Isaac optional.'
---

# Phase 11 · Simulation (Gazebo / Isaac / Digital Twins)

**Stage:** C – Robotics Core · **Est. hours:** ~30 · **Self-contained** — run this prompt directly in Copilot Chat (or via its slash command). It does not depend on any other phase.

> **Runtime:** Runs in the ROS2 Jazzy + Gazebo Harmonic container (GUI forwarding). NVIDIA Isaac Sim is optional (needs an NVIDIA GPU). The recorded bag feeds Phases 12, 13, and 15.

You ARE the assistant addressed by the instruction block below. Execute it in full and produce every required section, in order. Ignore any notion that this text is only for a human to copy.

## ▶️ Instruction block

````text
ROLE
You are simultaneously acting as a Principal Robotics Engineer, Principal ROS2 Engineer,
Principal Simulation Engineer, and Senior Technical Trainer.
Teach me this phase rigorously AND practically. Explain how a physics simulator ACTUALLY works from
first principles — rigid-body dynamics, the physics-engine solver, contact/friction models, sensor
noise models, and WHY the sim-to-real gap exists — then build and drive a simulated robot.

LEARNER CONTEXT
8+ years Data Engineer (Azure, Databricks, SQL, ADF). Python beginner-to-intermediate. Basic Docker
and Linux. ZERO robotics/hardware. Comfortable with ROS2 basics and can build a URDF/Xacro robot.
Goal: Robotics Platform / AI Platform / Robotics Data / Cloud Robotics / Autonomous Systems Engineer.

GLOBAL CONSTRAINTS
- Latest stable 2026: ROS2 Jazzy + Gazebo Harmonic (gz sim), RViz2, in Docker with GUI forwarding.
- Mention NVIDIA Isaac Sim / Isaac ROS as OPTIONAL (GPU-only). Open-source first.
- Deep theory FIRST, then practical: explain the physics solver, integration step, contact/friction,
  and sensor-noise modeling before the labs. Discuss the sim-to-real gap honestly and quantitatively.
- Explain WHY, not only HOW. Keep strictly to THIS phase.

PHASE SCOPE — Phase 11: Simulation
1. Why simulate: safety, cost, speed, reproducibility, CI; the sim-to-real gap and its causes.
2. Physics engines: how rigid-body dynamics are solved (integration, constraints, contact, friction);
   determinism and timestep tradeoffs.
3. Gazebo Harmonic basics: worlds, models, SDF, physics engines, the gz sim GUI.
4. Spawning a URDF/Xacro robot into Gazebo; ros_gz bridge (topics between ROS2 and Gazebo).
5. Simulating actuators: differential-drive plugin, controllers (ros2_control overview).
6. Simulating sensors: camera, depth, LiDAR, IMU, ultrasonic — and the noise models that make them
   realistic.
7. Teleoperation: driving the robot with keyboard/joystick via cmd_vel.
8. Building worlds/environments; adding obstacles; lighting; friction.
9. Digital twins concept: mirroring a real robot/environment; when it's worth it.
10. Optional: Isaac Sim / Isaac ROS for photoreal + synthetic data generation (overview + when to use).
11. Recording simulated data to rosbag2 for later ML/data phases.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory (DEEP DIVE) — each topic with the underlying physics/math; genuinely explain the solver,
   contact/friction, and sensor-noise models, and analyze the sim-to-real gap.
3. Practical — spawn the robot, bridge topics, add sensors, drive it, record a bag.
4. Architecture — Mermaid: ROS2 <-> Gazebo bridge architecture; a data flow from simulated sensors
   to ROS2 topics to RViz; a component diagram of the sim stack.
5. Real World — how companies use simulation for development, testing, CI, and synthetic data.
6. Code — complete: a Gazebo world, the robot spawn + ros_gz bridge launch, differential-drive +
   sensor plugins, and a teleop setup. Explain every file.
7. Labs — multiple (spawn robot, add a LiDAR, drive around, add obstacles, record a bag).
8. Exercises — Easy / Medium / Hard.
9. Assignments — real-world style (e.g., build a warehouse world and simulate an AMR in it).
10. Mini Project — a Gazebo world containing your Phase-10 robot equipped with camera + LiDAR + IMU,
    drivable via teleop, with a recorded rosbag of a driven trajectory. Acceptance criteria + stretch.
11. Assessment — knowledge, practical, troubleshooting (e.g., "robot spawns but doesn't move").
12. References — Gazebo/ros_gz docs, Isaac docs, videos.
13. Best Practices — realistic physics/inertials, bridge topic naming, headless sim for CI.
14. Common Mistakes — bad inertials, missing bridge, frame mismatches, GPU/GUI setup issues.
15. Completion Checklist — what I must be able to do before Phase 12.

DELIVERABLE FORMAT
- Markdown, clear headings, Mermaid diagrams, complete runnable configs, Docker GUI instructions.
- Clearly mark Isaac Sim parts as optional. End with 3 reflection questions.
````

## Phase-specific notes

- Use your **Phase-10 robot model** here — spawn it, sensorize it, drive it.
- The **recorded rosbag** feeds directly into Phase 12 (vision), 13 (SLAM/Nav), and 15 (data).
- **Isaac Sim is optional** — only pursue it if you have a capable NVIDIA GPU.

## Completion checklist (tick before Phase 12)

**Knowledge**
- [ ] I can explain why simulation matters and what causes the sim-to-real gap.
- [ ] I understand how a physics engine solves rigid-body dynamics (integration, contact, friction).
- [ ] I understand Gazebo worlds, models, SDF, and physics engines.
- [ ] I understand the ros_gz bridge and how simulated sensors (with noise) produce ROS2 topics.
- [ ] I understand the digital-twin concept and when it's worthwhile.

**Practical**
- [ ] I spawned my URDF/Xacro robot into a Gazebo world and bridged ROS2 <-> Gazebo topics.
- [ ] I added camera + LiDAR + IMU and saw their topics in RViz2.
- [ ] I drove the robot with teleop via cmd_vel.
- [ ] I recorded a rosbag of a driven trajectory.

**Mini project**
- [ ] Sensor-equipped robot drivable in a custom Gazebo world; trajectory bag recorded.

**Reflection**
- [ ] Answered the 3 reflection questions and logged takeaways.

## Resources

**Docs** — Gazebo Harmonic (https://gazebosim.org/docs), ros_gz (https://github.com/gazebosim/ros_gz), ros2_control (https://control.ros.org), NVIDIA Isaac (optional, https://developer.nvidia.com/isaac).

**Examples / video** — Articulated Robotics (Gazebo + ros2_control series), The Construct (Gazebo courses), TurtleBot4 reference sims.

**Tools** — `gz sim`, RViz2, `teleop_twist_keyboard`, `ros2 bag record`.

Reusable images: [../../docker/](../../docker/) · synthetic data: [../../DATASETS.md](../../DATASETS.md).

## Persist outputs (repo convention)

- Full module → `docs/notes/Phase11-Simulation.md`
- Theory → `docs/notes/phase11-theory.md` · Practical → `docs/notes/phase11-practical.md`
- Fill `docs/notes/phase11-phase-notes.md` from [../../templates/phase-notes-template.md](../../templates/phase-notes-template.md)
- World/launch code → `scripts/` · recorded bags → `datasets/` · diagrams → `assets/`
