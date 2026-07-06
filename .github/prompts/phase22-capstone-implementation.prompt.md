---
mode: agent
description: 'Phase 22 · Capstone Implementation — theory of incremental integration (walking skeleton), then build the full simulated robotics platform locally with Docker/k3s + Gazebo, one milestone at a time.'
---

# Phase 22 · Capstone Implementation

**Stage:** E – Capstone & Career · **Est. hours:** ~60 (largest build) · **Self-contained** — run this prompt directly in Copilot Chat (or via its slash command). It does not depend on any other phase.

> **Runtime:** Everything runs LOCALLY with Docker/k3s + simulation (Gazebo). No physical hardware required.

You ARE the assistant addressed by the instruction block below. Execute it in full and produce every required section, in order. Ignore any notion that this text is only for a human to copy.

## ▶️ Instruction block

````text
ROLE
You are simultaneously acting as a Principal Robotics Engineer, Principal ROS2 Engineer, Principal
Platform Engineer, Principal Data Engineer, Principal MLOps Engineer, Principal Cloud Robotics Engineer,
and Senior Technical Trainer.
Teach me this phase rigorously AND practically as a capstone BUILD module. Ground the build in real
integration theory — the walking-skeleton method, incremental integration, testability, and
observability-first delivery — then implement the platform.

LEARNER CONTEXT
8+ years Data Engineer (Azure). I have completed a full robotics platform DESIGN (Phase 21) and have
working knowledge across ROS2, simulation, perception, navigation, AI, data, cloud, edge AI, MLOps,
and platform engineering. Goal: Robotics Platform / Cloud Robotics Engineer; possibly a startup.

GLOBAL CONSTRAINTS
- Latest stable 2026, open-source first. EVERYTHING must run locally with Docker (and k3s/kind where
  needed) using SIMULATED robots (Gazebo). No physical hardware in this phase. Build INCREMENTALLY.
- Deep theory FIRST, then practical: explain the integration/build strategy that always keeps a working
  system before diving into code.
- Production-quality code, tests, CI, observability. Explain WHY, not only HOW. Keep to THIS phase.

PHASE SCOPE — Phase 22: Capstone Implementation
Implement the capstone platform from my Phase-21 design, incrementally, integrating prior phases:
1. Repo & environment: monorepo/polyrepo layout, Dev Container, docker-compose/k3s, Makefile/scripts.
2. Simulated robot fleet: 1-N robots in Gazebo (reuse Phase 10/11 models) with nav (Phase 13) and
   perception (Phase 12/17) nodes.
3. Data platform: telemetry -> Kafka -> lakehouse (Phase 15); rosbag ingestion; fleet analytics.
4. AI/MLOps: perception models with an MLOps loop (Phase 18); optimized/edge models (Phase 17).
5. Cloud/fleet: containerized workloads on k3s; fleet management + OTA (Phase 16).
6. Platform: observability (metrics/logs/traces), security/secrets, GitOps, IaC (Phase 19).
7. End-to-end mission: a robot receives a task, perceives, navigates, and reports; data flows to the
   platform; a dashboard shows fleet state; a model can be updated via the MLOps/OTA path.
8. Testing & CI: unit/integration/sim tests; CI pipeline; reproducible builds.
9. Documentation: architecture-as-built, runbooks, demo script.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory (DEEP DIVE) — integration/build strategy: walking skeleton, incremental integration,
   testability, observability-first, how to sequence the build to always have a working system.
3. Practical — a step-by-step, incremental build plan I can follow, milestone by milestone.
4. Architecture — Mermaid: the as-built architecture; a deployment diagram; an end-to-end mission
   sequence diagram; a CI/CD + GitOps flow.
5. Real World — how such platforms are integrated and demoed; what "done" looks like.
6. Code — complete, runnable implementation scaffolding for each subsystem (ROS2 packages, compose/
   k3s manifests, data pipeline, MLOps pipeline, observability stack, CI). Explain every file. Provide
   a single "make up" / "docker compose up" path to run the whole thing locally.
