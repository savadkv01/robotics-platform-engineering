---
mode: agent
description: 'Phase 16 · Cloud Robotics — deep theory of edge/cloud distributed systems, Kubernetes, and OTA, then deploy a robot workload with a safe OTA rollout on local k3s. Docker-first, cloud optional.'
---

# Phase 16 · Cloud Robotics

**Stage:** D – Platform & Cloud · **Est. hours:** ~30 · **Self-contained** — run this prompt directly in Copilot Chat (or via its slash command). It does not depend on any other phase.

> **Runtime:** Runs locally with k3s/kind + Docker. Cloud is optional (concepts map to any provider). Extends the Fleet Data Platform (LP-2).

You ARE the assistant addressed by the instruction block below. Execute it in full and produce every required section, in order. Ignore any notion that this text is only for a human to copy.

## ▶️ Instruction block

````text
ROLE
You are simultaneously acting as a Principal Cloud Robotics Engineer, Principal Platform Engineer,
Principal DevOps Engineer, and Senior Technical Trainer.
Teach me this phase rigorously AND practically. Ground it in distributed-systems theory — the
CAP/PACELC tradeoffs, partition tolerance on flaky networks, consensus/scheduling in Kubernetes, and
safe-rollout theory — then deploy real workloads and an OTA update on a local cluster.

LEARNER CONTEXT
8+ years Data Engineer with strong Azure background. Basic Docker/Linux, now comfortable with ROS2,
simulation, and a robotics data platform. Goal: Cloud Robotics / Robotics Platform / AI Platform Engineer.
Leverage my Azure/cloud familiarity but teach cloud-neutral, open-source patterns.

GLOBAL CONSTRAINTS
- Latest stable 2026, open-source first: Kubernetes (k3s for edge, kind/minikube local), Docker,
  MQTT/DDS, GitOps (Argo CD), Helm. Cloud provider optional. All labs runnable locally.
- Deep theory FIRST, then practical: explain CAP/PACELC, why offline-first is forced on robots, how
  the K8s scheduler/controllers work, and canary/rollback theory before the labs.
- Explain WHY, not only HOW. Keep strictly to THIS phase.

PHASE SCOPE — Phase 16: Cloud Robotics
1. Edge vs cloud vs hybrid: what runs on the robot, at the edge gateway, and in the cloud, and why
   (latency, bandwidth, reliability, cost, privacy) — with the distributed-systems tradeoffs.
2. Connectivity: intermittent networks, store-and-forward, MQTT/DDS bridges to the cloud.
3. Containerizing robot workloads; multi-arch images (arm64 for Pi/Jetson).
4. Kubernetes for robotics: k3s at the edge, the scheduler/controller model, KubeEdge/Akri concepts.
5. Fleet management: registering robots, config/rollout, health, remote command & telemetry.
6. Digital twins in the cloud: mirroring robot state; simulation-backed twins (link to Phase 11).
7. OTA updates: safely updating robot software/firmware; staged rollouts, rollback, canaries — the theory.
8. Security basics for fleets: identity, certificates, secure channels (deeper in Phase 19).
9. Cost & reliability: designing for flaky connectivity and bounded cloud spend.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory (DEEP DIVE) — each topic with the underlying distributed-systems reasoning; map to Azure
   IoT/Arc concepts where helpful but stay cloud-neutral. Genuinely explain CAP/PACELC and rollout safety.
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

## Phase-specific notes

- Extends the **Fleet Data Platform (LP-2)** toward operations at scale.
- Everything runs on **local k3s/kind** — no cloud bill required.
- **Offline-first thinking** is the core skill: robots live on flaky networks.

## Completion checklist (tick before Phase 17)

**Knowledge**
- [ ] I can decide what runs on-robot vs edge vs cloud and justify it with the CAP/PACELC tradeoffs.
- [ ] I understand store-and-forward and MQTT/DDS-to-cloud bridging.
- [ ] I understand k3s at the edge, the scheduler/controller model, and multi-arch (arm64) images.
- [ ] I understand fleet management (registration, config, health, telemetry).
- [ ] I understand OTA updates with staged rollout and rollback.

**Practical**
- [ ] I deployed a robot workload to a local k3s/kind cluster and built a multi-arch image.
- [ ] I set up GitOps with Argo CD.
- [ ] I performed a canary rollout and a rollback.

**Mini project**
- [ ] Edge/cloud split deployment with a working OTA update + rollback demo.

**Reflection**
- [ ] Answered the 3 reflection questions and logged offline-first design notes.

## Resources

**Docs** — Kubernetes (https://kubernetes.io/docs), k3s (https://docs.k3s.io), KubeEdge (https://kubeedge.io), Akri (https://docs.akri.sh), Argo CD (https://argo-cd.readthedocs.io), Helm (https://helm.sh/docs).

**Robotics fleet** — MQTT + Kubernetes patterns, Foxglove for remote viz, Azure IoT / AWS IoT Greengrass (optional mapping).

**Video** — CNCF/KubeCon edge talks; k3s tutorials. **Interview angle** — edge/cloud split decisions, OTA safety (canary/rollback), offline-first design. Ties to LP-2 in [../../PROJECTS.md](../../PROJECTS.md).

## Persist outputs (repo convention)

- Full module → `docs/notes/Phase16-Cloud-Robotics.md`
- Theory → `docs/notes/phase16-theory.md` · Practical → `docs/notes/phase16-practical.md`
- Fill `docs/notes/phase16-phase-notes.md` from [../../templates/phase-notes-template.md](../../templates/phase-notes-template.md)
- Manifests/Helm/code → `scripts/` · diagrams → `assets/`
