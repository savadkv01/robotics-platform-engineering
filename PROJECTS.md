# PROJECTS

The project catalog. **Mini projects** live at the end of every phase; **large projects** span multiple phases. Build these into your GitHub portfolio (see [Phase 24](.github/prompts/phase24-career-preparation.prompt.md)).

---

## Large / Cross-Phase Projects

### LP-1 · Autonomous Mobile Robot (AMR) — simulation → hardware
Spans **Phase 09 → 14**, deployed in **22 → 23**.
A differential-drive robot that maps a room, localizes, avoids obstacles, and navigates to goals. Starts fully in Gazebo, ends on a real Raspberry Pi robot.

### LP-2 · Fleet Data Platform
Spans **Phase 15 → 19**.
Ingest ROS bag + live telemetry via Kafka, land it in a Delta/Iceberg lakehouse, build fleet dashboards, add a feature store and monitoring. Leverages your data-engineering background directly.

### LP-3 · Enterprise Robotics Capstone Platform
Spans **Phase 20 → 23**.
Design (21) and implement (22) an end-to-end platform — robot(s) + edge + cloud + data + MLOps + observability — then run part of it on real hardware (23).

---

## Per-Phase Mini Projects

| Phase | Mini Project |
|-------|--------------|
| 01 | Robotics market & vendor landscape report + opportunity map |
| 02 | 2D/3D transform library + robot arm reach visualizer |
| 03 | Reusable Python robotics utility package (typed, tested, packaged) |
| 04 | Dockerized ROS2 dev container + multi-service Compose stack |
| 05 | LED + button + buzzer breadboard circuit, measured & documented |
| 06 | ESP32 sensor node publishing over serial/micro-ROS |
| 07 | Multi-sensor data logger (IMU + ultrasonic + camera) |
| 08 | Modbus/MQTT sensor gateway with a protocol comparison bench |
| 09 | ROS2 pub/sub/service/action package with params & launch |
| 10 | URDF/Xacro model of a mobile robot visualized in RViz2 |
| 11 | Gazebo world with a sensor-equipped robot + teleop |
| 12 | Real-time object detection + tracking ROS2 node |
| 13 | SLAM mapping + Nav2 goal navigation in simulation |
| 14 | RL policy or behavior-tree controller for the AMR |
| 15 | ROS bag → Kafka → Delta Lake pipeline + fleet analytics |
| 16 | Edge/cloud split deployment with OTA update demo |
| 17 | Quantized ONNX model benchmark (CPU vs. accelerator) |
| 18 | End-to-end MLOps pipeline with model registry + CI/CD |
| 19 | Observability + GitOps stack for a robot service |
| 20 | Reference architecture for one industry vertical |
| 21 | Full capstone design document + ADRs |
| 22 | Running capstone platform (Docker/K8s, local) |
| 23 | Physical robot: assembled, wired, ROS2-integrated |
| 24 | Portfolio site + architecture case studies + resume |

---

## Portfolio Guidance

- One **public GitHub repo per large project**, with README, architecture diagram, demo GIF/video, and a write-up.
- Mini projects can live in a **monorepo** of learning exercises.
- Every project should answer: *What problem? What architecture? What tradeoffs? What did I learn?*

Difficulty, acceptance criteria, and stretch goals for each project are generated inside the corresponding phase prompt.
