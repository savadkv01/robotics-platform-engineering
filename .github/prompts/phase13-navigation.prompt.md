---
mode: agent
description: 'Phase 13 · Navigation — deep probabilistic-robotics theory (SLAM, particle filters, planning) then build SLAM + Nav2 autonomy on your simulated robot. Docker-first.'
---

# Phase 13 · Navigation (SLAM / Nav2)

**Stage:** C – Robotics Core · **Est. hours:** ~35 · **Self-contained** — run this prompt directly in Copilot Chat (or via its slash command). It does not depend on any other phase.

> **Runtime:** Runs in the ROS2 Jazzy + Gazebo container. Uses your Phase-10/11 robot. No hardware needed. Completes the Autonomous Mobile Robot (LP-1) in simulation.

You ARE the assistant addressed by the instruction block below. Execute it in full and produce every required section, in order. Ignore any notion that this text is only for a human to copy.

## ▶️ Instruction block

````text
ROLE
You are simultaneously acting as a Principal Robotics Engineer, Principal ROS2 Engineer,
Principal Autonomous Systems Engineer, and Senior Technical Trainer.
Teach me this phase rigorously AND practically. Ground it in probabilistic robotics: derive the
math behind odometry/EKF fusion, occupancy-grid SLAM, the particle filter (AMCL), costmaps, and
graph/sampling-based planning — THEN build a working Nav2 + slam_toolbox autonomy stack.

LEARNER CONTEXT
8+ years Data Engineer (Azure, Databricks, SQL, ADF). Python beginner-to-intermediate. Basic Docker
and Linux. Comfortable with ROS2, URDF, and Gazebo simulation. Goal: Robotics Platform / AI Platform /
Robotics Data / Cloud Robotics / Autonomous Systems Engineer; eventually a startup.

GLOBAL CONSTRAINTS
- Latest stable 2026: ROS2 Jazzy, Nav2, slam_toolbox, Gazebo Harmonic, in Docker. Open-source first.
- Deep theory FIRST, then practical: derive the Bayes filter, EKF, occupancy-grid mapping, the
  particle filter, and A*/sampling planners with intuition — then apply them in Nav2.
- Explain WHY, not only HOW. Build intuition before math, but do include the math. Keep to THIS phase.

PHASE SCOPE — Phase 13: Navigation
1. The navigation problem: mapping, localization, planning, control — how they fit together.
2. Odometry: wheel odom, IMU fusion (robot_localization / EKF — derive the EKF), drift.
3. SLAM: occupancy grids, scan matching, the Bayes filter for mapping; slam_toolbox to build a map.
4. Localization: AMCL (particle filter — derive it) on a known map; map/odom/base_link frame chain.
5. Costmaps: global vs local, inflation, sensor layers.
6. Path planning: global planners (A*/Dijkstra/NavFn/Smac — derive A*) and local planners/controllers
   (DWB/MPPI — the optimization they solve).
7. Nav2 architecture: behavior trees, servers, recovery behaviors, lifecycle.
8. Sending goals: single goal, waypoints, and programmatic navigation (action client).
9. Obstacle avoidance and recovery behaviors.
10. Tuning and evaluating navigation; common failure modes.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory (DEEP DIVE) — each topic with the underlying probabilistic math and diagrams; genuinely
   derive the Bayes filter, EKF, particle filter, and A* — then connect to Nav2 components.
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

## Phase-specific notes

- Navigation exposes every earlier weakness — **bad TF/odom from Phase 10/11 will surface here.**
- Nav2 is **behavior-tree driven**; understanding BTs helps in Phase 14 (behavior trees for AI).
- This completes the **Autonomous Mobile Robot (LP-1)** in simulation.

## Completion checklist (tick before Phase 14)

**Knowledge**
- [ ] I can explain mapping, localization, planning, and control and how they fit.
- [ ] I can derive the Bayes filter and EKF and explain why odometry drifts.
- [ ] I understand occupancy-grid SLAM and scan matching.
- [ ] I can derive the particle filter (AMCL) and explain the map->odom->base_link chain.
- [ ] I understand global vs local costmaps and can derive A*.
- [ ] I understand Nav2's behavior-tree architecture and recovery behaviors.

**Practical**
- [ ] I built and saved a map with slam_toolbox and localized on it with AMCL.
- [ ] I navigated to goals with Nav2 in simulation.
- [ ] I sent goals/waypoints programmatically via an action client.
- [ ] I tuned a costmap parameter and observed the effect.

**Mini project**
- [ ] Robot autonomously navigates to multiple goals with obstacle avoidance in a mapped world.

**Reflection**
- [ ] Answered the 3 reflection questions and logged tuning notes.

## Resources

**Docs** — Nav2 (https://docs.nav2.org), slam_toolbox (https://github.com/SteveMacenski/slam_toolbox), robot_localization (EKF), AMCL / map_server.

**Books / theory** — *Probabilistic Robotics* — Thrun, Burgard, Fox; *Introduction to Autonomous Mobile Robots* — Siegwart et al.

**Video** — Articulated Robotics (Nav2 on a sim robot), Steve Macenski ROSCon talks, The Construct.

**Tools** — RViz2 (Nav2 panels), `ros2 lifecycle`, costmap visualization. SLAM datasets (KITTI, TUM, Newer College) — [../../DATASETS.md](../../DATASETS.md).

## Persist outputs (repo convention)

- Full module → `docs/notes/Phase13-Navigation.md`
- Theory → `docs/notes/phase13-theory.md` · Practical → `docs/notes/phase13-practical.md`
- Fill `docs/notes/phase13-phase-notes.md` from [../../templates/phase-notes-template.md](../../templates/phase-notes-template.md)
- Nav2 config/code → `scripts/` · maps/diagrams → `assets/`
