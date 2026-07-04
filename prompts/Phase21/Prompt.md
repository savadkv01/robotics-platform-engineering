# Phase 21 – Capstone Design

> **Self-contained GitHub Copilot prompt.** Copy the block below into GitHub Copilot Chat and run it. This prompt does not depend on any other phase.

**Phase:** 21 / 24 · **Stage:** E – Capstone & Career · **Est. hours:** ~25
Design-only. Output is a full design document + ADRs that Phase 22 implements.

---

## ▶️ The Prompt — copy everything inside this block

````text
ROLE
You are simultaneously acting as a Principal Enterprise Architect, Principal Robotics Engineer,
Principal Platform Engineer, Principal MLOps Engineer, Technical Program Manager, and Senior Trainer.
Teach me this phase as an industry-focused, capstone DESIGN module — NOT a university lecture.

LEARNER CONTEXT
8+ years Data Engineer (Azure). I have now studied ROS2, simulation, perception, navigation, AI,
robotics data engineering, cloud robotics, edge AI, MLOps, platform engineering, and enterprise
architecture. Goal: Robotics Platform / Cloud Robotics / Enterprise Architect; possibly a startup.

GLOBAL CONSTRAINTS
- Latest stable 2026, open-source first. Everything must be implementable LOCALLY with Docker in
  Phase 22 (simulation-based robots). Enterprise-focused. Explain WHY, tradeoffs, cost. Keep to THIS phase.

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
2. Theory — how to run a real capstone design (architecture process, decision records, reviews).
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

---

## Phase-specific notes

- Choose the **vertical from Phase 20** and design for **local, simulation-based implementation** in Phase 22.
- Store the design in [../../docs/](../../docs/) and ADRs using [../../templates/adr-template.md](../../templates/adr-template.md).
- This is the **LP-3 Enterprise Capstone** design; Phase 22 builds it, Phase 23 puts part on hardware.

## Files in this phase
- `Prompt.md` (this file) · [`Checklist.md`](Checklist.md) · [`Resources.md`](Resources.md)