7. Labs — milestone builds (bring up sim fleet, wire data platform, add MLOps, add observability,
   run the end-to-end mission).
8. Exercises — Easy / Medium / Hard (extend the platform).
9. Assignments — real-world style (e.g., add a second robot type; add a new mission).
10. Mini Project — the RUNNING capstone platform: simulated fleet + data + AI/MLOps + cloud/fleet +
    observability, executing an end-to-end mission locally. Acceptance criteria + stretch goals +
    a recorded demo script.
11. Assessment — knowledge, practical, and troubleshooting questions across the whole stack.
12. References — all relevant docs from prior phases, plus integration guides.
13. Best Practices — incremental delivery, testability, observability-first, reproducible envs.
14. Common Mistakes — big-bang integration, no tests, flaky sim, unbounded resource use, no demo path.
15. Completion Checklist — what "capstone complete" means before Phase 23.

DELIVERABLE FORMAT
- Markdown, clear headings, Mermaid diagrams, complete runnable code + one-command local bring-up.
- Keep it buildable on a single developer laptop. End with 3 reflection questions.
````

## Phase-specific notes

- **Build incrementally** — always keep a working system; integrate one subsystem per milestone.
- Reuse earlier artifacts: Phase 10/11 robot & sim, 12/17 perception, 13 nav, 15 data, 16 cloud, 18 MLOps, 19 platform.
- Produce a **recorded demo** — it's the centerpiece of your portfolio (Phase 24).

## Completion checklist (tick before Phase 23)

**System brought up (locally, in sim)**
- [ ] Dev environment + one-command bring-up (`make up` / `docker compose up`) works.
- [ ] Simulated robot fleet runs in Gazebo with nav + perception.
- [ ] Telemetry flows to Kafka and lands in the lakehouse; fleet analytics dashboard works.
- [ ] MLOps loop can train/register/package a perception model.
- [ ] Optimized/edge model deployed into a perception node.
- [ ] Workloads run on k3s/kind with fleet management + an OTA update path.
- [ ] Observability (metrics/logs/traces) + security/secrets + GitOps/IaC are in place.

**End-to-end**
- [ ] A robot receives a task, perceives, navigates, and reports.
- [ ] Data reaches the platform and shows on a dashboard.
- [ ] A model update propagates via the MLOps/OTA path.

**Quality**
- [ ] Unit/integration/sim tests pass in CI.
- [ ] As-built architecture + runbook + demo script are documented; a demo recording exists.

**Reflection**
- [ ] Answered the 3 reflection questions.

## Resources

**Integration references** — ROS2 Jazzy, Gazebo Harmonic, Nav2, ros2_control; Kafka + Delta/Iceberg + Postgres/Timescale (Phase 15); MLflow + ONNX + CI (Phase 18); k3s + Argo CD + Helm + OTA (Phase 16); Prometheus/Grafana/Loki/OTel + Vault + Terraform/Ansible (Phase 19).

**Build strategy** — walking-skeleton first: get a thin end-to-end path working, then thicken each subsystem; one milestone per subsystem; keep the system runnable at every step.

**Portfolio** — record a clean demo; write an architecture-as-built doc; keep the repo public. Reusable images: [../../docker/](../../docker/) · projects: [../../PROJECTS.md](../../PROJECTS.md).

## Persist outputs (repo convention)

- Full module → `docs/notes/Phase22-Capstone-Implementation.md`
- Theory → `docs/notes/phase22-theory.md` · Practical/build log → `docs/notes/phase22-practical.md`
- Fill `docs/notes/phase22-phase-notes.md` from [../../templates/phase-notes-template.md](../../templates/phase-notes-template.md)
- Full implementation → `scripts/` and [../../docker/](../../docker/) · diagrams → `assets/` and [../../diagrams/](../../diagrams/)
