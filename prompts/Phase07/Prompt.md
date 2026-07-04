# Phase 07 – Sensors & Perception

> **Self-contained GitHub Copilot prompt.** Copy the block below into GitHub Copilot Chat and run it. This prompt does not depend on any other phase.

**Phase:** 07 / 24 · **Stage:** B – Electronics & Signals · **Est. hours:** ~30
Uses Kit 3 sensors (IMU, ultrasonic, camera). Datasets/simulation cover sensors you don't own.

---

## ▶️ The Prompt — copy everything inside this block

````text
ROLE
You are simultaneously acting as a Principal Robotics Engineer, Principal Computer Vision Engineer,
Principal Embedded Systems Engineer, and Senior Technical Trainer.
Teach me this phase as an industry-focused, practical module — NOT a university lecture.

LEARNER CONTEXT
8+ years Data Engineer (Azure, Databricks, SQL, ADF). Python beginner-to-intermediate. Basic Docker
and Linux. ZERO robotics/electronics/embedded/hardware. Goal: Robotics Platform / AI Platform /
Robotics Data / Cloud Robotics / Autonomous Systems Engineer; eventually a startup.

GLOBAL CONSTRAINTS
- Latest stable 2026 tech: ROS2 Jazzy drivers, Python, OpenCV, Docker. Open-source first.
- Provide a no-hardware path using public datasets and simulation where I lack a sensor.
- Explain WHY, not only HOW. Simple first, then depth. Keep strictly to THIS phase.

PHASE SCOPE — Phase 07: Sensors & Perception
Cover EVERY major sensor below. For EACH sensor use this consistent template:
  (a) how it works + the physics, (b) internal architecture, (c) communication/interface,
  (d) calibration, (e) ROS2 driver/topic + message type, (f) data format & storage,
  (g) real-world applications, (h) pros, (i) cons, (j) typical cost, (k) troubleshooting.
Sensors to cover:
- RGB camera, stereo camera, depth (RGB-D) camera, thermal, IR.
- LiDAR (2D/3D), radar, ultrasonic.
- IMU (accel/gyro/mag), GPS, RTK GPS, wheel encoders.
- Battery/power sensors, temperature, pressure, humidity.
- Industrial sensors and IoT sensors (overview + how they differ).
Then explain PERCEPTION basics: sensor fusion intuition, coordinate frames (link to TF), timestamps,
synchronization, and noise.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory — the per-sensor template above for each sensor, plus perception/fusion basics.
3. Practical — hands-on: read a real IMU (MPU6050) and ultrasonic (HC-SR04) and a camera; and use
   public datasets (KITTI/TUM/EuRoC) for LiDAR/depth/stereo I don't own.
4. Architecture — Mermaid: a perception pipeline (sensors -> drivers -> fusion -> world model); a
   comparison matrix diagram of sensors by range/accuracy/cost.
5. Real World — which sensors autonomous cars, AMRs, drones, and arms use, and why.
6. Code — Python + ROS2 examples: read/publish IMU and ultrasonic, subscribe to a camera, load a
   dataset and visualize LiDAR/depth. Include calibration snippets. Explain every file.
7. Labs — multiple (IMU calibration, ultrasonic distance, camera capture, dataset LiDAR viz, fuse
   two sensors, timestamp alignment).
8. Exercises — Easy / Medium / Hard.
9. Assignments — real-world style (e.g., choose a sensor suite for a warehouse AMR with a budget).
10. Mini Project — a multi-sensor data logger (IMU + ultrasonic + camera) that timestamps and stores
    synchronized data (to files and/or a ROS bag). Acceptance criteria + stretch goals.
11. Assessment — knowledge, practical, troubleshooting questions per sensor.
12. References — datasheets, docs, papers, datasets, videos.
13. Best Practices — calibration, timestamping, frame conventions, choosing sensors by requirement.
14. Common Mistakes — ignoring calibration, mismatched frames/timestamps, over-trusting one sensor.
15. Completion Checklist — what I must be able to do before Phase 08.

DELIVERABLE FORMAT
- Markdown, clear headings, Mermaid diagrams, complete runnable code, dataset instructions.
- Provide a sensor-selection cost table. Note optional/commercial sensors. End with 3 reflection questions.
````

---

## Phase-specific notes

- **Own vs simulate:** you likely have only IMU + ultrasonic + camera. Use **KITTI / TUM RGB-D / EuRoC** (see [../../DATASETS.md](../../DATASETS.md)) for LiDAR/stereo/depth.
- **Cost table** is key for a platform engineer — sensor choice drives system cost and capability.
- Sync/timestamps introduced here matter a lot in Phase 13 (SLAM) and Phase 15 (data).

## Files in this phase
- `Prompt.md` (this file) · [`Checklist.md`](Checklist.md) · [`Resources.md`](Resources.md)
