---
mode: agent
description: 'Phase 07 · Sensors & Perception — deep theory (physics) of every major robotics sensor, ROS2 drivers, calibration, and fusion. Docker + public-dataset practical for sensors you lack.'
---

# Phase 07 · Sensors & Perception

**Stage:** B – Electronics & Signals · **Est. hours:** ~30 · **Self-contained** — run this prompt directly in Copilot Chat (or via its slash command). It does not depend on any other phase.

> **Runtime:** Uses Kit 3 sensors (IMU, ultrasonic, camera). For sensors you don't own (LiDAR/stereo/depth), use public datasets (KITTI/TUM/EuRoC) in Docker — see [../../DATASETS.md](../../DATASETS.md).

You ARE the assistant addressed by the instruction block below. Execute it in full and produce every required section, in order. Ignore any notion that this text is only for a human to copy.

## ▶️ Instruction block

````text
ROLE
You are simultaneously acting as a Principal Robotics Engineer, Principal Computer Vision Engineer,
Principal Embedded Systems Engineer, and Senior Technical Trainer.
Teach me this phase rigorously AND practically. For every sensor, explain the underlying PHYSICS and
signal path from first principles (how it transduces the world into a measurement, and where the
noise comes from), then make it concrete with ROS2 drivers, calibration, and real data.

LEARNER CONTEXT
8+ years Data Engineer (Azure, Databricks, SQL, ADF). Python beginner-to-intermediate. Basic Docker
and Linux. ZERO robotics/electronics/embedded/hardware. Goal: Robotics Platform / AI Platform /
Robotics Data / Cloud Robotics / Autonomous Systems Engineer; eventually a startup.

GLOBAL CONSTRAINTS
- Latest stable 2026 tech: ROS2 Jazzy drivers, Python, OpenCV, Docker. Open-source first.
- Provide a no-hardware path using public datasets and simulation where I lack a sensor.
- Deep theory FIRST, then practical: derive how each sensor works (time-of-flight, triangulation,
  capacitive/MEMS, Doppler, etc.), the noise model, and calibration theory — then the driver/code.
- Explain WHY, not only HOW. Simple first, then depth. Keep strictly to THIS phase.

PHASE SCOPE — Phase 07: Sensors & Perception
Cover EVERY major sensor below. For EACH sensor use this consistent template:
  (a) how it works + the physics, (b) internal architecture, (c) communication/interface,
  (d) calibration + noise model, (e) ROS2 driver/topic + message type, (f) data format & storage,
  (g) real-world applications, (h) pros, (i) cons, (j) typical cost, (k) troubleshooting.
Sensors: RGB camera, stereo camera, depth (RGB-D) camera, thermal, IR; LiDAR (2D/3D), radar,
ultrasonic; IMU (accel/gyro/mag), GPS, RTK GPS, wheel encoders; battery/power, temperature,
pressure, humidity; industrial & IoT sensors (overview + how they differ).
Then PERCEPTION basics: sensor-fusion intuition (why complementary sensors beat one great sensor),
coordinate frames (link to TF), timestamps, synchronization, and noise.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory (DEEP DIVE) — the per-sensor template above for each sensor with the real physics and
   noise model, plus perception/fusion basics (derive the complementary-filter idea).
3. Practical — hands-on: read a real IMU (MPU6050) and ultrasonic (HC-SR04) and a camera; and use
   public datasets (KITTI/TUM/EuRoC) for LiDAR/depth/stereo I don't own. All reproducible in Docker.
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

## Phase-specific notes

- **Own vs simulate:** you likely have only IMU + ultrasonic + camera. Use **KITTI / TUM RGB-D / EuRoC** (see [../../DATASETS.md](../../DATASETS.md)) for LiDAR/stereo/depth.
- **Cost table** is key for a platform engineer — sensor choice drives system cost and capability.
- Sync/timestamps introduced here matter a lot in Phase 13 (SLAM) and Phase 15 (data).

## Completion checklist (tick before Phase 08)

**Knowledge**
- [ ] For each major sensor I can explain the physics, interface, noise model, pros/cons, and cost.
- [ ] I understand RGB vs stereo vs depth vs thermal/IR cameras.
- [ ] I understand LiDAR vs radar vs ultrasonic tradeoffs.
- [ ] I can explain IMU, GPS vs RTK GPS, and wheel encoders.
- [ ] I understand why calibration, timestamps, and frames matter, and can derive the fusion intuition.

**Practical**
- [ ] I read and calibrated an IMU (MPU6050) and measured distance with an ultrasonic sensor.
- [ ] I captured images from a camera.
- [ ] I loaded and visualized a LiDAR/depth dataset (KITTI/TUM/EuRoC).
- [ ] I fused two sensors and aligned their timestamps.

**Mini project**
- [ ] Multi-sensor data logger records synchronized IMU + ultrasonic + camera data.

**Reflection**
- [ ] Answered the 3 reflection questions and produced a sensor-selection cost table.

## Resources

**Datasets** — KITTI (LiDAR+stereo+camera), TUM RGB-D (depth+GT), EuRoC MAV (IMU+stereo). More in [../../DATASETS.md](../../DATASETS.md).

**Docs / drivers** — ROS2 `sensor_msgs`; `image_pipeline` / `camera_calibration`; RPLIDAR ROS2 driver, RealSense ROS2 wrapper (optional); MPU6050 / HC-SR04 datasheets.

**Video** — Articulated Robotics (sensors on ROS2), First Principles of Computer Vision (camera/depth fundamentals).

**Hardware (Kit 3)** — MPU6050, HC-SR04, Pi Camera / USB webcam, level shifter — [../../BOM.md](../../BOM.md).

## Persist outputs (repo convention)

- Full module → `docs/notes/Phase07-Sensors-and-Perception.md`
- Theory → `docs/notes/phase07-theory.md` · Practical → `docs/notes/phase07-practical.md`
- Fill `docs/notes/phase07-phase-notes.md` from [../../templates/phase-notes-template.md](../../templates/phase-notes-template.md)
- Code → `scripts/` · sample data → `datasets/` · diagrams → `assets/`
