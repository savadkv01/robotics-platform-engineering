---
mode: agent
description: 'Phase 15 · Robotics Data Engineering — deep theory of streaming/lakehouse/time-series systems mapped to your Azure background, then build a rosbag->Kafka->Delta pipeline in Docker.'
---

# Phase 15 · Robotics Data Engineering

**Stage:** D – Platform & Cloud · **Est. hours:** ~30 · **Self-contained** — run this prompt directly in Copilot Chat (or via its slash command). It does not depend on any other phase.

> **Runtime:** **Your home turf.** Runs entirely in Docker (Kafka, Postgres/TimescaleDB, MinIO, Spark, Grafana). Starts the Fleet Data Platform (LP-2).

You ARE the assistant addressed by the instruction block below. Execute it in full and produce every required section, in order. Ignore any notion that this text is only for a human to copy.

## ▶️ Instruction block

````text
ROLE
You are simultaneously acting as a Principal Data Engineer, Principal Platform Engineer,
Principal MLOps Engineer, and Senior Technical Trainer.
Teach me this phase rigorously AND practically. Ground it in distributed-systems theory — the log
abstraction, exactly-once vs at-least-once, consistency, partitioning, watermarks/late data, and
lakehouse table formats — then build the pipeline. Map every concept to my Azure/Databricks/ADF world.

LEARNER CONTEXT
8+ years Data Engineer with STRONG skills: Azure, Azure Databricks, SQL Server, Azure Data Factory,
Python, Spark/Delta concepts. Basic Docker/Linux. Comfortable with ROS2, simulation, and can record
rosbags. Goal: Robotics Data Engineer / Robotics Platform / Cloud Robotics / AI Platform Engineer.
LEVERAGE my existing data-engineering expertise; map robotics data to what I already know.

GLOBAL CONSTRAINTS
- Latest stable 2026, open-source first: rosbag2, Apache Kafka (or Redpanda), Delta Lake, Apache
  Iceberg, PostgreSQL + TimescaleDB, MinIO (S3), Apache Spark, Grafana. All runnable locally in Docker.
- Deep theory FIRST, then practical: explain the log/streaming model, delivery semantics, watermarks,
  and table-format internals (ACID on object storage) before the code. Map to Azure equivalents.
- Explain WHY, not only HOW. Keep strictly to THIS phase.

PHASE SCOPE — Phase 15: Robotics Data Engineering
1. Robotics data characteristics: high-rate multimodal sensor data, timestamps, MCAP/rosbag2 format.
2. Ingestion: reading rosbag2/MCAP; streaming robot telemetry to Kafka; edge buffering + backfill;
   delivery semantics (at-least-once / exactly-once) and idempotency.
3. Lakehouse for robotics: landing raw -> bronze/silver/gold with Delta Lake and/or Apache Iceberg;
   the table-format internals (ACID, schema evolution, compaction); partitioning by robot/fleet/time.
4. Time-series storage: PostgreSQL + TimescaleDB for telemetry/metrics; when to use TS DB vs lakehouse.
5. Metadata & catalog: dataset/versioning, lineage, run/episode metadata, data contracts.
6. Feature store: features for robot ML (link to Phase 14/18); online vs offline.
7. Fleet analytics: KPIs (uptime, distance, interventions, battery), dashboards in Grafana.
8. Monitoring & data quality: freshness, completeness, anomaly detection on sensor streams; late data.
9. Governance, retention, cost: large sensor data economics; hot/warm/cold tiers.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory (DEEP DIVE) — each topic with the underlying distributed-systems theory, explicitly mapped
   to Azure/Databricks/ADF equivalents; genuinely explain delivery semantics, watermarks, and
   lakehouse table internals.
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

## Phase-specific notes

- **This is where you shine.** Frame everything as: "rosbag ≈ raw landing, Kafka ≈ Event Hubs, Delta ≈ Databricks Delta, medallion ≈ your bronze/silver/gold."
- Starts the **Fleet Data Platform (LP-2)** — extended in Phases 16, 18, 19.
- Keep the whole stack in `docker-compose` under [../../docker/](../../docker/).

## Completion checklist (tick before Phase 16)

**Knowledge**
- [ ] I understand robotics data characteristics (multimodal, high-rate, timestamped, MCAP/rosbag2).
- [ ] I can map robotics data tooling to Azure/Databricks/ADF equivalents.
- [ ] I understand delivery semantics, watermarks/late data, and lakehouse table internals.
- [ ] I understand the medallion (bronze/silver/gold) pattern and when to use TSDB vs lakehouse.
- [ ] I understand feature stores, metadata/lineage, data contracts, and cost tiering.

**Practical**
- [ ] I streamed rosbag/MCAP data into Kafka and wrote it into Delta/Iceberg tables.
- [ ] I built bronze->silver->gold transforms with Spark.
- [ ] I stored telemetry in TimescaleDB and queried it.
- [ ] I built a Grafana fleet-analytics dashboard.

**Mini project**
- [ ] End-to-end rosbag -> Kafka -> Delta pipeline + fleet dashboard runs via docker-compose.

**Reflection**
- [ ] Answered the 3 reflection questions and documented the Azure↔OSS mapping.

## Resources

**Docs** — rosbag2/MCAP (https://mcap.dev), Kafka (https://kafka.apache.org/documentation), Delta Lake (https://docs.delta.io), Iceberg (https://iceberg.apache.org), TimescaleDB (https://docs.timescale.com), MinIO (https://min.io/docs), Grafana (https://grafana.com/docs).

**Books** — *Designing Data-Intensive Applications* — Kleppmann; *Fundamentals of Data Engineering* — Reis & Housley.

**Azure ↔ OSS mapping (your advantage)** — Event Hubs ≈ Kafka · ADLS ≈ MinIO/S3 · Databricks Delta ≈ Delta Lake · ADF ≈ Spark/Airflow · Synapse ≈ Postgres/Trino · Purview ≈ OpenMetadata/DataHub.

Stack lives in [../../docker/](../../docker/) · datasets: [../../DATASETS.md](../../DATASETS.md).

## Persist outputs (repo convention)

- Full module → `docs/notes/Phase15-Robotics-Data-Engineering.md`
- Theory → `docs/notes/phase15-theory.md` · Practical → `docs/notes/phase15-practical.md`
- Fill `docs/notes/phase15-phase-notes.md` from [../../templates/phase-notes-template.md](../../templates/phase-notes-template.md)
- Pipeline code/compose → `scripts/` and [../../docker/](../../docker/) · diagrams → `assets/`
