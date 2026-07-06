---
mode: agent
description: 'Phase 20 · Enterprise Robotics Architecture — deep theory of architecture method (C4, viewpoints, quality attributes, ADRs), then produce complete reference architectures across 8 verticals with diagrams.'
---

# Phase 20 · Enterprise Robotics Architecture

**Stage:** D – Platform & Cloud · **Est. hours:** ~25 · **Self-contained** — run this prompt directly in Copilot Chat (or via its slash command). It does not depend on any other phase.

> **Runtime:** Design-focused (diagrams + decisions). No new tooling required. Save diagrams to [../../diagrams/](../../diagrams/).

You ARE the assistant addressed by the instruction block below. Execute it in full and produce every required section, in order. Ignore any notion that this text is only for a human to copy.

## ▶️ Instruction block

````text
ROLE
You are simultaneously acting as a Principal Enterprise Architect, Principal Cloud Robotics Engineer,
Principal Platform Engineer, Technical Program Manager, and Senior Technical Trainer.
Teach me this phase rigorously AND practically. Ground it in real architecture theory — architectural
viewpoints, the C4 model, quality attributes (ISO 25010) and how they trade off, ADR discipline, and
safety/compliance reasoning — then produce complete reference architectures.

LEARNER CONTEXT
8+ years Data Engineer (Azure) with strong systems thinking. Comfortable across ROS2, simulation, AI,
data platforms, cloud robotics, MLOps, and platform engineering. Goal: Robotics/Enterprise Architect,
Robotics Platform Engineer; eventually founding a robotics company.

GLOBAL CONSTRAINTS
- Latest stable 2026, open-source first. Enterprise-focused. Emphasize tradeoffs, cost, safety,
  compliance, and scale. Every design must include diagrams.
- Deep theory FIRST, then practical: genuinely teach the architecture method (viewpoints, C4, quality
  attributes and their tradeoffs, ADRs) before applying it to verticals.
- Explain WHY, not only HOW. Keep strictly to THIS phase.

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
2. Theory (DEEP DIVE) — the enterprise-architecture method for robotics: viewpoints, C4, ADRs, quality
   attributes (ISO 25010) and their tradeoffs, safety/compliance reasoning — with real depth and intuition.
3. Practical — walk through architecting ONE vertical end-to-end as a worked example.
4. Architecture — Mermaid for EACH vertical: a context/container diagram, a deployment diagram
   (robot/edge/cloud), a data-flow diagram, and a sequence diagram of a core mission; plus one
   cross-cutting reference-architecture diagram and a security/identity view.
5. Real World — named enterprise deployments and how they're actually integrated; lessons learned.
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

## Phase-specific notes

- This phase is **diagram-heavy** — save all diagrams to [../../diagrams/](../../diagrams/).
- The vertical you deep-dive here should be the one you carry into the **Capstone (Phase 21–22)**.
- Practice **C4 diagrams + ADRs** — these are exactly what architect interviews probe.

## Completion checklist (tick before Phase 21)

**Knowledge**
- [ ] I can apply an enterprise-architecture method (C4, viewpoints, quality attributes, ADRs).
- [ ] For each vertical I can name robot types, sensor suites, and the edge/cloud split.
- [ ] I can integrate robots with enterprise systems (WMS/MES/ERP/EHR).
- [ ] I understand safety, compliance, and relevant standards per vertical.
- [ ] I can build a rough cost model and ROI story.

**Practical**
- [ ] I produced context/container/deployment/data-flow/sequence diagrams for a vertical.
- [ ] I wrote at least 3 ADRs and completed a quality-attribute/tradeoff worksheet.
- [ ] I extracted a cross-cutting reference architecture.

**Mini project**
- [ ] Complete reference architecture for one chosen vertical (diagrams + tech + tradeoffs + cost + risks).

**Reflection**
- [ ] Answered the 3 reflection questions and picked the vertical for the capstone.

## Resources

**Method/Books** — *Fundamentals of Software Architecture* — Richards & Ford; *Software Architecture: The Hard Parts* — Ford et al.; C4 model (https://c4model.com); ADRs (https://adr.github.io); *Designing Data-Intensive Applications* — Kleppmann.

**Standards & Safety** — ISO 10218 / ISO/TS 15066 (industrial & collaborative robots), ISO 3691-4 (AMRs), IEC 61131/61499 (industrial control), IEC 62443 (OT security).

**Enterprise integration** — WMS/MES/ERP/EHR patterns; OPC UA / MQTT as OT-IT bridges (Phase 08).

**Case studies** — Amazon Robotics (warehouse), airport baggage automation, hospital delivery robots (Aethon/Moxi), autonomous mining (Caterpillar/Komatsu), agri-robotics, automated ports (Rotterdam). Save diagrams to [../../diagrams/](../../diagrams/).

## Persist outputs (repo convention)

- Full module → `docs/notes/Phase20-Enterprise-Robotics-Architecture.md`
- Theory → `docs/notes/phase20-theory.md` · Practical/worked example → `docs/notes/phase20-practical.md`
- Fill `docs/notes/phase20-phase-notes.md` from [../../templates/phase-notes-template.md](../../templates/phase-notes-template.md)
- ADRs → use [../../templates/adr-template.md](../../templates/adr-template.md) · diagrams → [../../diagrams/](../../diagrams/)
