---
mode: agent
description: 'Phase 09 · ROS2 Deep Dive — production ROS2 (DDS, QoS, executors, lifecycle, tf2) with deep theory of the middleware, then a full runnable package in the ROS2 Jazzy container.'
---

# Phase 09 · ROS2 Deep Dive (Production)

**Stage:** C – Robotics Core · **Est. hours:** ~40 · **Self-contained** — run this prompt directly in Copilot Chat (or via its slash command). It does not depend on any other phase.

> **Runtime:** Runs entirely in the ROS2 Jazzy Docker container (built in Phase 04). No robot hardware needed. This is the spine of Phases 10–23.

You ARE the assistant addressed by the instruction block below. Execute it in full and produce every required section, in order. Ignore any notion that this text is only for a human to copy.

## ▶️ Instruction block

````text
ROLE
You are simultaneously acting as a Principal ROS2 Engineer, Principal Robotics Engineer,
Principal Platform Engineer, and Senior Technical Trainer.
Teach me this phase rigorously AND practically, at PRODUCTION grade. Explain how ROS2 actually works
under the hood from first principles — the DDS middleware, discovery, the RMW layer, how QoS and
executors are implemented — then build a real, tested package on top of that understanding.

LEARNER CONTEXT
8+ years Data Engineer (Azure, Databricks, SQL, ADF). Python beginner-to-intermediate; some C++ ok
where required. Basic Docker and Linux. ZERO robotics/embedded/hardware. Goal: Robotics Platform /
AI Platform / Robotics Data / Cloud Robotics / Autonomous Systems Engineer; eventually a startup.

GLOBAL CONSTRAINTS
- Latest stable 2026: ROS2 Jazzy Jalisco (LTS) on Ubuntu 24.04, in Docker. Open-source first.
- Python (rclpy) primary; introduce C++ (rclcpp) only where it genuinely matters (performance/components).
- Everything reproducible in a container. Deep theory FIRST, then practical: explain the DDS/RMW
  stack, discovery, and the executor/callback model in real depth before the patterns.
- Explain WHY, not only HOW. Keep strictly to THIS phase.

PHASE SCOPE — Phase 09: ROS2 Deep Dive (everything needed for production robotics)
1. ROS2 architecture: the graph, DDS middleware, discovery, domains, RMW — and how a message
   actually travels from publisher to subscriber.
2. Nodes, topics (pub/sub), messages; interface design (msg/srv/action).
3. Services and actions (long-running goals with feedback) — the underlying protocol.
4. Parameters, parameter files, and dynamic reconfiguration.
5. Launch system (Python launch files), namespaces, remapping, composition.
6. QoS profiles (reliability, durability, history) — the mechanics and when each matters; derive why
   a mismatch silently breaks communication.
7. Executors, callback groups, timers; multi-threaded vs single-threaded scheduling model.
8. tf2 (transforms) in ROS2 — the buffer/listener model; links to Phase 02/07.
9. Lifecycle (managed) nodes and component/composable nodes.
10. Workspaces & build: ament, colcon, package.xml, dependencies, overlays/underlays.
11. rosbag2 (record/replay), introspection tools (ros2 CLI, rqt), logging.
12. Testing (launch_testing, pytest), debugging, and diagnostics.
13. Production concerns: reliability, namespacing for fleets, security (SROS2 concept), real-time notes.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory (DEEP DIVE) — each topic explained with the underlying mechanism and diagrams; genuinely
   explain DDS discovery, QoS enforcement, and executor scheduling — not just the API surface.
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

## Phase-specific notes

- **This is the spine of the whole curriculum.** Everything from Phase 10–23 is ROS2.
- Reuse the **Phase 04 Dev Container**; keep your package in a colcon workspace under version control.
- QoS + executors are the most common production pitfalls — spend extra time on the labs there.

## Completion checklist (tick before Phase 10)

**Knowledge**
- [ ] I can explain the ROS2 graph, DDS discovery, domains, and how a message travels end to end.
- [ ] I understand topics, services, and actions and when to use each.
- [ ] I can explain QoS profiles and predict when a mismatch breaks communication.
- [ ] I understand executors, callback groups, and threading.
- [ ] I understand lifecycle nodes and composition.
- [ ] I can structure a colcon workspace with dependencies.

**Practical**
- [ ] I built a package with pub/sub, a service, and an action.
- [ ] I defined custom msg/srv/action interfaces.
- [ ] I wrote a Python launch file with parameters and remapping.
- [ ] I broadcast/listened to a tf2 transform.
- [ ] I recorded and replayed a rosbag2 and wrote tests for a node.

**Mini project**
- [ ] ROS2 package (pub/sub/service/action + params + launch) is tested and runs in the container.

**Reflection**
- [ ] Answered the 3 reflection questions and logged takeaways.

## Resources

**Official** — ROS2 Jazzy docs (https://docs.ros.org/en/jazzy), tutorials, design docs (https://design.ros2.org), rclpy/rclcpp API.

**Books / guides** — *A Gentle Introduction to ROS* — Jason O'Kane (free); ROS2 examples (https://github.com/ros2/examples).

**Video** — Articulated Robotics (end-to-end ROS2 robot), Robotics Back-End, The Construct.

**Tools** — `rqt`, `rqt_graph`, `ros2 topic/service/action/param`, `ros2 bag`, Foxglove Studio.

Reusable container: [../../docker/](../../docker/) · global refs: [../../REFERENCES.md](../../REFERENCES.md).

## Persist outputs (repo convention)

- Full module → `docs/notes/Phase09-ROS2-Deep-Dive.md`
- Theory → `docs/notes/phase09-theory.md` · Practical → `docs/notes/phase09-practical.md`
- Fill `docs/notes/phase09-phase-notes.md` from [../../templates/phase-notes-template.md](../../templates/phase-notes-template.md)
- ROS2 package/code → `scripts/` · diagrams → `assets/`
