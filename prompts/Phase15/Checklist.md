# Phase 15 – Completion Checklist

Tick every item before Phase 16.

## Knowledge
- [ ] I understand robotics data characteristics (multimodal, high-rate, timestamped, MCAP/rosbag2).
- [ ] I can map robotics data tooling to Azure/Databricks/ADF equivalents.
- [ ] I understand the medallion (bronze/silver/gold) pattern for robot data.
- [ ] I understand when to use a time-series DB vs a lakehouse.
- [ ] I understand feature stores, metadata/lineage, and data contracts.
- [ ] I understand cost tiering and retention for large sensor data.

## Practical
- [ ] I streamed rosbag/MCAP data into Kafka.
- [ ] I wrote Kafka data into Delta Lake (and/or Iceberg) tables.
- [ ] I built bronze->silver->gold transforms with Spark.
- [ ] I stored telemetry in TimescaleDB and queried it.
- [ ] I built a Grafana fleet-analytics dashboard.

## Mini Project
- [ ] End-to-end rosbag -> Kafka -> Delta pipeline + fleet dashboard runs via docker-compose.

## Reflection
- [ ] Answered the 3 reflection questions and documented the Azure↔OSS mapping.
