# Phase 01 Mini Project — Robotics Market & Vendor Landscape Report

**Author's role target:** Robotics Platform / AI Platform / Robotics Data Engineer
**Data source:** seed dataset in [scripts/phase01_landscape_analysis.py](../../scripts/phase01_landscape_analysis.py), exported to [datasets/samples/phase01_vendor_landscape.csv](../../datasets/samples/phase01_vendor_landscape.csv)

---

## 1. Executive Summary

The robotics industry in 2026 spans seven major verticals (manufacturing, warehouse/logistics, agriculture, healthcare, mining, ports, airports) and is undergoing a platform shift: value is moving from selling hardware to selling **outcomes** (Robots-as-a-Service) and from bespoke control code to **shared software/data platforms** (ROS 2, fleet managers, foundation models for robot control). For a data engineer, the biggest and least-contested opportunity is the **data/software layer that sits between hardware and the enterprise**: fleet telemetry pipelines, digital twins, simulation-to-real data loops, and MLOps for perception/control models.

## 2. Segment Landscape

| Segment | Example Vendors | Business Model(s) | Maturity (2026) | Primary Data Touchpoint |
|---|---|---|---|---|
| Industrial arms | ABB, KUKA, FANUC | Hardware + software, service contracts | Mature | Factory telemetry / OEE |
| Cobots | Universal Robots | Hardware + software, app-store add-ons | Mature | Usage analytics, app marketplace |
| AMR/AGV (warehouse) | Amazon Robotics, Locus, Fetch (Zebra), MiR | RaaS, hardware+software | Growing fast | Fleet ops + WMS integration data |
| Humanoid / legged | Boston Dynamics, Figure AI, Agility, Unitree, Tesla Optimus | Hardware+software, RaaS (emerging), in-house (Tesla) | Early/emerging | Perception streams, teleop + foundation-model training data |
| Drones/UAV | DJI, Skydio, Zipline | Hardware+software, logistics-as-a-service | Mature (consumer/industrial), regulated | Flight logs, imagery, delivery data |
| Open-source / middleware | Open Robotics/OSRF, ROS 2, NVIDIA Isaac | Nonprofit/foundation, open-core, freemium | Mature and foundational | Community contributions, simulation data |

See the generated chart: [assets/phase01_segment_landscape.png](../../assets/phase01_segment_landscape.png)

## 3. Vertical Deep-Dives (condensed)

| Vertical | Robot types used | Data generated | Limitation / tradeoff |
|---|---|---|---|
| Manufacturing | Arms, cobots | Cycle time, force/torque, vibration, defect images | High capex; long integration cycles |
| Warehouse/logistics | AMR/AGV | Pick rate, location/traffic, battery, WMS events | Facility layout dependency; multi-vendor fleet interop |
| Agriculture | Autonomous tractors, drones | Multispectral imagery, soil/yield sensors | Seasonal ROI; connectivity in the field |
| Healthcare | Surgical robots, hospital AMRs (delivery) | Procedure telemetry, sterile-zone navigation logs | Regulatory (FDA/CE) burden; safety-critical |
| Mining | Autonomous haul trucks, drilling rigs | Fleet telemetry, geosurvey data | Harsh environment; safety/regulatory |
| Ports | Automated cranes, yard trucks | Container tracking, throughput data | Massive capex; legacy OT integration |
| Airports | Baggage AMRs, inspection drones | Asset tracking, inspection imagery | Security/regulatory clearance |

## 4. Business Models

1. **RaaS (Robots-as-a-Service)** — recurring revenue, lower buyer capex, requires strong fleet telemetry/analytics to prove ROI (Locus, Agility).
2. **Hardware + Software (perpetual/license)** — traditional industrial model; upsell through software modules and service contracts (ABB, KUKA, UR).
3. **Data/Services layer** — selling insights, optimization, or foundation-model access on top of hardware-agnostic data (emerging; where platform/data engineers matter most).

## 5. Opportunity Map — Where a Data Engineer Fits

```mermaid
flowchart LR
    subgraph Hardware["Hardware Layer (not my focus)"]
        A[Sensors/Actuators]
    end
    subgraph Platform["Platform & Data Layer <-- MY TARGET ZONE"]
        B[Fleet Telemetry Ingestion]
        C[Time-series / Lakehouse Storage]
        D[Digital Twin & Simulation Data]
        E[MLOps for Perception/Control Models]
        F[Fleet Observability & Dashboards]
    end
    subgraph Business["Business/Outcome Layer"]
        G[RaaS Billing & SLAs]
        H[Predictive Maintenance]
        I[Operational Analytics for Customers]
    end
    A --> B --> C --> E
    C --> D
    C --> F
    E --> H
    F --> I
    C --> G
```

**Highest-leverage entry points for my existing skills (Azure, Databricks, ADF, SQL Server):**
- Fleet telemetry pipelines (ROS bag → Delta Lake) — directly maps to ADF/Databricks experience.
- Predictive maintenance analytics on robot fleets — same pattern as industrial IoT data engineering.
- MLOps/data versioning for perception models — extension of existing data-pipeline discipline into the ML lifecycle.
- Simulation-to-real data loops (Gazebo/Isaac → training datasets) — new domain knowledge, familiar ETL shape.

## 6. Acceptance Criteria (met)

- [x] Vendor/segment table with 15+ vendors across 6+ segments.
- [x] At least one Mermaid diagram (value chain / opportunity map).
- [x] Explicit mapping of where data-engineering skills apply.
- [x] Saved to `docs/notes/`.

## 7. Stretch Goals (optional, not done yet)

- [ ] Expand dataset to 50+ vendors with funding-round data (Crunchbase/PitchBook if available).
- [ ] Add a market-sizing estimate per segment (TAM/SAM/SOM) with cited sources.
- [ ] Build an interactive dashboard (Streamlit) over the CSV instead of a static chart.
