# Phase 15 – Resources

## Docs
- rosbag2 / MCAP — https://mcap.dev , https://docs.ros.org
- Apache Kafka — https://kafka.apache.org/documentation (Redpanda as a drop-in)
- Delta Lake — https://docs.delta.io
- Apache Iceberg — https://iceberg.apache.org
- TimescaleDB — https://docs.timescale.com
- MinIO (S3) — https://min.io/docs
- Grafana — https://grafana.com/docs

## Books
- *Designing Data-Intensive Applications* — Kleppmann
- *Fundamentals of Data Engineering* — Reis & Housley

## Azure ↔ OSS Mapping (your advantage)
- Event Hubs ≈ Kafka · ADLS ≈ MinIO/S3 · Databricks Delta ≈ Delta Lake · ADF ≈ Spark/Airflow jobs
- Synapse/SQL ≈ Postgres/Trino · Purview ≈ OpenMetadata/DataHub

## Interview Angle
- Design a fleet data platform, justify lakehouse vs TSDB, and handle late/out-of-order sensor data.

Stack lives in [../../docker/](../../docker/) · datasets: [../../DATASETS.md](../../DATASETS.md).
