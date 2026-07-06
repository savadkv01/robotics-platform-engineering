---
mode: agent
description: 'Phase 21 · Capstone Design — deep theory of architecture process (C4, ADRs, quality attributes, threat modeling), then produce a complete, buildable design document + ADRs for your chosen vertical.'
---

# Phase 21 · Capstone Design

**Stage:** E – Capstone & Career · **Est. hours:** ~25 · **Self-contained** — run this prompt directly in Copilot Chat (or via its slash command). It does not depend on any other phase.

> **Runtime:** Design-only. Output is a full design document + ADRs that Phase 22 implements locally with Docker + simulation.

You ARE the assistant addressed by the instruction block below. Execute it in full and produce every required section, in order. Ignore any notion that this text is only for a human to copy.

## ▶️ Instruction block

````text
ROLE
You are simultaneously acting as a Principal Enterprise Architect, Principal Robotics Engineer,
Principal Platform Engineer, Principal MLOps Engineer, Technical Program Manager, and Senior Trainer.
Teach me this phase rigorously AND practically as a capstone DESIGN module. Ground it in real
architecture theory — the architecture process, C4, ADRs, quality-attribute tradeoffs, threat modeling,
and de-risking — then produce the actual design.

LEARNER CONTEXT
8+ years Data Engineer (Azure). I have now studied ROS2, simulation, perception, navigation, AI,
robotics data engineering, cloud robotics, edge AI, MLOps, platform engineering, and enterprise
architecture. Goal: Robotics Platform / Cloud Robotics / Enterprise Architect; possibly a startup.

GLOBAL CONSTRAINTS
- Latest stable 2026, open-source first. Everything must be implementable LOCALLY with Docker in
  Phase 22 (simulation-based robots). Enterprise-focused.
- Deep theory FIRST, then practical: genuinely teach the architecture/decision process before applying it.
- Explain WHY, tradeoffs, cost. Keep strictly to THIS phase.

PHASE SCOPE — Phase 21: Capstone Design
Design ONE end-to-end Enterprise Robotics Platform for a vertical I choose (e.g., warehouse AMR fleet).
Produce a complete design covering:
1. Problem statement, business use cases, personas, and success metrics/KPIs.
2. Scope & non-goals; assumptions & constraints (must run locally in sim for the build phase).
3. Requirements: functional + non-functional (quality attributes: safety, reliability, latency, cost).
4. High-level architecture: robots (sim) -> edge -> data platform -> AI/MLOps -> cloud/fleet ->
   observability/security. Reuse everything from earlier phases.
5. Technology selection with justification and alternatives (open-source first).
6. Data architecture (Phase 15) and ML/MLOps loop (Phase 18); model list.
7. Interfaces & APIs; message/topic contracts; integration points with enterprise systems.
8. Security, safety, compliance, and failure-mode/risk analysis.
9. Cost model, capacity plan, and an upgrade/hardware path (Pi -> Jetson, add LiDAR/depth).
10. Delivery plan: milestones, work breakdown, and how Phase 22 will implement it incrementally.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory (DEEP DIVE) — how to run a real capstone design: the architecture process, decision records,
   quality-attribute tradeoffs, threat modeling (STRIDE), and design reviews — with real depth.
3. Practical — produce the actual design document section by section for MY chosen vertical.
4. Architecture — full Mermaid set: context (C4-L1), container (C4-L2), component (C4-L3) for a key
   service, deployment, data-flow, and 2+ sequence diagrams for core missions; plus a security view.
5. Real World — how such platforms are staffed, phased, and de-risked in industry.
6. Code/Artifacts — the design doc scaffold, a filled ADR set (>=5 ADRs), an interface/contract spec,
   a risk register, and a cost model spreadsheet outline. Explain each artifact.
7. Labs — multiple (write ADRs, do a design review, threat-model the platform, size the fleet).
8. Exercises — Easy / Medium / Hard.
9. Assignments — real-world style (e.g., present the design to a mock exec panel; handle pushback).
10. Mini Project — the COMPLETE capstone design document + ADRs + diagrams + cost model + delivery
    plan, ready to implement in Phase 22. Acceptance criteria + stretch goals.
11. Assessment — design-review questions, tradeoff defenses, troubleshooting of the design.
12. References — architecture books, standards, case studies, videos.
13. Best Practices — C4, ADRs, quality attributes, threat modeling, incremental delivery.
14. Common Mistakes — big-bang scope, no non-goals, ignoring safety/cost, undocumented decisions.
15. Completion Checklist — what I must have before starting Phase 22 implementation.

DELIVERABLE FORMAT
- Markdown, clear headings, complete Mermaid diagram set, ADRs, risk register, cost model.
- Ensure the design is buildable locally with Docker + simulation. End with 3 reflection questions.
````

## Phase-specific notes

- Choose the **vertical from Phase 20** and design for **local, simulation-based implementation** in Phase 22.
- Store the design in [../../docs/](../../docs/) and ADRs using [../../templates/adr-template.md](../../templates/adr-template.md).
- This is the **LP-3 Enterprise Capstone** design; Phase 22 builds it, Phase 23 puts part on hardware.

## Completion checklist (tick before Phase 22)

**Design completeness**
- [ ] Problem statement, use cases, personas, and KPIs are documented.
- [ ] Scope, non-goals, assumptions, and constraints are explicit.
- [ ] Functional and non-functional requirements (quality attributes) are captured.
- [ ] Full C4 diagram set (context/container/component), deployment, data-flow, and sequences exist.
- [ ] Technology selections are justified with alternatives.
- [ ] Data architecture and MLOps loop are designed; models are listed.
- [ ] Interfaces/API/topic contracts are specified.
- [ ] Security, safety, compliance, and a risk register are done.
- [ ] Cost model, capacity plan, and hardware upgrade path exist.
- [ ] Delivery plan with milestones maps to Phase 22 increments.

**Artifacts**
- [ ] Design document saved to `docs/`.
- [ ] At least 5 ADRs written and diagrams saved to `diagrams/`.

**Reflection**
- [ ] I can defend every major tradeoff in a design review; answered the 3 reflection questions.

## Resources

**Design method** — C4 model (https://c4model.com), ADRs (https://adr.github.io; template [../../templates/adr-template.md](../../templates/adr-template.md)), arc42 (https://arc42.org), threat modeling: STRIDE / OWASP Threat Dragon.

**Books** — *Fundamentals of Software Architecture* — Richards & Ford; *The Software Architect Elevator* — Hohpe; *Designing Data-Intensive Applications* — Kleppmann.

**Reuse** — Phase 15 (data), 16 (cloud), 18 (MLOps), 19 (platform), 20 (enterprise arch). **Interview angle** — present a design, justify tradeoffs, threat-model it, give a phased delivery plan.

## Persist outputs (repo convention)

- Full module + design doc → `docs/notes/Phase21-Capstone-Design.md` and [../../docs/](../../docs/)
- Theory → `docs/notes/phase21-theory.md` · Practical → `docs/notes/phase21-practical.md`
- Fill `docs/notes/phase21-phase-notes.md` from [../../templates/phase-notes-template.md](../../templates/phase-notes-template.md)
- ADRs → [../../templates/adr-template.md](../../templates/adr-template.md) · diagrams → [../../diagrams/](../../diagrams/)
