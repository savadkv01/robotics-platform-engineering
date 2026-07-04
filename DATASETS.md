# DATASETS

Free and open datasets used across the curriculum. Prefer permissive licenses; always check each dataset's license before redistribution. Local sample data lives in [datasets/](datasets/).

> Tip: many phase prompts can also generate **synthetic data** from Gazebo/Isaac Sim so you are never blocked by dataset access.

---

## Computer Vision (Phase 12)

| Dataset | Use | Notes |
|---------|-----|-------|
| **COCO** | Object detection/segmentation | Standard benchmark. |
| **Open Images** | Detection at scale | Large, varied. |
| **Pascal VOC** | Classic detection | Small, easy to start. |
| **KITTI** | Autonomous driving vision | Stereo, detection, tracking. |
| **nuScenes / nuImages** | AV perception | Multi-sensor. |
| **Cityscapes** | Semantic segmentation | Urban scenes. |
| **Roboflow Universe** | Task-specific sets | Many free community datasets. |

---

## Depth / LiDAR / SLAM (Phases 07, 13)

| Dataset | Use | Notes |
|---------|-----|-------|
| **TUM RGB-D** | Visual SLAM benchmark | Ground-truth trajectories. |
| **EuRoC MAV** | Visual-inertial odometry | IMU + stereo. |
| **KITTI Odometry** | LiDAR/visual odometry | |
| **Newer College Dataset** | LiDAR SLAM | Handheld/legged. |
| **Radar/LiDAR sets (Oxford, nuScenes)** | Fusion | |

---

## IMU / Motion / Inertial (Phases 07, 13)

| Dataset | Use |
|---------|-----|
| **EuRoC MAV IMU** | IMU + vision fusion |
| **UZH-FPV Drone Racing** | High-rate IMU |
| **Public MPU6050/BNO055 logs** | Calibration practice |

---

## Robot Learning / RL / Manipulation (Phase 14)

| Dataset / Benchmark | Use |
|---------------------|-----|
| **Gymnasium environments** | Classic RL |
| **RoboSuite / robomimic** | Manipulation demos |
| **Open X-Embodiment** | Large robot-learning corpus |
| **D4RL** | Offline RL |

---

## Time-Series / Telemetry (Phase 15)

| Source | Use |
|--------|-----|
| **Self-generated ROS bags** | Fleet telemetry pipelines |
| **NASA bearing / turbofan (CMAPSS)** | Predictive maintenance |
| **UCI sensor datasets** | Anomaly detection |

---

## Audio / Voice (Phase 14)

| Dataset | Use |
|---------|-----|
| **Common Voice (Mozilla)** | Speech recognition |
| **Speech Commands** | Wake-word / commands |

---

## Generating Your Own Data

- **Gazebo / Isaac Sim** → labeled images, depth, LiDAR scans, IMU streams.
- **ROS bag recording** (`ros2 bag record`) → real telemetry from your own robot.
- **Roboflow** → annotate your own images for custom detection.

Always store large data outside Git (use Git LFS or object storage) and keep only small samples in [datasets/](datasets/).
