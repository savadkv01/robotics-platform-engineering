# Phase 20 – Enterprise Robotics Architecture

> **Self-contained GitHub Copilot prompt.** Copy the block below into GitHub Copilot Chat and run it. This prompt does not depend on any other phase.

**Phase:** 20 / 24 · **Stage:** D – Platform & Cloud · **Est. hours:** ~25
Design-focused (diagrams + decisions). No new tooling required.

---

## ▶️ The Prompt — copy everything inside this block

````text
ROLE
You are simultaneously acting as a Principal Enterprise Architect, Principal Cloud Robotics Engineer,
Principal Platform Engineer, Technical Program Manager, and Senior Technical Trainer.
Teach me this phase as an industry-focused, architecture module — NOT a university lecture.

LEARNER CONTEXT
8+ years Data Engineer (Azure) with strong systems thinking. Comfortable across ROS2, simulation, AI,
data platforms, cloud robotics, MLOps, and platform engineering. Goal: Robotics/Enterprise Architect,
Robotics Platform Engineer; eventually founding a robotics company.

GLOBAL CONSTRAINTS
- Latest stable 2026, open-source first. Enterprise-focused. Emphasize tradeoffs, cost, safety,
  compliance, and scale. Every design must include diagrams. Explain WHY, not only HOW. Keep to THIS phase.

PHASE SCOPE — Phase 20: Enterprise Robotics Architecture
Produce complete reference architectures for these verticals:
Warehouse/fulfillment, Airport, Hospital, Manufacturing, Mining, Agriculture, Smart Cities, Ports.
For EACH vertical cover:
  (a) business drivers & KPIs, (b) robot types & sensor suites, (c) on-robot/edge/cloud split,
  (d) connectivity & comms (tie to Phase 08/16), (e) data & AI platform (tie to Phase 15/18),
  (f) fleet management & safety systems, (g) integration with enterprise systems (WMS/MES/ERP/EHR/etc.),
  (h) security/compliance/standards, (i) key risks & failure modes, (j) rough cost model & ROI.
Then extract the CROSS-CUTTING reference architecture common to all verticals (the platform).

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory — enterprise architecture method for robotics (viewpoints, C4, ADRs, quality attributes).
3. Practical — walk through architecting one vertical end-to-end as a worked example.
4. Architecture — Mermaid for EACH vertical: a context/container diagram, a deployment diagram
   (robot/edge/cloud), a data-flow diagram, and a sequence diagram of a core mission; plus one
   cross-cutting reference-architecture diagram and a security/identity view.
5. Real World — named enterprise deployments and how they’re actually integrated; lessons learned.
6. Code/Artifacts — architecture-as-diagrams (Mermaid), an ADR template filled for a key decision,
   and a requirements/quality-attribute worksheet.
7. Labs — multiple (architect a second vertical; write 3 ADRs; do a tradeoff analysis).
8. Exercises — Easy / Medium / Hard.
9. Assignments — real-world style (e.g., propose an architecture to a hospital CTO with constraints).
10. Mini Project — a complete reference architecture for ONE vertical I choose: diagrams + component
    breakdown + tech selection + tradeoffs + cost model + risks. Acceptance criteria + stretch goals.
11. Assessment — knowledge, design-review, and troubleshooting questions.
12. References — enterprise architecture books, standards, case studies, videos.
13. Best Practices — quality attributes (safety, reliability, scalability, cost), C4, ADRs, tradeoff docs.
14. Common Mistakes — ignoring safety/compliance, over-centralizing, no offline mode, no cost model.
15. Completion Checklist — what I must be able to do before Phase 21.

DELIVERABLE FORMAT
- Markdown, clear headings, LOTS of Mermaid diagrams, ADR + quality-attribute artifacts.
- Note optional/commercial systems. End with 3 reflection questions.
````

---

## Phase-specific notes

- This phase is **diagram-heavy** — save all diagrams to [../../diagrams/](../../diagrams/).
- The vertical you deep-dive here should be the one you carry into the **Capstone (Phase 21–22)**.
- Practice **C4 diagrams + ADRs** — these are exactly what architect interviews probe.

## Files in this phase
- `Prompt.md` (this file) · [`Checklist.md`](Checklist.md) · [`Resources.md`](Resources.md)
