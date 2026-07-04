# Phase 15 – Robotics Data Engineering

> **Self-contained GitHub Copilot prompt.** Copy the block below into GitHub Copilot Chat and run it. This prompt does not depend on any other phase.

**Phase:** 15 / 24 · **Stage:** D – Platform & Cloud · **Est. hours:** ~30
**Your home turf.** Leverages your data-engineering background directly. Runs in Docker (Kafka, Postgres, MinIO, Spark).

---

## ▶️ The Prompt — copy everything inside this block

````text
ROLE
You are simultaneously acting as a Principal Data Engineer, Principal Platform Engineer,
Principal MLOps Engineer, and Senior Technical Trainer.
Teach me this phase as an industry-focused, practical module — NOT a university lecture.

LEARNER CONTEXT
8+ years Data Engineer with STRONG skills: Azure, Azure Databricks, SQL Server, Azure Data Factory,
Python, Spark/Delta concepts. Basic Docker/Linux. Comfortable with ROS2, simulation, and can record
rosbags. Goal: Robotics Data Engineer / Robotics Platform / Cloud Robotics / AI Platform Engineer.
LEVERAGE my existing data-engineering expertise; map robotics data to what I already know.

GLOBAL CONSTRAINTS
- Latest stable 2026, open-source first: rosbag2, Apache Kafka (or Redpanda), Delta Lake, Apache
  Iceberg, PostgreSQL + TimescaleDB, MinIO (S3), Apache Spark, Grafana. All runnable locally in Docker.
- Map every concept to my Azure/Databricks/ADF experience. Explain WHY, not only HOW. Keep to THIS phase.

PHASE SCOPE — Phase 15: Robotics Data Engineering
1. Robotics data characteristics: high-rate multimodal sensor data, timestamps, MCAP/rosbag2 format.
2. Ingestion: reading rosbag2/MCAP; streaming robot telemetry to Kafka; edge buffering + backfill.
3. Lakehouse for robotics: landing raw -> bronze/silver/gold with Delta Lake and/or Apache Iceberg;
   schema evolution; partitioning by robot/fleet/time.
4. Time-series storage: PostgreSQL + TimescaleDB for telemetry/metrics; when to use TS DB vs lakehouse.
5. Metadata & catalog: dataset/versioning, lineage, run/episode metadata, data contracts.
6. Feature store: features for robot ML (link to Phase 14/18); online vs offline.
7. Fleet analytics: KPIs (uptime, distance, interventions, battery), dashboards in Grafana.
8. Monitoring & data quality: freshness, completeness, anomaly detection on sensor streams.
9. Governance, retention, cost: large sensor data economics; hot/warm/cold tiers.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory — each topic, explicitly mapped to Azure/Databricks/ADF equivalents.
3. Practical — build the pipeline locally in Docker.
4. Architecture — Mermaid: a robotics lakehouse architecture (edge -> Kafka -> bronze/silver/gold ->
   analytics/feature store); a data-flow diagram; a medallion diagram; a fleet analytics view.
5. Real World — how robotics companies build data platforms; scale, cost, and org patterns.
6. Code — complete: a rosbag2/MCAP -> Kafka producer; a consumer that writes Delta/Iceberg tables;
   Spark transforms bronze->silver->gold; a TimescaleDB telemetry sink; a Grafana fleet dashboard.
   Explain every file.
7. Labs — multiple (bag to Kafka, Kafka to Delta, medallion transforms, TS queries, build a dashboard).
8. Exercises — Easy / Medium / Hard.
9. Assignments — real-world style (e.g., design a data platform for a 100-robot fleet with a budget).
10. Mini Project — an end-to-end pipeline: rosbag -> Kafka -> Delta Lake (bronze/silver/gold) + a
    fleet-analytics dashboard. Acceptance criteria + stretch goals (add Iceberg, data quality checks).
11. Assessment — knowledge, practical, troubleshooting (e.g., "consumer lag", "schema drift").
12. References — docs, books (DDIA), blogs, datasets.
13. Best Practices — schema/data contracts, partitioning, idempotency, backfill, cost tiering.
14. Common Mistakes — no schema governance, tiny-file problem, ignoring timestamps/late data, cost blowups.
15. Completion Checklist — what I must be able to do before Phase 16.

DELIVERABLE FORMAT
- Markdown, clear headings, Mermaid diagrams, complete runnable code + docker-compose for the stack.
- Explicitly compare each piece to Azure/Databricks/ADF. Note optional/commercial. End with 3 reflection questions.
````

---

## Phase-specific notes

- **This is where you shine.** Frame everything as: "rosbag ≈ raw landing, Kafka ≈ Event Hubs, Delta ≈ Databricks Delta, medallion ≈ your bronze/silver/gold."
- Starts the **Fleet Data Platform (LP-2)** — extended in Phases 16, 18, 19.
- Keep the whole stack in `docker-compose` under [../../docker/data-platform/](../../docker/).

## Files in this phase
- `Prompt.md` (this file) · [`Checklist.md`](Checklist.md) · [`Resources.md`](Resources.md)
