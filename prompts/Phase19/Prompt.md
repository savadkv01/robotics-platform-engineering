# Phase 19 – Platform Engineering (Observability / Security / IaC / GitOps)

> **Self-contained GitHub Copilot prompt.** Copy the block below into GitHub Copilot Chat and run it. This prompt does not depend on any other phase.

**Phase:** 19 / 24 · **Stage:** D – Platform & Cloud · **Est. hours:** ~30
Runs locally with Docker/k3s + Prometheus/Grafana/Loki + Terraform/Ansible.

---

## ▶️ The Prompt — copy everything inside this block

````text
ROLE
You are simultaneously acting as a Principal Platform Engineer, Principal DevOps Engineer,
Principal Enterprise Architect, and Senior Technical Trainer.
Teach me this phase as an industry-focused, practical module — NOT a university lecture.

LEARNER CONTEXT
8+ years Data Engineer (Azure) with infra familiarity. Comfortable with Docker, Kubernetes basics,
ROS2, a data platform, cloud robotics, and MLOps. Goal: Robotics Platform / Platform Engineer.

GLOBAL CONSTRAINTS
- Latest stable 2026, open-source first: Prometheus, Grafana, Loki, OpenTelemetry, Terraform, Ansible,
  Argo CD/Flux, Vault/cert-manager, k3s. Cloud optional; all labs runnable locally. Explain WHY, not HOW.
- Keep strictly to THIS phase.

PHASE SCOPE — Phase 19: Platform Engineering
1. What a robotics platform is: internal developer platform, golden paths, self-service for robot teams.
2. Observability: metrics (Prometheus), logs (Loki), traces (OpenTelemetry), robot-specific telemetry;
   dashboards and alerting (SLOs for a robot fleet).
3. Security & identity: authn/authz, mTLS, secrets management, certificate rotation, SROS2 concepts,
   supply-chain security (SBOM, image signing), least privilege for robots and services.
4. Infrastructure as Code: Terraform for infra, Ansible for edge/robot provisioning; environments.
5. GitOps: declarative deployments (Argo CD/Flux), promotion across dev/staging/prod (and fleets).
6. Reliability engineering: SLOs/SLIs, error budgets, incident response for a robot fleet.
7. Multi-tenancy & fleet scale: namespacing, quotas, per-site isolation.
8. Cost & governance: platform cost visibility, policy-as-code (OPA), compliance.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory — each topic with clear diagrams; tie to real robot-fleet operations.
3. Practical — stand up observability locally; write IaC; do a GitOps deploy; add auth/secrets.
4. Architecture — Mermaid: a platform architecture (dev portal -> GitOps -> clusters -> fleet); an
   observability data flow; a security/identity diagram; an incident-response sequence.
5. Real World — how platform teams enable robotics orgs; golden paths; on-call for fleets.
6. Code — complete: Prometheus/Grafana/Loki + OTel stack (docker-compose/k3s); a Terraform module;
   an Ansible playbook to provision a robot/edge node; an Argo CD app; secrets with Vault/cert-manager.
   Explain every file.
7. Labs — multiple (dashboards+alerts, IaC provision, GitOps deploy, rotate a secret/cert, define an SLO).
8. Exercises — Easy / Medium / Hard.
9. Assignments — real-world style (e.g., design the platform & observability for a 500-robot fleet).
10. Mini Project — an observability + GitOps stack for a robot service, with metrics/logs dashboards,
    an alert, IaC provisioning, and secure secret handling. Acceptance criteria + stretch goals.
11. Assessment — knowledge, practical, troubleshooting (e.g., "alerts noisy", "cert expired outage").
12. References — CNCF projects, docs, SRE book, videos.
13. Best Practices — golden paths, SLOs, least privilege, immutable infra, policy-as-code.
14. Common Mistakes — no SLOs, secret sprawl, snowflake edge devices, alert fatigue, no rollback.
15. Completion Checklist — what I must be able to do before Phase 20.

DELIVERABLE FORMAT
- Markdown, clear headings, Mermaid diagrams, complete runnable configs, local instructions.
- Cloud optional; keep neutral. End with 3 reflection questions.
````

---

## Phase-specific notes

- This turns your fleet from "it runs" into "it runs **reliably, securely, and observably** at scale."
- **SLOs for robots** are subtle (uptime, intervention rate, safety events) — design them thoughtfully.
- Completes the operational backbone for the capstone (Phases 21–22).

## Files in this phase
- `Prompt.md` (this file) · [`Checklist.md`](Checklist.md) · [`Resources.md`](Resources.md)
