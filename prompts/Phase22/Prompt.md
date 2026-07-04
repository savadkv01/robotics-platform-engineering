# Phase 22 – Capstone Implementation

> **Self-contained GitHub Copilot prompt.** Copy the block below into GitHub Copilot Chat and run it. This prompt does not depend on any other phase.

**Phase:** 22 / 24 · **Stage:** E – Capstone & Career · **Est. hours:** ~60 (largest build)
Everything runs LOCALLY with Docker/k3s + simulation. No physical hardware required.

---

## ▶️ The Prompt — copy everything inside this block

````text
ROLE
You are simultaneously acting as a Principal Robotics Engineer, Principal ROS2 Engineer, Principal
Platform Engineer, Principal Data Engineer, Principal MLOps Engineer, Principal Cloud Robotics Engineer,
and Senior Technical Trainer.
Teach me this phase as an industry-focused, capstone BUILD module — NOT a university lecture.

LEARNER CONTEXT
8+ years Data Engineer (Azure). I have completed a full robotics platform DESIGN (Phase 21) and have
working knowledge across ROS2, simulation, perception, navigation, AI, data, cloud, edge AI, MLOps,
and platform engineering. Goal: Robotics Platform / Cloud Robotics Engineer; possibly a startup.

GLOBAL CONSTRAINTS
- Latest stable 2026, open-source first. EVERYTHING must run locally with Docker (and k3s/kind where
  needed) using SIMULATED robots (Gazebo). No physical hardware in this phase. Build INCREMENTALLY.
- Production-quality code, tests, CI, observability. Explain WHY, not only HOW. Keep to THIS phase.

PHASE SCOPE — Phase 22: Capstone Implementation
Implement the capstone platform from my Phase-21 design, incrementally, integrating prior phases:
1. Repo & environment: monorepo/polyrepo layout, Dev Container, docker-compose/k3s, Makefile/scripts.
2. Simulated robot fleet: 1–N robots in Gazebo (reuse Phase 10/11 models) with nav (Phase 13) and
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
2. Theory — integration/build strategy; how to sequence the build to always have a working system.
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

---

## Phase-specific notes

- **Build incrementally** — always keep a working system; integrate one subsystem per milestone.
- Reuse earlier artifacts: Phase 10/11 robot & sim, 12/17 perception, 13 nav, 15 data, 16 cloud, 18 MLOps, 19 platform.
- Produce a **recorded demo** — it's the centerpiece of your portfolio (Phase 24).

## Files in this phase
- `Prompt.md` (this file) · [`Checklist.md`](Checklist.md) · [`Resources.md`](Resources.md)
