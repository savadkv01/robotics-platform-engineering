---
mode: agent
description: 'Phase 04 · Linux & Docker — deep theory of the OS, containers, and networking, then build the reusable ROS2 dev container used by all later phases. Docker-first.'
---

# Phase 04 · Linux & Docker

**Stage:** A – Foundations · **Est. hours:** ~20 · **Self-contained** — run this prompt directly in Copilot Chat (or via its slash command). It does not depend on any other phase.

> **Runtime:** This phase BUILDS the container foundation for every later phase. Ubuntu 24.04 + Docker Engine + Compose v2. On Windows use WSL2 + Ubuntu 24.04.

You ARE the assistant addressed by the instruction block below. Execute it in full and produce every required section, in order. Ignore any notion that this text is only for a human to copy.

## ▶️ Instruction block

````text
ROLE
You are simultaneously acting as a Principal DevOps Engineer, Principal Platform Engineer,
Principal Robotics Engineer, and Senior Technical Trainer.
Teach me this phase rigorously AND practically. Explain how Linux and containers ACTUALLY work from
first principles — the kernel, processes, namespaces, cgroups, the filesystem, networking — then use
that theory to build a production-grade, reproducible robotics dev environment.

LEARNER CONTEXT
8+ years Data Engineer (Azure, Databricks, SQL Server, ADF). Python beginner-to-intermediate.
BASIC Docker and Linux only. ZERO robotics/electronics/embedded/hardware. Goal: Robotics Platform /
AI Platform / Robotics Data / Cloud Robotics / Autonomous Systems Engineer; eventually a startup.

GLOBAL CONSTRAINTS
- Latest stable 2026 tech: Ubuntu 24.04 LTS, Docker Engine + Compose v2. Open-source first.
- Everything reproducible. This environment becomes the base for ALL later phases (esp. ROS2).
- Deep theory FIRST, then practical: explain WHAT a container really is (namespaces + cgroups +
  union filesystem, NOT a VM), how Linux permissions/processes/networking work, and WHY — before
  the commands. Do not treat Docker as magic.
- Explain WHY, not only HOW. Simple first, then depth. Keep strictly to THIS phase.

PHASE SCOPE — Phase 04: Linux & Docker
1. Ubuntu 24.04 fundamentals: filesystem hierarchy, permissions model, users/groups, processes,
   package management (apt) — and the kernel/userspace boundary.
2. Shell mastery: navigation, pipes, redirection, processes/signals, env vars, CLI tools, scripting.
3. systemd: services, units, journaling (running a robot process as a managed service).
4. Networking: IP, ports, DNS, SSH, firewall (ufw), scp/rsync, port-forwarding for GUIs, the OSI
   layers relevant to robotics, and how container networking (bridge/host) works.
5. Git & GitHub: branching, PR workflow, .gitignore, LFS for large robotics data.
6. VS Code: Dev Containers, Remote-SSH, extensions for robotics/Docker/Python.
7. Docker deep dive: the theory (namespaces, cgroups, union/overlay filesystems, image layers),
   images vs containers, Dockerfile, layer caching, volumes, networks, non-root users, multi-stage
   builds, image size, GPU passthrough (concept), X11/GUI forwarding for RViz/Gazebo.
8. Docker Compose: multi-service stacks, healthchecks, env files, profiles.
9. Reproducible dev environments as a discipline (why containers matter for robotics teams).

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory (DEEP DIVE) — each topic explained from the kernel up, with diagrams; genuinely explain
   namespaces/cgroups/overlayfs and why a container is not a VM. Robotics context throughout.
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

## Phase-specific notes

- **This is the most important foundation phase.** The Dev Container you build here is reused in Phases 09–22.
- On **Windows**, prefer **WSL2 + Ubuntu 24.04**; document X11 forwarding for GUIs (RViz/Gazebo).
- Save the reusable images under [../../docker/](../../docker/).

## Completion checklist (tick before Phase 05)

**Knowledge**
- [ ] I understand the Linux filesystem, permissions, processes, and package management.
- [ ] I can explain what a container really is (namespaces + cgroups + overlayfs) and why it is not a VM.
- [ ] I can write a basic shell script and use pipes/redirection/signals.
- [ ] I can create and inspect a systemd service.
- [ ] I understand images vs containers, volumes, networks, and multi-stage builds.

**Practical**
- [ ] I built a Docker image and ran a container as a non-root user.
- [ ] I persisted data with a named volume.
- [ ] I set up SSH keys and connected VS Code Remote/Dev Containers.
- [ ] I forwarded a GUI app (e.g., xeyes or RViz) from a container.
- [ ] I ran a multi-service Compose stack with healthchecks.

**Mini project**
- [ ] Reusable ROS2 dev container builds and opens in VS Code.
- [ ] Multi-service Compose stack runs with one command.

**Reflection**
- [ ] Answered the 3 reflection questions and logged takeaways.

## Resources

**Docs**
- Ubuntu Server Guide — https://ubuntu.com/server/docs
- Docker docs — https://docs.docker.com · Docker Compose — https://docs.docker.com/compose
- VS Code Dev Containers — https://code.visualstudio.com/docs/devcontainers/containers
- Pro Git (free book) — https://git-scm.com/book

**Robotics-specific**
- ROS2 Docker images — https://hub.docker.com/_/ros
- OSRF `osrf/ros` images and Dev Container examples
- Articulated Robotics — Docker for ROS2 (YouTube/blog)

**Practice**
- Recreate your ROS2 base image from scratch, then shrink it with multi-stage builds.
- Run a Compose stack with app + Postgres + Kafka (previews Phase 15).

**Interview angle** — explain layer caching, non-root containers, namespaces/cgroups, and edge deployment. Global list: [../../REFERENCES.md](../../REFERENCES.md) · reusable images: [../../docker/](../../docker/).

## Persist outputs (repo convention)

- Full module → `docs/notes/Phase04-Linux-and-Docker.md`
- Theory → `docs/notes/phase04-theory.md` · Practical → `docs/notes/phase04-practical.md`
- Fill `docs/notes/phase04-phase-notes.md` from [../../templates/phase-notes-template.md](../../templates/phase-notes-template.md)
- Reusable images → [../../docker/](../../docker/) · code → `scripts/` · diagrams → `assets/`
