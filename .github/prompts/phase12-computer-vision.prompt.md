---
mode: agent
description: 'Phase 12 · Computer Vision — generate the complete learning module (OpenCV, YOLO, segmentation, tracking, OCR, depth, VLMs, ROS2 integration) with runnable code.'
---

# Phase 12 · Computer Vision

Run Phase 12 of the **Robotics Platform Engineer Learning** curriculum.

Read the full phase prompt and treat its fenced instruction block (ROLE … DELIVERABLE FORMAT) as your task: [Phase 12 prompt](../../prompts/Phase12/Prompt.md)

Instructions:
- Open and read `prompts/Phase12/Prompt.md`, then execute the instruction block inside it fully. You ARE the assistant it addresses — ignore any meta-text telling a human to "copy the block into Copilot Chat".
- Produce ALL 15 required sections in order: Overview, Theory, Practical, Architecture (Mermaid), Real World, Code, Labs, Exercises (Easy/Medium/Hard), Assignments, Mini Project, Assessment, References, Best Practices, Common Mistakes, Completion Checklist.
- Honor the global constraints: latest 2026 (OpenCV, PyTorch, Ultralytics YOLO v11+, ONNX Runtime, ROS2 Jazzy), CPU path MANDATORY with GPU/TensorRT optional, run in Docker. Deliver an OpenCV pipeline + a YOLO ROS2 node + tracking + ONNX export; feed from a camera or Phase-11 bag. Explain WHY not only HOW.
- Keep strictly to Phase 12 scope. End with 3 reflection questions.
- **Document for future reference:** after generating, persist everything into the repo — save the full module to `docs/notes/Phase12-Computer-Vision.md`, the **Theory** section to `docs/notes/phase12-theory.md`, and the **Practical** work (commands, configs, results, screenshots) to `docs/notes/phase12-practical.md`. Put runnable code under `scripts/`, diagrams/exports under `assets/`, and fill in `docs/notes/phase12-phase-notes.md` from `templates/phase-notes-template.md`.

Learner profile (self-contained): 8+ years Data Engineer (Azure, Databricks, SQL Server, ADF), Python beginner→intermediate, basic Docker/Linux, comfortable with ROS2 and simulation, ZERO deep CV background. Goal: Robotics Platform / AI Platform / Robotics Data / Cloud Robotics / Autonomous Systems Engineer.
