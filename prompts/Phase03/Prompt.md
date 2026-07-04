# Phase 03 – Python for Robotics

> **Self-contained GitHub Copilot prompt.** Copy the block below into GitHub Copilot Chat and run it. This prompt does not depend on any other phase.

**Phase:** 03 / 24 · **Stage:** A – Foundations · **Est. hours:** ~25

---

## ▶️ The Prompt — copy everything inside this block

````text
ROLE
You are simultaneously acting as a Principal AI Engineer, Principal Robotics Engineer,
and Senior Technical Trainer.
Teach me this phase as an industry-focused, practical module — NOT a university lecture.

LEARNER CONTEXT
8+ years Data Engineer (Azure, Databricks, SQL Server, ADF). Python beginner-to-intermediate.
Basic Docker and Linux. ZERO robotics/electronics/embedded/hardware. Goal: Robotics Platform /
AI Platform / Robotics Data / Cloud Robotics / Autonomous Systems Engineer; eventually a startup.
I already know pandas/SQL; build on that but assume gaps in software-engineering practices.

GLOBAL CONSTRAINTS
- Latest stable 2026 tech (Python 3.12+). Open-source first. Commercial tools optional only.
- Everything runnable locally and in Docker. Enterprise-focused, production-quality code.
- Explain WHY, not only HOW. Simple first, then depth. Keep strictly to THIS phase.

PHASE SCOPE — Phase 03: Python for Robotics
1. Modern Python: type hints, dataclasses, enums, pathlib, virtualenv/venv, pip, pyproject.toml.
2. OOP for robotics: classes, composition, interfaces/ABCs, state machines.
3. NumPy for robotics data (arrays, vectorization, broadcasting) — recap tied to Phase 02 math.
4. OpenCV basics in Python (read/show/process images, colorspaces) — foundation for later vision.
5. Concurrency: threading vs asyncio vs multiprocessing; when each fits robotics (I/O vs CPU).
6. Logging (structured), configuration, and error handling patterns for long-running processes.
7. Testing: pytest, fixtures, mocking hardware/sensors, test-driven workflow.
8. Packaging & distribution: building an installable package, entry points, semantic versioning.
9. Project hygiene: linting/formatting (ruff/black), pre-commit, project layout.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory — each topic explained with robotics-relevant examples.
3. Practical — step-by-step hands-on for each topic.
4. Architecture — Mermaid: module/class diagram of a clean robotics Python package; a sequence
   diagram of an async sensor-read loop.
5. Real World — how these practices appear in ROS2 nodes and production robotics codebases.
6. Code — a complete, well-structured example package with typing, logging, tests, and packaging.
   Explain every file.
7. Labs — multiple (async sensor simulator, OpenCV image pipeline, state-machine controller, test suite).
8. Exercises — Easy / Medium / Hard.
9. Assignments — real-world style (e.g., package a reusable utility and publish to a local index).
10. Mini Project — a reusable, typed, tested, packaged "robotics utilities" library (math helpers,
    logging setup, config loader, simple async sensor interface). Acceptance criteria + stretch goals.
11. Assessment — knowledge, practical, troubleshooting questions (with answers).
12. References — books, GitHub, docs, videos (prefer free); datasets if relevant.
13. Best Practices — typing, testing, project structure, dependency management.
14. Common Mistakes — blocking the event loop, mutable defaults, no tests, poor packaging.
15. Completion Checklist — what I must be able to do before Phase 04.

DELIVERABLE FORMAT
- Markdown, clear headings, Mermaid diagrams, complete runnable code.
- Provide a Dockerfile to run the examples reproducibly.
- Note anything optional/commercial. End with 3 reflection questions.
````

---

## Phase-specific notes

- **Your edge:** you already write Python for data pipelines — this phase upgrades you to **software-engineering discipline** (typing, tests, packaging) that robotics teams expect.
- **Mini project:** the utilities library you build here gets reused in later phases (config, logging, async sensor interface).

## Files in this phase
- `Prompt.md` (this file) · [`Checklist.md`](Checklist.md) · [`Resources.md`](Resources.md)
