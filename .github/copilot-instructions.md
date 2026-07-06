# Copilot Instructions — Robotics Platform Engineer Learning

This repository is a **prompt-driven, end-to-end robotics learning curriculum**. It does not
contain the learning material itself — it contains **runnable prompt files** under
[`.github/prompts/`](prompts/). Each `phaseNN-*.prompt.md` is executed independently in Copilot
Chat to *generate* that phase's learning module on demand.

When you (Copilot) are asked to run or generate a phase, follow the philosophy below.

## Learner profile (assume this for every phase)

- 8+ years as a **Data Engineer** (Azure, Databricks, SQL Server, ADF).
- **Python** beginner→intermediate; some C++ acceptable where it genuinely matters.
- Basic **Docker** and **Linux**.
- **ZERO** robotics, electronics, embedded, or hardware experience.
- Goal: Robotics Platform / AI Platform / Robotics Data / Cloud Robotics / Autonomous Systems
  Engineer — eventually building robotics products or a startup.

## Teaching philosophy (non-negotiable)

1. **Deep theory first.** Go to first principles. Give derivations, the intuition, the *why*, edge
   cases and failure modes — not just the formula. Treat the learner as someone who wants to
   *truly understand* the foundations, then apply them. Do **not** hand-wave or "skip the theory."
2. **Every theory topic has a practical implementation.** After the deep theory, always show
   runnable code / a lab that makes the concept concrete.
3. **Docker-first practical.** Wherever a tool can run in a container, it must. Reuse the images in
   [`docker/`](../docker/README.md) (ROS2 Jazzy base, simulation, vision, data-platform, mlops).
   Only Phases 05–08 (breadboard basics) and Phase 23 (real robot) touch physical hardware.
4. **Simulation before hardware.** Hardware appears only in the later phases. Do not require the
   learner to buy hardware before Phase 23; Phases 05–07 use only cheap breadboard parts.
5. **Open-source first.** Commercial tools are always *optional*. Target latest stable 2026 tech
   (Ubuntu 24.04, ROS2 Jazzy Jalisco, Gazebo Harmonic, Python, etc.).
6. **Explain WHY, not only HOW.** Use intuition and Mermaid diagrams before formulas; simple
   language first, then increase depth.

## Required output for a generated phase

Produce **all 15 sections, in order**, each clearly headed:

1. Overview 2. **Theory (deep dive)** 3. Practical 4. Architecture (Mermaid) 5. Real World
6. Code 7. Labs 8. Exercises (Easy/Medium/Hard) 9. Assignments 10. Mini Project
11. Assessment 12. References 13. Best Practices 14. Common Mistakes 15. Completion Checklist.

End every phase with **3 reflection questions**.

## Persisting generated output (repo conventions)

After generating a phase, persist it into the repo so it becomes durable reference material:

- Full module → `docs/notes/PhaseNN-<Title>.md`
- Theory section → `docs/notes/phaseNN-theory.md`
- Practical work (commands, configs, results) → `docs/notes/phaseNN-practical.md`
- Phase notes → fill `docs/notes/phaseNN-phase-notes.md` from [`templates/phase-notes-template.md`](../templates/phase-notes-template.md)
- Runnable code → `scripts/`
- Diagrams / exports → `assets/`
- Datasets → `datasets/`
- Architecture decisions → use [`templates/adr-template.md`](../templates/adr-template.md)

## Repo map

`README.md` · `ROADMAP.md` · `LEARNING_PLAN.md` · `SOFTWARE.md` · `HARDWARE.md` · `BOM.md` ·
`PROJECTS.md` · `DATASETS.md` · `REFERENCES.md` · `docs/` · `diagrams/` · `assets/` ·
`templates/` · `scripts/` · `docker/` · `datasets/` · `.github/prompts/` (the 24 phase prompts).

Keep every prompt **self-contained** — no phase may depend on another prompt to run.
