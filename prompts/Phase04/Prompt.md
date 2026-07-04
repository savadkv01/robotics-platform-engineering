# Phase 04 – Linux & Docker

> **Self-contained GitHub Copilot prompt.** Copy the block below into GitHub Copilot Chat and run it. This prompt does not depend on any other phase.

**Phase:** 04 / 24 · **Stage:** A – Foundations · **Est. hours:** ~20

---

## ▶️ The Prompt — copy everything inside this block

````text
ROLE
You are simultaneously acting as a Principal DevOps Engineer, Principal Platform Engineer,
Principal Robotics Engineer, and Senior Technical Trainer.
Teach me this phase as an industry-focused, practical module — NOT a university lecture.

LEARNER CONTEXT
8+ years Data Engineer (Azure, Databricks, SQL Server, ADF). Python beginner-to-intermediate.
BASIC Docker and Linux only. ZERO robotics/electronics/embedded/hardware. Goal: Robotics Platform /
AI Platform / Robotics Data / Cloud Robotics / Autonomous Systems Engineer; eventually a startup.

GLOBAL CONSTRAINTS
- Latest stable 2026 tech: Ubuntu 24.04 LTS, Docker Engine + Compose v2. Open-source first.
- Everything reproducible. This environment becomes the base for ALL later phases (esp. ROS2).
- Explain WHY, not only HOW. Simple first, then depth. Keep strictly to THIS phase.

PHASE SCOPE — Phase 04: Linux & Docker
1. Ubuntu 24.04 fundamentals: filesystem hierarchy, permissions, users/groups, package management (apt).
2. Shell mastery: navigation, pipes, redirection, processes, env vars, useful CLI tools, scripting.
3. systemd: services, units, journaling (running a robot process as a service).
4. Networking basics: IP, ports, DNS, SSH, firewall (ufw), scp/rsync, port-forwarding for GUIs.
5. Git & GitHub: branching, PR workflow, .gitignore, LFS for large robotics data.
6. VS Code: Dev Containers, Remote-SSH, extensions for robotics/Docker/Python.
7. Docker deep dive: images vs containers, Dockerfile, layers/caching, volumes, networks, users,
   multi-stage builds, image size, GPU passthrough (concept), X11/GUI forwarding for RViz/Gazebo.
8. Docker Compose: multi-service stacks, healthchecks, env files, profiles.
9. Reproducible dev environments as a discipline (why containers matter for robotics teams).

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory — each topic explained with robotics context.
3. Practical — step-by-step commands and configs I can run now.
4. Architecture — Mermaid: a deployment diagram of a containerized robotics dev environment; a
   network diagram showing host, containers, and GUI forwarding.
5. Real World — how robotics teams use Docker for reproducibility, CI, and edge deployment.
6. Code — a complete ROS2 Dev Container (Dockerfile + devcontainer.json) and a docker-compose.yml
   with multiple services. Explain every file. Include GUI (RViz) forwarding instructions for
   Linux/Windows(WSL2)/macOS.
7. Labs — multiple (build/run an image, persist data with volumes, run a process under systemd,
   set up SSH keys, create a Compose stack).
8. Exercises — Easy / Medium / Hard.
9. Assignments — real-world style (e.g., containerize an app and document the setup).
10. Mini Project — a reusable ROS2 dev container + a multi-service Compose stack (e.g., app +
    database + message broker) with a Makefile/scripts. Acceptance criteria + stretch goals.
11. Assessment — knowledge, practical, troubleshooting questions (with answers).
12. References — books, GitHub, docs, videos (prefer free).
13. Best Practices — image hygiene, non-root containers, secrets, layer caching, .dockerignore.
14. Common Mistakes — running as root, huge images, no volumes, latest-tag pinning, X11 confusion.
15. Completion Checklist — what I must be able to do before Phase 05.

DELIVERABLE FORMAT
- Markdown, clear headings, Mermaid diagrams, complete runnable configs.
- Note anything optional/commercial. End with 3 reflection questions.
````

---

## Phase-specific notes

- **This is the most important foundation phase.** The Dev Container you build here is reused in Phases 09–22.
- On **Windows**, prefer **WSL2 + Ubuntu 24.04**; document X11 forwarding for GUIs (RViz/Gazebo).
- Save the reusable images under [../../docker/](../../docker/).

## Files in this phase
- `Prompt.md` (this file) · [`Checklist.md`](Checklist.md) · [`Resources.md`](Resources.md)
