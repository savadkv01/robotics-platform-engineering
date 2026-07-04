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

1. Open **GitHub Copilot Chat** in VS Code.
2. Open the phase you want, e.g. [prompts/Phase01/Prompt.md](prompts/Phase01/Prompt.md).
3. Copy the **prompt block** into Copilot Chat and run it.
4. Copilot generates the full learning material (theory, code, labs, diagrams, assessments).
5. Work through the phase, then use the phase [Checklist.md](prompts/Phase01/Checklist.md) before advancing.
6. Track your progress in [LEARNING_PLAN.md](LEARNING_PLAN.md).

Each prompt is **self-contained** and **never depends on another prompt**.

---

## Learning Principles

- **Industry roadmap, not a university course.** Everything is practical.
- **Every theory topic has a practical implementation.**
- **Open-source first.** Commercial tools are only ever *optional*.
- **Simulation before hardware.** Hardware appears only in the later phases.
- **Explain WHY, not only HOW.**

---

## Phase Map

| # | Phase | Focus |
|---|-------|-------|
| 01 | [Robotics Industry Overview](prompts/Phase01/Prompt.md) | Landscape, categories, business models |
| 02 | [Engineering Mathematics](prompts/Phase02/Prompt.md) | Practical robotics math |
| 03 | [Python for Robotics](prompts/Phase03/Prompt.md) | NumPy, OpenCV, async, packaging |
| 04 | [Linux & Docker](prompts/Phase04/Prompt.md) | Ubuntu, containers, networking |
| 05 | [Electronics Fundamentals](prompts/Phase05/Prompt.md) | Voltage → circuits (zero knowledge) |
| 06 | [Embedded Systems](prompts/Phase06/Prompt.md) | MCUs, GPIO, ESP32, Raspberry Pi |
| 07 | [Sensors & Perception](prompts/Phase07/Prompt.md) | Every major sensor |
| 08 | [Industrial Communication](prompts/Phase08/Prompt.md) | CAN, Modbus, DDS, MQTT, OPC UA |
| 09 | [ROS2 Deep Dive](prompts/Phase09/Prompt.md) | Production ROS2 |
| 10 | [Robot Modeling](prompts/Phase10/Prompt.md) | URDF, Xacro, TF, RViz |
| 11 | [Simulation](prompts/Phase11/Prompt.md) | Gazebo, Isaac Sim, digital twins |
| 12 | [Computer Vision](prompts/Phase12/Prompt.md) | OpenCV, YOLO, VLMs |
| 13 | [Navigation](prompts/Phase13/Prompt.md) | SLAM, Nav2, planning |
| 14 | [AI for Robotics](prompts/Phase14/Prompt.md) | ML, RL, embodied AI |
| 15 | [Robotics Data Engineering](prompts/Phase15/Prompt.md) | ROS bags, Kafka, Lakehouse |
| 16 | [Cloud Robotics](prompts/Phase16/Prompt.md) | Edge/cloud, K8s, fleets |
| 17 | [Edge AI](prompts/Phase17/Prompt.md) | ONNX, TensorRT, quantization |
| 18 | [MLOps](prompts/Phase18/Prompt.md) | Training, deployment, registry |
| 19 | [Platform Engineering](prompts/Phase19/Prompt.md) | Observability, security, IaC |
| 20 | [Enterprise Robotics Architecture](prompts/Phase20/Prompt.md) | Warehouse, airport, hospital… |
| 21 | [Capstone Design](prompts/Phase21/Prompt.md) | Platform architecture |
| 22 | [Capstone Implementation](prompts/Phase22/Prompt.md) | Build it locally with Docker |
| 23 | [Hardware Implementation](prompts/Phase23/Prompt.md) | Build a real robot |
| 24 | [Career Preparation](prompts/Phase24/Prompt.md) | Portfolio, interviews |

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
└── prompts/
    ├── Phase01/ { Prompt.md, Checklist.md, Resources.md }
    ├── Phase02/ ...
    └── Phase24/ ...
```

---

## Core Stack (2026, open-source first)

Ubuntu 24.04 LTS · Docker · **ROS2 Jazzy Jalisco** · Gazebo (Harmonic) · RViz2 · OpenCV · Python · C++ (only where required) · VS Code · Git/GitHub · SQLite · PostgreSQL · Kafka · Delta Lake · Apache Iceberg · MLflow · ONNX Runtime · (TensorRT optional) · Raspberry Pi 5 · ESP32 · Arduino.

See [SOFTWARE.md](SOFTWARE.md) and [HARDWARE.md](HARDWARE.md).

---

## License

See [LICENSE.md](LICENSE.md).
