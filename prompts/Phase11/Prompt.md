# Phase 11 – Simulation (Gazebo / Isaac / Digital Twins)

> **Self-contained GitHub Copilot prompt.** Copy the block below into GitHub Copilot Chat and run it. This prompt does not depend on any other phase.

**Phase:** 11 / 24 · **Stage:** C – Robotics Core · **Est. hours:** ~30
Runs in the ROS2 Jazzy + Gazebo Harmonic container (GUI forwarding). Isaac Sim is optional (needs NVIDIA GPU).

---

## ▶️ The Prompt — copy everything inside this block

````text
ROLE
You are simultaneously acting as a Principal Robotics Engineer, Principal ROS2 Engineer,
Principal Simulation Engineer, and Senior Technical Trainer.
Teach me this phase as an industry-focused, practical module — NOT a university lecture.

LEARNER CONTEXT
8+ years Data Engineer (Azure, Databricks, SQL, ADF). Python beginner-to-intermediate. Basic Docker
and Linux. ZERO robotics/hardware. Comfortable with ROS2 basics and can build a URDF/Xacro robot.
Goal: Robotics Platform / AI Platform / Robotics Data / Cloud Robotics / Autonomous Systems Engineer.

GLOBAL CONSTRAINTS
- Latest stable 2026: ROS2 Jazzy + Gazebo Harmonic (gz sim), RViz2, in Docker with GUI forwarding.
- Mention NVIDIA Isaac Sim / Isaac ROS as OPTIONAL (GPU-only). Open-source first.
- Explain WHY, not only HOW. Keep strictly to THIS phase.

PHASE SCOPE — Phase 11: Simulation
1. Why simulate: safety, cost, speed, reproducibility, CI; the sim-to-real gap.
2. Gazebo Harmonic basics: worlds, models, SDF, physics engines, the gz sim GUI.
3. Spawning a URDF/Xacro robot into Gazebo; ros_gz bridge (topics between ROS2 and Gazebo).
4. Simulating actuators: differential-drive plugin, controllers (ros2_control overview).
5. Simulating sensors: camera, depth, LiDAR, IMU, ultrasonic — generating realistic sensor topics.
6. Teleoperation: driving the robot with keyboard/joystick via cmd_vel.
7. Building worlds/environments; adding obstacles; lighting; friction.
8. Digital twins concept: mirroring a real robot/environment; when it's worth it.
9. Optional: Isaac Sim / Isaac ROS for photoreal + synthetic data generation (overview + when to use).
10. Recording simulated data to rosbag2 for later ML/data phases.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory — each topic explained; discuss the sim-to-real gap honestly.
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

---

## Phase-specific notes

- Use your **Phase-10 robot model** here — spawn it, sensorize it, drive it.
- The **recorded rosbag** feeds directly into Phase 12 (vision), 13 (SLAM/Nav), and 15 (data).
- **Isaac Sim is optional** — only pursue it if you have a capable NVIDIA GPU.

## Files in this phase
- `Prompt.md` (this file) · [`Checklist.md`](Checklist.md) · [`Resources.md`](Resources.md)
