# SOFTWARE

The complete open-source-first toolchain for this curriculum, pinned to **2026 stable** versions. Commercial tools are listed only as **optional**.

> Golden rule: if a tool can run in **Docker on Ubuntu**, run it that way. This keeps your host clean and your setups reproducible.

---

## Base Platform

| Tool | Recommended (2026) | Notes |
|------|--------------------|-------|
| OS | **Ubuntu 24.04 LTS (Noble)** | Primary. Native or WSL2 or VM. |
| Containers | **Docker Engine + Compose v2** | Everything runs here first. |
| Editor | **VS Code** | + Dev Containers, Python, C/C++, ROS, Docker extensions. |
| VCS | **Git + GitHub** | Portfolio lives here. |
| Shell | **bash / zsh** | |

---

## Robotics Core

| Tool | Recommended (2026) | Notes |
|------|--------------------|-------|
| Middleware | **ROS2 Jazzy Jalisco (LTS)** | Ubuntu 24.04 pairing. Rolling/Kilted only for experiments. |
| Simulator | **Gazebo Harmonic** | `gz sim`. Modern replacement for Gazebo Classic. |
| Visualization | **RViz2**, **Foxglove Studio** | Foxglove for web-based bag inspection. |
| DDS | **Fast DDS**, **Cyclone DDS** | Cyclone is a common production choice. |
| Robot description | **URDF / Xacro / SDF** | |
| Navigation | **Nav2** | |
| SLAM | **slam_toolbox**, **RTAB-Map** | |
| Manipulation | **MoveIt 2** | Optional for arms. |

---

## AI / ML / Vision

| Tool | Recommended (2026) | Notes |
|------|--------------------|-------|
| Vision | **OpenCV** | |
| Detection | **Ultralytics YOLO (v11+)** | |
| DL framework | **PyTorch** | |
| Inference | **ONNX Runtime** | Portable. Primary edge target. |
| Accelerated inference | **TensorRT** *(optional)* | NVIDIA only. |
| RL | **Gymnasium**, **Stable-Baselines3** | |
| Experiment tracking | **MLflow** | |
| Optional sim/AI | **NVIDIA Isaac Sim / Isaac ROS** *(optional)* | Needs NVIDIA GPU. |

---

## Data & Platform

| Tool | Recommended (2026) | Notes |
|------|--------------------|-------|
| Embedded DB | **SQLite** | On-robot / edge storage. |
| RDBMS | **PostgreSQL** (+ TimescaleDB) | Time-series telemetry. |
| Streaming | **Apache Kafka** (or Redpanda) | Fleet telemetry backbone. |
| Lakehouse tables | **Delta Lake**, **Apache Iceberg** | Leverages your DE background. |
| Compute | **Apache Spark** | Optional for large batch. |
| Orchestration | **Kubernetes (k3s for edge)** | |
| Robotics K8s | **KubeEdge**, **Akri** | Optional edge fleet mgmt. |
| IaC | **Terraform**, **Ansible** | |
| CI/CD | **GitHub Actions** | |
| GitOps | **Argo CD** / **Flux** | |
| Observability | **Prometheus + Grafana + Loki**, **OpenTelemetry** | |

---

## Embedded & Firmware

| Tool | Recommended (2026) | Notes |
|------|--------------------|-------|
| MCU firmware | **ESP-IDF**, **Arduino IDE / PlatformIO** | ESP32 & Arduino. |
| Micro-ROS | **micro-ROS** | ROS2 on microcontrollers. |
| SBC OS | **Raspberry Pi OS (64-bit)** / **Ubuntu Server** | Raspberry Pi 5. |
| Serial tools | **minicom**, **screen**, **pyserial** | |

---

## Language Runtimes

- **Python 3.12+** (primary)
- **C++ 17/20** (only where performance/ROS2 nodes require it)
- **Node.js** (only for dashboards/tooling if needed)

---

## Suggested VS Code Extensions

- Dev Containers · Docker · Python · Pylance · C/C++ · CMake Tools · ROS · GitHub Copilot · YAML · Mermaid Preview · Even Better TOML

---

## Optional / Commercial (not required)

- MATLAB/Simulink · NVIDIA Omniverse · Azure IoT / AWS IoT Greengrass · Foxglove cloud · Roboflow · Weights & Biases.

Use these only if you already have access; the curriculum never depends on them.
