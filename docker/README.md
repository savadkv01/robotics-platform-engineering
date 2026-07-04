# docker/

Dockerfiles and Compose stacks for reproducible environments. **Run every tool here first** before touching your host.

Environments you will build across the phases:

```
docker/
├── ros2-jazzy/       # base ROS2 dev image (Phase 04, 09)
├── simulation/       # Gazebo + RViz + ROS2 (Phase 11)
├── vision/           # OpenCV + PyTorch + ONNX (Phase 12, 17)
├── data-platform/    # Kafka + Postgres + MinIO + Spark (Phase 15)
└── mlops/            # MLflow + registry + CI runners (Phase 18)
```

Guidelines:
- Pin base image tags (e.g. `ros:jazzy`).
- Use multi-stage builds to keep images small.
- Prefer `docker compose` for multi-service stacks.
- Mount source as volumes for fast iteration; document GUI/X11 forwarding for RViz/Gazebo.
