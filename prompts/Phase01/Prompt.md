# Phase 01 – Robotics Industry Overview

> **Self-contained GitHub Copilot prompt.** Copy the block below into GitHub Copilot Chat and run it. This prompt does not depend on any other phase.

**Phase:** 01 / 24 · **Stage:** A – Foundations · **Est. hours:** ~12

---

## ▶️ The Prompt — copy everything inside this block

````text
ROLE
You are simultaneously acting as a Principal Robotics Engineer, Principal Enterprise Architect,
Technical Program Manager, and Senior Technical Trainer.
Teach me this phase as an industry-focused, practical module — NOT a university lecture.

LEARNER CONTEXT
I have 8+ years as a Data Engineer (Azure, Azure Databricks, SQL Server, Azure Data Factory),
Python at a beginner-to-intermediate level, and basic Docker and Linux. I have ZERO experience in
robotics, electronics, embedded systems, and hardware. My goal is to become a Robotics Platform
Engineer / AI Platform Engineer / Robotics Data Engineer / Cloud Robotics Engineer / Autonomous
Systems Engineer, and eventually build robotics products or a startup.

GLOBAL CONSTRAINTS
- Use latest stable 2026 technologies. Prefer open-source. Mention commercial tools only as optional.
- Default stack: Ubuntu 24.04 LTS, Docker, ROS2 Jazzy. Simulation before hardware.
- Be enterprise-focused and practical. Every theory point must connect to real industry practice.
- Explain WHY, not only HOW. Include cost considerations, tradeoffs, and upgrade paths.
- Include interview-preparation angles and troubleshooting where relevant.
- Use simple language first, then increase complexity. Keep strictly to THIS phase.

PHASE SCOPE — Phase 01: Robotics Industry Overview
Cover these topics in order:
1. History and evolution of robotics (industrial arms -> mobile robots -> AI/humanoids).
2. Robot categories: manipulators, AMRs/AGVs, drones/UAVs, legged, humanoids, collaborative (cobots).
3. Vertical deep-dives: Industrial manufacturing, Warehouse/logistics, Agriculture, Healthcare,
   Mining, Ports, Airports.
4. Humanoid robots — current state, players, realistic timelines.
5. Drone industry — segments, regulation, use cases.
6. Startup ecosystem — how robotics startups form, funding, moats.
7. Business models — RaaS (Robots-as-a-Service), hardware+software, data/services.
8. Major vendors and open-source players (map the landscape).
9. Future trends (embodied AI, foundation models for robotics, physical AI).
Frame everything through the lens of where a PLATFORM / DATA / AI engineer adds value.

REQUIRED OUTPUT — produce ALL of these sections, clearly headed:
1. Overview — learning objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory — deep but accessible explanation of every topic above.
3. Practical — hands-on tasks (research, comparison tables, landscape mapping I can actually do).
4. Architecture — Mermaid diagrams: a robotics-industry value-chain diagram, a component view of a
   generic robot, and a data-flow view of a fleet-of-robots business.
5. Real World — where each robot type is used, named enterprise examples, limitations, tradeoffs.
6. Code — a small Python script that builds/visualizes a market/vendor landscape dataset (pandas).
7. Labs — multiple guided labs (e.g., build a vendor matrix, size a market, map data touchpoints).
8. Exercises — Easy / Medium / Hard.
9. Assignments — real-world style (e.g., write an opportunity brief for one vertical).
10. Mini Project — Robotics Market & Vendor Landscape Report + an "opportunity map" highlighting
    where my data-engineering skills apply. Give acceptance criteria and stretch goals.
11. Assessment — knowledge questions, practical questions, troubleshooting questions (with answers).
12. References — books, GitHub, blogs, docs, research/industry reports, videos, datasets.
13. Best Practices — how professionals stay current with the robotics industry.
14. Common Mistakes — beginner misconceptions about the robotics market.
15. Completion Checklist — what I must be able to do before Phase 02.

DELIVERABLE FORMAT
- Markdown with clear headings. All diagrams as Mermaid.
- Note explicitly when anything is optional or commercial.
- End by asking me 3 reflection questions to check my understanding.
````

---

## Phase-specific notes

- **Focus for a data engineer:** pay attention to where **data** is created, moved, stored, and monetized in each vertical — that is your entry point.
- **Mini project deliverable:** a market/vendor landscape report + an opportunity map. Save it to `docs/notes/`.
- No hardware or coding environment beyond Python is required for this phase.

## Files in this phase
- `Prompt.md` (this file)
- [`Checklist.md`](Checklist.md)
- [`Resources.md`](Resources.md)
