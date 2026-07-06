# Robotics Platform Engineer Learning

A **prompt-driven, industry-focused** learning repository that takes you from **zero robotics / electronics / hardware knowledge** to **enterprise-grade, AI-powered Robotics Platform Engineering**.

> This repository does **NOT** contain the learning material itself.
> It contains **GitHub Copilot prompt files**. Each prompt is executed **independently** in GitHub Copilot Chat to *generate* the learning material for that phase, on demand. This keeps token usage minimal and each session focused on **one phase at a time**.

---

## Who This Is For

A learner with:

- 8+ years as a **Data Engineer**
- Strong **Azure** background (Databricks, SQL Server, Azure Data Factory)
- **Python** (beginner → intermediate)
- **Docker** basics, **Linux** basics
- **ZERO** Robotics, Electronics, Embedded, or Hardware experience

Target roles after completion:

- Robotics Platform Engineer
- AI Platform Engineer
- Robotics Data Engineer
- Cloud Robotics Engineer
- Autonomous Systems Engineer

…with enough depth to eventually **build robotics products or a startup**.

---

## How To Use This Repository

1. Open **GitHub Copilot Chat** in VS Code (Agent mode).
2. Run the phase you want as a prompt, e.g. type `/phase01-robotics-industry-overview` in Copilot Chat, or open [.github/prompts/phase01-robotics-industry-overview.prompt.md](.github/prompts/phase01-robotics-industry-overview.prompt.md) and run it.
3. Copilot generates the full learning material (deep theory, code, labs, diagrams, assessments).
4. Each prompt file has an embedded **completion checklist** and **resources** section — tick the checklist before advancing.
5. Track your progress in [LEARNING_PLAN.md](LEARNING_PLAN.md).

Each prompt is **self-contained** and **never depends on another prompt**. Deep theory comes first, then a practical (Docker-first) implementation.

---

## Learning Principles

- **Deep theory first, then practical.** Go to first principles, then make it concrete with code.
- **Every theory topic has a practical implementation.**
- **Open-source first.** Commercial tools are only ever *optional*.
- **Simulation before hardware.** Hardware appears only in the later phases.
- **Explain WHY, not only HOW.**

---

## Phase Map

| # | Phase | Focus |
|---|-------|-------|
| 01 | [Robotics Industry Overview](.github/prompts/phase01-robotics-industry-overview.prompt.md) | Landscape, categories, business models |
| 02 | [Engineering Mathematics](.github/prompts/phase02-engineering-mathematics.prompt.md) | Robotics math from first principles |
| 03 | [Python for Robotics](.github/prompts/phase03-python-for-robotics.prompt.md) | NumPy, OpenCV, async, packaging |
| 04 | [Linux & Docker](.github/prompts/phase04-linux-and-docker.prompt.md) | Ubuntu, containers, networking |
| 05 | [Electronics Fundamentals](.github/prompts/phase05-electronics-fundamentals.prompt.md) | Voltage → circuits (zero knowledge) |
| 06 | [Embedded Systems](.github/prompts/phase06-embedded-systems.prompt.md) | MCUs, GPIO, ESP32, Raspberry Pi |
| 07 | [Sensors & Perception](.github/prompts/phase07-sensors-and-perception.prompt.md) | Every major sensor |
| 08 | [Industrial Communication](.github/prompts/phase08-industrial-communication.prompt.md) | CAN, Modbus, DDS, MQTT, OPC UA |
| 09 | [ROS2 Deep Dive](.github/prompts/phase09-ros2-deep-dive.prompt.md) | Production ROS2 |
| 10 | [Robot Modeling](.github/prompts/phase10-robot-modeling.prompt.md) | URDF, Xacro, TF, RViz |
| 11 | [Simulation](.github/prompts/phase11-simulation.prompt.md) | Gazebo, Isaac Sim, digital twins |
| 12 | [Computer Vision](.github/prompts/phase12-computer-vision.prompt.md) | OpenCV, YOLO, VLMs |
| 13 | [Navigation](.github/prompts/phase13-navigation.prompt.md) | SLAM, Nav2, planning |
| 14 | [AI for Robotics](.github/prompts/phase14-ai-for-robotics.prompt.md) | ML, RL, embodied AI |
| 15 | [Robotics Data Engineering](.github/prompts/phase15-robotics-data-engineering.prompt.md) | ROS bags, Kafka, Lakehouse |
| 16 | [Cloud Robotics](.github/prompts/phase16-cloud-robotics.prompt.md) | Edge/cloud, K8s, fleets |
| 17 | [Edge AI](.github/prompts/phase17-edge-ai.prompt.md) | ONNX, TensorRT, quantization |
| 18 | [MLOps](.github/prompts/phase18-mlops.prompt.md) | Training, deployment, registry |
| 19 | [Platform Engineering](.github/prompts/phase19-platform-engineering.prompt.md) | Observability, security, IaC |
| 20 | [Enterprise Robotics Architecture](.github/prompts/phase20-enterprise-robotics-architecture.prompt.md) | Warehouse, airport, hospital… |
| 21 | [Capstone Design](.github/prompts/phase21-capstone-design.prompt.md) | Platform architecture |
| 22 | [Capstone Implementation](.github/prompts/phase22-capstone-implementation.prompt.md) | Build it locally with Docker |
| 23 | [Hardware Implementation](.github/prompts/phase23-hardware-implementation.prompt.md) | Build a real robot |
| 24 | [Career Preparation](.github/prompts/phase24-career-preparation.prompt.md) | Portfolio, interviews |

See the full narrative in [ROADMAP.md](ROADMAP.md).

---

## Repository Layout

```
Robotics-Platform-Engineer-Learning/
├── README.md
├── ROADMAP.md
├── LEARNING_PLAN.md
├── SOFTWARE.md
├── HARDWARE.md
├── PROJECTS.md
├── DATASETS.md
├── REFERENCES.md
├── BOM.md
├── LICENSE.md
├── docs/
├── diagrams/
├── assets/
├── templates/
├── scripts/
├── docker/
├── datasets/
└── .github/
    ├── copilot-instructions.md
    └── prompts/
        ├── phase01-robotics-industry-overview.prompt.md
        ├── phase02-engineering-mathematics.prompt.md
        └── … phase24-career-preparation.prompt.md
```

---

## Core Stack (2026, open-source first)

Ubuntu 24.04 LTS · Docker · **ROS2 Jazzy Jalisco** · Gazebo (Harmonic) · RViz2 · OpenCV · Python · C++ (only where required) · VS Code · Git/GitHub · SQLite · PostgreSQL · Kafka · Delta Lake · Apache Iceberg · MLflow · ONNX Runtime · (TensorRT optional) · Raspberry Pi 5 · ESP32 · Arduino.

See [SOFTWARE.md](SOFTWARE.md) and [HARDWARE.md](HARDWARE.md).

---

## License

See [LICENSE.md](LICENSE.md).
