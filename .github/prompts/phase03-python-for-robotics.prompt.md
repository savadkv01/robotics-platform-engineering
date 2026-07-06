---
mode: agent
description: 'Phase 03 · Python for Robotics — production Python (typing, OOP, async, OpenCV, packaging) with deep theory of the runtime and concurrency model. Docker-first practical.'
---

# Phase 03 · Python for Robotics

**Stage:** A – Foundations · **Est. hours:** ~25 · **Self-contained** — run this prompt directly in Copilot Chat (or via its slash command). It does not depend on any other phase.

> **Runtime:** All examples runnable locally and in a provided Docker image. No hardware.

You ARE the assistant addressed by the instruction block below. Execute it in full and produce every required section, in order. Ignore any notion that this text is only for a human to copy.

## ▶️ Instruction block

````text
ROLE
You are simultaneously acting as a Principal AI Engineer, Principal Robotics Engineer,
and Senior Technical Trainer.
Teach me this phase rigorously AND practically. Explain the theory of HOW Python actually works
(object model, GIL, event loop, memory) from first principles, then apply it to production-quality
robotics code. Go deep — I want to understand the runtime, not just the syntax.

LEARNER CONTEXT
8+ years Data Engineer (Azure, Databricks, SQL Server, ADF). Python beginner-to-intermediate.
Basic Docker and Linux. ZERO robotics/electronics/embedded/hardware. Goal: Robotics Platform /
AI Platform / Robotics Data / Cloud Robotics / Autonomous Systems Engineer; eventually a startup.
I already know pandas/SQL; build on that but assume gaps in software-engineering practices.

GLOBAL CONSTRAINTS
- Latest stable 2026 tech (Python 3.12+). Open-source first. Commercial tools optional only.
- Everything runnable locally and in Docker. Enterprise-focused, production-quality code.
- Deep theory FIRST, then practical: explain the underlying mechanism (why the GIL exists, how the
  asyncio event loop schedules, how the import/packaging system resolves) before showing patterns.
- Explain WHY, not only HOW. Simple first, then depth. Keep strictly to THIS phase.

PHASE SCOPE — Phase 03: Python for Robotics
1. Modern Python: type hints (and the type system's guarantees/limits), dataclasses, enums,
   pathlib, virtualenv/venv, pip, pyproject.toml, the import system.
2. OOP for robotics: classes, composition vs inheritance, interfaces/ABCs, protocols, state machines.
3. NumPy for robotics data (arrays, vectorization, broadcasting, memory layout) — tied to Phase 02.
4. OpenCV basics in Python (read/show/process images, colorspaces) — foundation for later vision.
5. Concurrency THEORY: the GIL, threading vs asyncio vs multiprocessing; the event-loop model;
   I/O-bound vs CPU-bound; when each fits robotics. Derive why async helps I/O and not CPU.
6. Logging (structured), configuration, and error-handling patterns for long-running processes.
7. Testing: pytest, fixtures, mocking hardware/sensors, test-driven workflow.
8. Packaging & distribution: building an installable package, entry points, semantic versioning.
9. Project hygiene: linting/formatting (ruff/black), pre-commit, project layout.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory (DEEP DIVE) — each topic: the underlying mechanism/model first (with diagrams), then
   robotics-relevant examples. Genuinely explain the GIL, the event loop, and packaging internals.
3. Practical — step-by-step hands-on for each topic.
4. Architecture — Mermaid: module/class diagram of a clean robotics Python package; a sequence
   diagram of an async sensor-read loop; an event-loop scheduling diagram.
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

## Phase-specific notes

- **Your edge:** you already write Python for data pipelines — this phase upgrades you to **software-engineering discipline** (typing, tests, packaging) plus a genuine mental model of the runtime.
- **Mini project:** the utilities library you build here gets reused in later phases (config, logging, async sensor interface).

## Completion checklist (tick before Phase 04)

**Knowledge**
- [ ] I use type hints, dataclasses, enums, and protocols comfortably.
- [ ] I can explain the GIL and derive why async helps I/O but not CPU work.
- [ ] I can explain threading vs asyncio vs multiprocessing and pick the right one.
- [ ] I understand ABCs/protocols and simple state machines.
- [ ] I can read/process an image with OpenCV and explain colorspaces.
- [ ] I know how structured logging, config loading, and the import/packaging system work.

**Practical**
- [ ] I built an async sensor-simulator loop without blocking the event loop.
- [ ] I wrote pytest tests with fixtures and mocked a "sensor".
- [ ] I packaged code with `pyproject.toml` and installed it locally.
- [ ] I set up ruff/black + pre-commit.

**Mini project**
- [ ] Robotics utilities library is typed, tested, and pip-installable.
- [ ] It runs inside the provided Docker image.

**Reflection**
- [ ] Answered the 3 reflection questions and logged takeaways.

## Resources

**Docs**
- Python docs (typing, asyncio, dataclasses) — https://docs.python.org
- pytest — https://docs.pytest.org · Packaging guide — https://packaging.python.org
- Ruff — https://docs.astral.sh/ruff · OpenCV-Python — https://docs.opencv.org

**Books / guides (free where possible)**
- *Effective Python* — Brett Slatkin · Real Python tutorials (asyncio, packaging, testing)
- ArjanCodes (YouTube) — clean Python & design patterns

**Practice**
- Rebuild an existing data script as a typed, tested, packaged module.
- Write an async loop that simulates 3 sensors publishing at different rates.

**Interview angle** — explain the GIL, when async helps, and how you structure/test a package. Global list: [../../REFERENCES.md](../../REFERENCES.md).

## Persist outputs (repo convention)

- Full module → `docs/notes/Phase03-Python-for-Robotics.md`
- Theory → `docs/notes/phase03-theory.md` · Practical → `docs/notes/phase03-practical.md`
- Fill `docs/notes/phase03-phase-notes.md` from [../../templates/phase-notes-template.md](../../templates/phase-notes-template.md)
- Code → `scripts/` · diagrams/exports → `assets/`
