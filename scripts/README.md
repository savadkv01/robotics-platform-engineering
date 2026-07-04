# scripts/

Helper scripts you build during the course (setup, data pipelines, deployment). Keep them small and documented.

Ideas that appear in the phases:

- `setup-ubuntu.sh` — install base toolchain (Phase 04)
- `ros2-devcontainer/` — reproducible ROS2 environment (Phase 04, 09)
- `record-bag.sh` / `bag-to-delta.py` — data pipeline helpers (Phase 15)
- `flash-esp32.sh` — firmware flashing helper (Phase 06)

Prefer POSIX `sh`/`bash` for Linux and document any Windows/WSL differences.
