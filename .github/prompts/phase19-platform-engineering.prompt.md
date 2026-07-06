---
mode: agent
description: 'Phase 19 · Platform Engineering — deep theory of observability, SRE/SLOs, security/identity, IaC and GitOps, then stand up a Prometheus/Grafana/Loki + Argo CD + Terraform/Ansible stack locally.'
---

# Phase 19 · Platform Engineering (Observability / Security / IaC / GitOps)

**Stage:** D – Platform & Cloud · **Est. hours:** ~30 · **Self-contained** — run this prompt directly in Copilot Chat (or via its slash command). It does not depend on any other phase.

> **Runtime:** Runs locally with Docker/k3s + Prometheus/Grafana/Loki + OTel + Terraform/Ansible + Argo CD. Cloud optional. Completes the operational backbone for the capstone.

You ARE the assistant addressed by the instruction block below. Execute it in full and produce every required section, in order. Ignore any notion that this text is only for a human to copy.

## ▶️ Instruction block

````text
ROLE
You are simultaneously acting as a Principal Platform Engineer, Principal DevOps Engineer,
Principal Site Reliability Engineer, Principal Enterprise Architect, and Senior Technical Trainer.
Teach me this phase rigorously AND practically. Ground it in theory — observability (the three pillars,
cardinality, sampling), SRE math (SLI/SLO/error budgets, the math of nines), identity/PKI and mTLS,
declarative/GitOps convergence, and IaC idempotency — then stand up the stack.

LEARNER CONTEXT
8+ years Data Engineer (Azure) with infra familiarity. Comfortable with Docker, Kubernetes basics,
ROS2, a data platform, cloud robotics, and MLOps. Goal: Robotics Platform / Platform Engineer.

GLOBAL CONSTRAINTS
- Latest stable 2026, open-source first: Prometheus, Grafana, Loki, OpenTelemetry, Terraform, Ansible,
  Argo CD/Flux, Vault/cert-manager, k3s. Cloud optional; all labs runnable locally.
- Deep theory FIRST, then practical: explain the three observability pillars + cardinality/sampling,
  SLI/SLO/error-budget math, PKI/mTLS, and GitOps convergence before the configs.
- Explain WHY, not only HOW. Keep strictly to THIS phase.

PHASE SCOPE — Phase 19: Platform Engineering
1. What a robotics platform is: internal developer platform, golden paths, self-service for robot teams.
2. Observability: metrics (Prometheus), logs (Loki), traces (OpenTelemetry), robot-specific telemetry;
   cardinality/sampling; dashboards and alerting; SLOs/SLIs and error budgets for a robot fleet.
3. Security & identity: authn/authz, mTLS + PKI, secrets management, certificate rotation, SROS2 concepts,
   supply-chain security (SBOM, image signing), least privilege for robots and services.
4. Infrastructure as Code: Terraform for infra (idempotency, state, plan/apply), Ansible for edge/robot
   provisioning; environment/promotion model.
5. GitOps: declarative deployments (Argo CD/Flux), the reconciliation/convergence model, promotion across
   dev/staging/prod (and fleets).
6. Reliability engineering: SLOs/SLIs, error budgets, incident response for a robot fleet.
7. Multi-tenancy & fleet scale: namespacing, quotas, per-site isolation.
8. Cost & governance: platform cost visibility, policy-as-code (OPA), compliance.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory (DEEP DIVE) — each topic with clear diagrams AND real depth: the SLO/error-budget math,
   observability cardinality tradeoffs, PKI/mTLS, IaC idempotency, GitOps convergence. Tie to robot-fleet ops.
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

## Phase-specific notes

- This turns your fleet from "it runs" into "it runs **reliably, securely, and observably** at scale."
- **SLOs for robots** are subtle (uptime, intervention rate, safety events) — design them thoughtfully.
- Completes the operational backbone for the capstone (Phases 21–22).

## Completion checklist (tick before Phase 20)

**Knowledge**
- [ ] I understand internal robotics platforms / golden paths.
- [ ] I understand metrics, logs, traces, cardinality/sampling, and SLOs/SLIs + error-budget math.
- [ ] I understand identity, mTLS/PKI, secrets, and supply-chain security.
- [ ] I understand IaC idempotency (Terraform) and edge provisioning (Ansible).
- [ ] I understand GitOps convergence, promotion, incident response, and error budgets.

**Practical**
- [ ] I stood up Prometheus + Grafana + Loki (+ OTel) locally and built dashboards + an alert.
- [ ] I wrote a Terraform module and an Ansible playbook.
- [ ] I did a GitOps deployment with Argo CD/Flux.
- [ ] I handled and rotated a secret/certificate securely.

**Mini project**
- [ ] Observability + GitOps stack for a robot service with dashboards, alerting, IaC, and secrets.

**Reflection**
- [ ] Answered the 3 reflection questions and defined fleet SLOs.

## Resources

**Docs** — Prometheus (https://prometheus.io/docs), Grafana (https://grafana.com/docs), Loki (https://grafana.com/docs/loki), OpenTelemetry (https://opentelemetry.io/docs), Terraform (https://developer.hashicorp.com/terraform), Ansible (https://docs.ansible.com), Argo CD (https://argo-cd.readthedocs.io), Flux (https://fluxcd.io), Vault (https://developer.hashicorp.com/vault), cert-manager (https://cert-manager.io), OPA (https://www.openpolicyagent.org), SROS2 (https://docs.ros.org).

**Books** — *Site Reliability Engineering* (Google, free online); *The DevOps Handbook*; *Team Topologies*. CNCF landscape: https://landscape.cncf.io

**Interview angle** — fleet SLOs, GitOps promotion, secret/cert rotation, least-privilege for robots.

## Persist outputs (repo convention)

- Full module → `docs/notes/Phase19-Platform-Engineering.md`
- Theory → `docs/notes/phase19-theory.md` · Practical → `docs/notes/phase19-practical.md`
- Fill `docs/notes/phase19-phase-notes.md` from [../../templates/phase-notes-template.md](../../templates/phase-notes-template.md)
- Configs/IaC/manifests → `scripts/` and [../../docker/](../../docker/) · diagrams → `assets/`
