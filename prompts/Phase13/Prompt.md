# Phase 13 – Navigation (SLAM / Nav2)

> **Self-contained GitHub Copilot prompt.** Copy the block below into GitHub Copilot Chat and run it. This prompt does not depend on any other phase.

**Phase:** 13 / 24 · **Stage:** C – Robotics Core · **Est. hours:** ~35
Runs in the ROS2 Jazzy + Gazebo container. Uses your Phase-10/11 robot. No hardware needed.

---

## ▶️ The Prompt — copy everything inside this block

````text
ROLE
You are simultaneously acting as a Principal Robotics Engineer, Principal ROS2 Engineer,
Principal Autonomous Systems Engineer, and Senior Technical Trainer.
Teach me this phase as an industry-focused, practical module — NOT a university lecture.

LEARNER CONTEXT
8+ years Data Engineer (Azure, Databricks, SQL, ADF). Python beginner-to-intermediate. Basic Docker
and Linux. Comfortable with ROS2, URDF, and Gazebo simulation. Goal: Robotics Platform / AI Platform /
Robotics Data / Cloud Robotics / Autonomous Systems Engineer; eventually a startup.

GLOBAL CONSTRAINTS
- Latest stable 2026: ROS2 Jazzy, Nav2, slam_toolbox, Gazebo Harmonic, in Docker. Open-source first.
- Explain WHY, not only HOW. Build intuition before math. Keep strictly to THIS phase.

PHASE SCOPE — Phase 13: Navigation
1. The navigation problem: mapping, localization, planning, control — how they fit together.
2. Odometry: wheel odom, IMU fusion (robot_localization / EKF), drift.
3. SLAM: occupancy grids, scan matching; using slam_toolbox to build a map from LiDAR.
4. Localization: AMCL (particle filter) on a known map; the map/odom/base_link frame chain.
5. Costmaps: global vs local, inflation, sensor layers.
6. Path planning: global planners (A*/Dijkstra/NavFn/Smac) and local planners/controllers (DWB/MPPI).
7. Nav2 architecture: behavior trees, servers, recovery behaviors, lifecycle.
8. Sending goals: single goal, waypoints, and programmatic navigation (action client).
9. Obstacle avoidance and recovery behaviors.
10. Tuning and evaluating navigation; common failure modes.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory — each topic with intuition and diagrams.
3. Practical — build a map with slam_toolbox, save it, localize with AMCL, navigate with Nav2.
4. Architecture — Mermaid: the Nav2 stack (BT + servers + costmaps); the TF frame chain
   (map->odom->base_link); a sequence diagram of a navigate-to-pose action.
5. Real World — how AMRs navigate warehouses/hospitals; safety, dynamic obstacles, multi-robot.
6. Code — complete: Nav2 + slam_toolbox launch/params for your simulated robot; a Python action
   client that sends navigation goals and waypoints. Explain every file and key parameter.
7. Labs — multiple (SLAM a Gazebo world, save map, localize, navigate to goals, tune a costmap).
8. Exercises — Easy / Medium / Hard.
9. Assignments — real-world style (e.g., waypoint patrol route in a warehouse world).
10. Mini Project — SLAM-map a simulated environment, then autonomously navigate to multiple goals
    with obstacle avoidance, using your Phase-10/11 robot. Acceptance criteria + stretch goals.
11. Assessment — knowledge, practical, troubleshooting (e.g., "robot won't localize / oscillates").
12. References — Nav2 docs, slam_toolbox, papers (probabilistic robotics), videos.
13. Best Practices — sensor/odom quality, frame correctness, costmap tuning, parameter management.
14. Common Mistakes — bad TF/odom, wrong frames, untuned costmaps/inflation, QoS on scan topics.
15. Completion Checklist — what I must be able to do before Phase 14.

DELIVERABLE FORMAT
- Markdown, clear headings, Mermaid diagrams, complete runnable configs, Docker instructions.
- Note optional/commercial tools. End with 3 reflection questions.
````

---

## Phase-specific notes

- Navigation exposes every earlier weakness — **bad TF/odom from Phase 10/11 will surface here.**
- Nav2 is **behavior-tree driven**; understanding BTs helps in Phase 14 (behavior trees for AI).
- This completes the **Autonomous Mobile Robot (LP-1)** in simulation.

## Files in this phase
- `Prompt.md` (this file) · [`Checklist.md`](Checklist.md) · [`Resources.md`](Resources.md)
