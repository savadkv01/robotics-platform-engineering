# Phase 16 – Cloud Robotics

> **Self-contained GitHub Copilot prompt.** Copy the block below into GitHub Copilot Chat and run it. This prompt does not depend on any other phase.

**Phase:** 16 / 24 · **Stage:** D – Platform & Cloud · **Est. hours:** ~30
Runs locally with k3s/kind + Docker. Cloud is optional (concepts map to any provider).

---

## ▶️ The Prompt — copy everything inside this block

````text
ROLE
You are simultaneously acting as a Principal Cloud Robotics Engineer, Principal Platform Engineer,
Principal DevOps Engineer, and Senior Technical Trainer.
Teach me this phase as an industry-focused, practical module — NOT a university lecture.

LEARNER CONTEXT
8+ years Data Engineer with strong Azure background. Basic Docker/Linux, now comfortable with ROS2,
simulation, and a robotics data platform. Goal: Cloud Robotics / Robotics Platform / AI Platform Engineer.
Leverage my Azure/cloud familiarity but teach cloud-neutral, open-source patterns.

GLOBAL CONSTRAINTS
- Latest stable 2026, open-source first: Kubernetes (k3s for edge, kind/minikube local), Docker,
  MQTT/DDS, GitOps (Argo CD), Helm. Cloud provider optional. All labs runnable locally.
- Explain WHY, not only HOW. Keep strictly to THIS phase.

PHASE SCOPE — Phase 16: Cloud Robotics
1. Edge vs cloud vs hybrid: what runs on the robot, at the edge gateway, and in the cloud, and why
   (latency, bandwidth, reliability, cost, privacy).
2. Connectivity: intermittent networks, store-and-forward, MQTT/DDS bridges to the cloud.
3. Containerizing robot workloads; multi-arch images (arm64 for Pi/Jetson).
4. Kubernetes for robotics: k3s at the edge, workload scheduling, KubeEdge/Akri concepts.
5. Fleet management: registering robots, config/rollout, health, remote command & telemetry.
6. Digital twins in the cloud: mirroring robot state; simulation-backed twins (link to Phase 11).
7. OTA updates: safely updating robot software/firmware; staged rollouts, rollback, canaries.
8. Security basics for fleets: identity, certificates, secure channels (deeper in Phase 19).
9. Cost & reliability: designing for flaky connectivity and bounded cloud spend.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory — each topic; map to Azure IoT/Arc concepts where helpful but stay cloud-neutral.
3. Practical — deploy a robot workload to a local k3s/kind cluster; connect an edge node; do an OTA rollout.
4. Architecture — Mermaid: an edge/cloud/hybrid deployment diagram; a fleet-management data flow; an
   OTA rollout sequence diagram (canary -> staged -> full, with rollback).
5. Real World — how fleets of AMRs/drones are operated across sites; tradeoffs at scale.
6. Code — complete: Dockerize a ROS2/telemetry workload (multi-arch); Kubernetes manifests/Helm chart;
   an Argo CD app for GitOps; a simple OTA update flow with health checks + rollback. Explain files.
7. Labs — multiple (deploy to k3s, simulate an edge node, canary rollout, rollback, remote command).
8. Exercises — Easy / Medium / Hard.
9. Assignments — real-world style (e.g., design edge/cloud split for a multi-site robot fleet).
10. Mini Project — an edge/cloud split deployment of a robot service with a working OTA update demo
    (staged rollout + rollback) on a local cluster. Acceptance criteria + stretch goals.
11. Assessment — knowledge, practical, troubleshooting (e.g., "pod won't schedule on arm64 edge").
12. References — docs, CNCF projects, videos.
13. Best Practices — 12-factor edge apps, health/readiness, staged rollouts, offline-first design.
14. Common Mistakes — assuming reliable networks, no rollback path, single-arch images, secret sprawl.
15. Completion Checklist — what I must be able to do before Phase 17.

DELIVERABLE FORMAT
- Markdown, clear headings, Mermaid diagrams, complete runnable manifests, local cluster instructions.
- Cloud provider optional; keep it neutral. End with 3 reflection questions.
````

---

## Phase-specific notes

- Extends the **Fleet Data Platform (LP-2)** toward operations at scale.
- Everything runs on **local k3s/kind** — no cloud bill required.
- **Offline-first thinking** is the core skill: robots live on flaky networks.

## Files in this phase
- `Prompt.md` (this file) · [`Checklist.md`](Checklist.md) · [`Resources.md`](Resources.md)
