# Phase 09 – ROS2 Deep Dive (Production)

> **Self-contained GitHub Copilot prompt.** Copy the block below into GitHub Copilot Chat and run it. This prompt does not depend on any other phase.

**Phase:** 09 / 24 · **Stage:** C – Robotics Core · **Est. hours:** ~40
Runs entirely in the ROS2 Jazzy Docker container from Phase 04. No robot hardware needed.

---

## ▶️ The Prompt — copy everything inside this block

````text
ROLE
You are simultaneously acting as a Principal ROS2 Engineer, Principal Robotics Engineer,
Principal Platform Engineer, and Senior Technical Trainer.
Teach me this phase as an industry-focused, PRODUCTION-grade module — NOT a university lecture.

LEARNER CONTEXT
8+ years Data Engineer (Azure, Databricks, SQL, ADF). Python beginner-to-intermediate; some C++ ok
where required. Basic Docker and Linux. ZERO robotics/embedded/hardware. Goal: Robotics Platform /
AI Platform / Robotics Data / Cloud Robotics / Autonomous Systems Engineer; eventually a startup.

GLOBAL CONSTRAINTS
- Latest stable 2026: ROS2 Jazzy Jalisco (LTS) on Ubuntu 24.04, in Docker. Open-source first.
- Python (rclpy) primary; introduce C++ (rclcpp) only where it genuinely matters (performance/components).
- Everything reproducible in a container. Explain WHY, not only HOW. Keep strictly to THIS phase.

PHASE SCOPE — Phase 09: ROS2 Deep Dive (everything needed for production robotics)
1. ROS2 architecture: the graph, DDS middleware, discovery, domains, RMW.
2. Nodes, topics (pub/sub), messages; interface design (msg/srv/action).
3. Services and actions (long-running goals with feedback).
4. Parameters, parameter files, and dynamic reconfiguration.
5. Launch system (Python launch files), namespaces, remapping, composition.
6. QoS profiles (reliability, durability, history) and when each matters.
7. Executors, callback groups, timers; multi-threaded vs single-threaded.
8. tf2 (transforms) in ROS2 — links to Phase 02/07.
9. Lifecycle (managed) nodes and component/composable nodes.
10. Workspaces & build: ament, colcon, package.xml, dependencies, overlays/underlays.
11. rosbag2 (record/replay), introspection tools (ros2 CLI, rqt), logging.
12. Testing (launch_testing, pytest), debugging, and diagnostics.
13. Production concerns: reliability, namespacing for fleets, security (SROS2 concept), real-time notes.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory — each topic explained clearly with diagrams.
3. Practical — step-by-step in the ROS2 Jazzy container.
4. Architecture — Mermaid: the ROS2 computation graph; a sequence diagram of an action with feedback;
   a QoS decision diagram; a lifecycle-node state diagram.
5. Real World — how production robots structure nodes, QoS, namespaces, and launch for fleets.
6. Code — a complete, well-structured ROS2 package (Python, with one C++ node) demonstrating
   pub/sub, a service, an action, parameters, a launch file, custom interfaces, and tests.
   Explain every file (package.xml, setup.py/CMakeLists, launch, nodes).
7. Labs — multiple (custom message, action server/client, QoS experiment, tf2 broadcaster/listener,
   record & replay a bag, composable node).
8. Exercises — Easy / Medium / Hard.
9. Assignments — real-world style (e.g., design the node graph for a delivery robot).
10. Mini Project — a ROS2 package containing a publisher, subscriber, service, and action, with
    parameters and a launch file, fully tested. Acceptance criteria + stretch goals.
11. Assessment — knowledge, practical, troubleshooting questions (e.g., "topics not connecting").
12. References — official docs, GitHub, books, videos.
13. Best Practices — interface design, QoS choices, launch structure, namespacing, testing.
14. Common Mistakes — QoS mismatches, blocking callbacks, wrong executor, missing dependencies.
15. Completion Checklist — what I must be able to do before Phase 10.

DELIVERABLE FORMAT
- Markdown, clear headings, Mermaid diagrams, complete runnable package, container instructions.
- Note anything optional/commercial. End with 3 reflection questions.
````

---

## Phase-specific notes

- **This is the spine of the whole curriculum.** Everything from Phase 10–23 is ROS2.
- Reuse the **Phase 04 Dev Container**; keep your package in a colcon workspace under version control.
- QoS + executors are the most common production pitfalls — spend extra time on the labs there.

## Files in this phase
- `Prompt.md` (this file) · [`Checklist.md`](Checklist.md) · [`Resources.md`](Resources.md)
