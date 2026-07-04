---
mode: agent
description: 'Phase 15 · Robotics Data Engineering — generate the complete learning module (ROS bags, Kafka, Delta/Iceberg lakehouse, TimescaleDB, feature store, fleet analytics) mapped to Azure/Databricks.'
---

# Phase 15 · Robotics Data Engineering

Run Phase 15 of the **Robotics Platform Engineer Learning** curriculum.

Read the full phase prompt and treat its fenced instruction block (ROLE … DELIVERABLE FORMAT) as your task: [Phase 15 prompt](../../prompts/Phase15/Prompt.md)

Instructions:
- Open and read `prompts/Phase15/Prompt.md`, then execute the instruction block inside it fully. You ARE the assistant it addresses — ignore any meta-text telling a human to "copy the block into Copilot Chat".
- Produce ALL 15 required sections in order: Overview, Theory, Practical, Architecture (Mermaid), Real World, Code, Labs, Exercises (Easy/Medium/Hard), Assignments, Mini Project, Assessment, References, Best Practices, Common Mistakes, Completion Checklist.
- Honor the global constraints: latest 2026 open-source (rosbag2/MCAP, Kafka, Delta Lake, Apache Iceberg, PostgreSQL+TimescaleDB, MinIO, Spark, Grafana), all runnable locally in Docker. Explicitly MAP every concept to my Azure/Databricks/ADF experience. Deliver an end-to-end rosbag → Kafka → Delta medallion pipeline + fleet dashboard. Explain WHY not only HOW.
- Keep strictly to Phase 15 scope. End with 3 reflection questions.
- **Document for future reference:** after generating, persist everything into the repo — save the full module to `docs/notes/Phase15-Robotics-Data-Engineering.md`, the **Theory** section to `docs/notes/phase15-theory.md`, and the **Practical** work (commands, configs, results, screenshots) to `docs/notes/phase15-practical.md`. Put runnable code under `scripts/`, diagrams/exports under `assets/`, and fill in `docs/notes/phase15-phase-notes.md` from `templates/phase-notes-template.md`.

Learner profile (self-contained): 8+ years Data Engineer with STRONG Azure/Databricks/SQL Server/ADF/Spark skills, Python, basic Docker/Linux, comfortable with ROS2 and recording rosbags. Goal: Robotics Data Engineer / Robotics Platform / Cloud Robotics / AI Platform Engineer.
