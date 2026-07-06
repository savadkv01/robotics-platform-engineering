# Phase 01 · Robotics Industry Overview

*Delivered as: Principal Robotics Engineer + Principal Enterprise Architect + Technical Program Manager + Senior Technical Trainer, for a Data Engineer moving into Robotics Platform Engineering.*

## 1. Overview

**Learning objectives**
- Understand the robot category taxonomy and the industry verticals that use them.
- Understand robotics business models and the vendor/open-source landscape.
- Identify realistically where a data/platform engineer adds value in a robotics organization.

**Prerequisites:** None beyond basic Python (for the Code section) — this phase is conceptual, not hands-on-hardware.

**Expected outcomes:** You can hold a credible conversation with a robotics hiring manager about the market, name the right vendors/players for a given vertical, and articulate *your* entry point.

**Estimated study hours:** ~12 (spread over the Practical labs, Mini Project, and reading).

## 2. Theory

### 2.1 History and evolution
- **1954–1970s:** Unimate — first industrial robotic arm (GM, 1961). Robotics starts as fixed, caged, repetitive-task automation in manufacturing.
- **1980s–1990s:** Arms get precise and reliable (ABB, KUKA, FANUC founded/scaled). Programmable logic controllers (PLCs) and early industrial networks (fieldbus) emerge — the ancestor of today's "industrial communication" (Phase 08).
- **2000s:** Mobile robotics matures outside factories — Roomba (2002, consumer), early AGVs (fixed-path, magnetic tape/wire-guided) in warehouses.
- **2010s:** AMRs (Autonomous Mobile Robots) replace AGVs — SLAM-based navigation instead of fixed paths (Kiva Systems → Amazon Robotics, 2012 acquisition, is the pivotal warehouse-robotics event). ROS (2007, Willow Garage) becomes the de facto open-source robotics middleware.
- **2015–2022:** Cobots (collaborative robots) go mainstream (Universal Robots) — no cage needed, safe to work beside humans. Drones commercialize (DJI dominance). Legged robots mature (Boston Dynamics Spot, 2019 commercial launch).
- **2022–2026:** The "AI + robotics" convergence: foundation models (large vision-language-action models) applied to robot control; humanoid robotics becomes a serious commercial bet (Figure, Agility, Tesla Optimus, Unitree); "physical AI" becomes an industry-marketing term (notably pushed by NVIDIA).

**Why this matters for you:** every era added a new *data* problem — PLC signals → fieldbus telemetry → SLAM maps/point clouds → fleet management data → foundation-model training data. Robotics history is, from your seat, a history of increasingly rich data streams needing pipelines.

### 2.2 Robot categories

| Category | Definition | Key trait | Example |
|---|---|---|---|
| **Manipulator (arm)** | Fixed-base, multi-joint arm | High precision, repeatability | FANUC arm on a car-body line |
| **AGV** (Automated Guided Vehicle) | Follows fixed paths (wire/magnetic tape/QR) | Simple, cheap, inflexible | Older warehouse tow tractors |
| **AMR** (Autonomous Mobile Robot) | Navigates dynamically using SLAM/sensors | Flexible, re-routable | Locus Robotics pick-assist bot |
| **Drone/UAV** | Aerial, autonomous or piloted | 3D mobility, regulated airspace | DJI Matrice, Zipline delivery drone |
| **Legged robot** | Quadruped/biped locomotion | Traverses stairs/uneven terrain | Boston Dynamics Spot |
| **Humanoid** | Bipedal, human-like form factor | General-purpose manipulation goal | Figure 02, Tesla Optimus |
| **Cobot** | Arm designed for safe human proximity | Force-limited, easy to program | Universal Robots UR5e |

**Why the distinction matters:** each category has a different dominant sensor stack, safety regime, and data volume/velocity — which drives very different platform architectures (e.g., a drone's data pipeline is bursty/high-bandwidth-on-landing; an AMR fleet's is continuous/low-latency).

### 2.3 Vertical deep-dives

- **Industrial manufacturing:** the oldest, most mature market. Robots do welding, painting, assembly, palletizing. Data: cycle times, force/torque, vibration (predictive maintenance), vision-based defect detection. Buyers care about OEE (Overall Equipment Effectiveness).
- **Warehouse/logistics:** fastest-growing segment since 2015. AMRs do goods-to-person picking, sortation, last-mile-yard moves. Data: WMS (Warehouse Management System) integration events, fleet traffic/congestion, battery/charging cycles.
- **Agriculture:** autonomous tractors (precision ag), drone-based crop scouting, robotic harvesters. Data: multispectral imagery, soil sensors, weather — heavy seasonality.
- **Healthcare:** surgical robots (Intuitive Surgical's da Vinci — commercial, not open), hospital logistics AMRs (medication/linen delivery), rehab robotics. Heavy regulatory burden (FDA/CE) — long sales cycles, high trust bar.
- **Mining:** autonomous haul trucks (Caterpillar, Komatsu), drilling rigs — harsh environments, huge capex, strong safety case for automation (no human in a dangerous pit).
- **Ports:** automated container cranes and yard trucks (e.g., Rotterdam, Qingdao) — high capex, deep integration with legacy Operational Technology (OT) systems.
- **Airports:** baggage-handling AMRs, runway/apron inspection drones — tight security/regulatory clearance requirements.

**Data-engineer lens:** in every vertical, the recurring pattern is *edge sensor data → local aggregation → cloud/lakehouse → analytics/ML → back to the fleet as an optimized policy*. That loop is your job.

### 2.4 Humanoid robots — current state
- **Players:** Boston Dynamics (Atlas, research-first), Figure AI (Figure 02/03, BMW pilot), Agility Robotics (Digit, warehouse tote-moving pilots), Unitree (low-cost, fast-iterating, China), Tesla (Optimus, vertically integrated with their AI stack).
- **Realistic timeline:** narrow-task pilots (tote-moving, simple kitting) are happening now (2025–2026); *general-purpose* humanoid labor at scale is still widely estimated at 5–10+ years out by most independent analysts, despite aggressive vendor marketing. Treat "humanoids by 2027 doing anything" claims skeptically — check unit economics (a humanoid still costs far more than a purpose-built AMR for the same task).
- **Why humanoids at all:** the argument is *environment compatibility* — human-built spaces (stairs, door handles, tool shapes) don't need to be re-engineered for a human-shaped robot. It's a bet on generality over efficiency.

### 2.5 Drone industry
- **Segments:** consumer/prosumer (DJI dominant), enterprise inspection (Skydio, utility/telecom towers, construction sites), agriculture (crop spraying/scouting), logistics/delivery (Zipline, medical/retail delivery), defense (not covered here — out of scope/sensitive).
- **Regulation:** FAA Part 107 (US), EASA rules (EU) govern commercial operation; Beyond-Visual-Line-of-Sight (BVLOS) approval is the current bottleneck for delivery-at-scale.
- **Use cases:** infrastructure inspection (lower cost/risk than human climbers), precision agriculture, emergency response, last-mile delivery in low-density/medical contexts.

### 2.6 Startup ecosystem
- Robotics startups typically form around: (a) a novel hardware capability (better actuator, cheaper sensor), (b) a software/AI capability applied to existing hardware, or (c) a vertical-specific full-stack solution (hardware+software+ops for one niche, e.g., strawberry picking).
- **Funding reality:** robotics is capital-intensive (hardware iteration is slow and expensive) — funding rounds are larger and slower than typical SaaS; investors weight team's hardware+software execution ability heavily.
- **Moats:** proprietary training data (real-world deployment hours), fleet-learning flywheels, safety/certification track record, and increasingly — foundation-model fine-tuning data specific to embodiment.

### 2.7 Business models
1. **Hardware + Software (perpetual/license):** traditional; sell the robot, upsell software/support (ABB, KUKA, UR). Predictable but capex-heavy for buyer.
2. **RaaS (Robots-as-a-Service):** subscription/usage-based; vendor keeps ownership, buyer pays for outcome/uptime (Locus, Agility). Requires the vendor to run serious fleet telemetry/analytics internally to manage margins — **this is a major data-engineering employer pattern**.
3. **Data/services layer:** selling analytics, optimization, or model access built on top of (often third-party) robot fleets — the newest and most "platform engineer"-friendly model.

**Tradeoffs:** RaaS lowers the buyer's adoption barrier but concentrates operational risk (and the data-pipeline burden) on the vendor. Hardware+software is simpler for the vendor but slower to sell.

### 2.8 Vendor & open-source landscape
See the Practical/Mini Project vendor table — deliberately mapped, not memorized (this table gets stale fast; the *categories* are stable, the *company names* aren't).

Key open-source anchors: **ROS 2** (middleware, Open Robotics/OSRF), **Gazebo** and **NVIDIA Isaac Sim** (simulation), **MoveIt** (manipulation planning), **Nav2** (navigation stack). These form the substrate almost every non-hyperscaler robotics company builds on.

### 2.9 Future trends
- **Embodied AI / Physical AI:** applying large foundation models (vision-language-action) directly to robot control instead of hand-coded state machines.
- **Sim-to-real at scale:** massive simulated training (Isaac Sim, synthetic data) to reduce real-world data collection cost — a direct data-engineering opportunity (synthetic data pipelines).
- **Fleet learning:** robots sharing experience across a fleet (federated-learning-like patterns) to improve shared policies — this is essentially MLOps + data engineering for robots.
- **Cost curve compression:** actuators and compute (edge AI chips) continuing to drop in cost, making previously-uneconomic use cases viable — watch this for market-sizing, not for build decisions this early.

## 3. Practical

Hands-on tasks you can do right now, no hardware needed:

1. **Vendor matrix** — Build (done for you as a seed) a table of vendor × segment × business model × data touchpoint. Extend it to 30+ vendors by researching The Robot Report / IFR.
2. **Market-sizing sketch** — Pick one vertical (e.g., warehouse AMRs) and produce a rough TAM/SAM/SOM using public numbers (IFR World Robotics report, vendor investor decks).
3. **Data touchpoint mapping** — For one vertical, list every point where data is generated (sensor → edge → cloud) and who consumes it (ops team, ML team, customer dashboard).
4. **Landscape script** — Run [scripts/phase01_landscape_analysis.py](../../scripts/phase01_landscape_analysis.py) and extend the seed dataset with your own research.

## 4. Architecture (Mermaid)

### 4.1 Robotics industry value chain

```mermaid
flowchart LR
    A[Component Suppliers<br/>sensors, actuators, chips] --> B[Robot OEMs<br/>ABB, UR, Boston Dynamics...]
    B --> C[Integrators / VARs<br/>system integration, deployment]
    C --> D[End Customers<br/>factories, warehouses, hospitals...]
    B --> E[Software/Platform Vendors<br/>fleet mgmt, ROS distros, cloud robotics]
    E --> C
    E --> D
    F[Open-Source Foundations<br/>OSRF, ROS 2, Isaac] -.enables.-> B
    F -.enables.-> E
    D --> G[Data generated in operation]
    G --> H[Analytics / MLOps / Digital Twin<br/>MY TARGET LAYER]
    H --> D
```

### 4.2 Generic robot component view

```mermaid
flowchart TB
    subgraph Robot["Generic Robot"]
        S[Sensors<br/>camera, LiDAR, IMU, force/torque] --> P[Perception & State Estimation]
        P --> PL[Planning & Control]
        PL --> A[Actuators / Motors]
        C[Compute<br/>edge SoC / GPU] --- P
        C --- PL
        NW[Networking<br/>ROS 2 / DDS, Wi-Fi/5G] --- C
        PW[Power / Battery Mgmt] --- A
    end
    NW <--> Cloud[(Cloud / Fleet Backend)]
```

### 4.3 Fleet-of-robots data-flow view

```mermaid
flowchart LR
    R1[Robot 1] -->|telemetry, logs, ROS bags| Edge[Edge Gateway / Local Aggregation]
    R2[Robot 2] --> Edge
    R3[Robot N] --> Edge
    Edge -->|batched/streamed| Ingest[Cloud Ingestion<br/>Kafka/Event Hub/IoT Hub]
    Ingest --> Lake[(Lakehouse<br/>Delta/Parquet)]
    Lake --> BI[Fleet Dashboards / OEE / Ops Analytics]
    Lake --> ML[MLOps: Model Training<br/>perception, predictive maintenance]
    ML --> Registry[Model Registry]
    Registry -->|OTA deploy| R1
    Registry -->|OTA deploy| R2
    Registry -->|OTA deploy| R3
```

## 5. Real World

| Robot type | Where used | Named example | Limitation / tradeoff |
|---|---|---|---|
| Industrial arm | Auto assembly | FANUC arms at Tesla/major OEM lines | Inflexible to product changes without reprogramming |
| Cobot | Electronics assembly, packaging | UR arms at SMEs | Slower/less payload than caged industrial arms |
| AMR | E-commerce fulfillment | Amazon Robotics (Kiva-derived) fleets | Needs facility/floor investment; multi-vendor interop is hard |
| Drone | Utility inspection | Skydio autonomous tower/substation inspection | BVLOS regulation limits scale |
| Legged robot | Industrial inspection (oil & gas, plants) | Boston Dynamics Spot at power plants | High per-unit cost vs. fixed sensors |
| Humanoid (pilot) | Auto manufacturing pilot | Figure AI at BMW (pilot phase) | Not yet cost-competitive at scale vs. arms/AMRs |
| Surgical robot | Operating rooms | Intuitive Surgical da Vinci | Extremely high regulatory bar; proprietary |

## 6. Code

See [scripts/phase01_landscape_analysis.py](../../scripts/phase01_landscape_analysis.py) — a pandas script that:
- Builds a small vendor/segment DataFrame (19 vendors, 8 segments).
- Computes per-segment vendor counts, open-source share, and average company age.
- Exports the tidy CSV to [datasets/samples/phase01_vendor_landscape.csv](../../datasets/samples/phase01_vendor_landscape.csv) and a bar chart to [assets/phase01_segment_landscape.png](../../assets/phase01_segment_landscape.png).

Run it with:
```bash
python scripts/phase01_landscape_analysis.py
```
Verified working output (segment summary excerpt):
```
segment                    vendor_count  open_source_share  avg_age_years
AMR/Warehouse                          4                0.0          12.75
Drones                                 3                0.0          14.67
Humanoid                               3                0.0           6.67
Industrial Arms                        3                0.0          78.67
Open-Source / Middleware               2                1.0          11.50
```

## 7. Labs

**Lab 1 — Vendor Matrix:** Extend the seed dataset in the script with 10 more vendors you research yourself (use The Robot Report / IFR). Re-run the script and note how the segment summary changes.

**Lab 2 — Market Sizing:** Pick the warehouse-AMR segment. Find one public figure (e.g., an IFR or vendor-reported install-base number) and compute a rough revenue estimate using an assumed average selling price or RaaS monthly fee. State your assumptions explicitly.

**Lab 3 — Data Touchpoint Map:** For the mining or ports vertical, draw (Mermaid or on paper) every point data is created, moved, and stored — from a single sensor to an executive dashboard.

**Lab 4 — Opportunity Brief Draft:** Using the opportunity map in [docs/notes/phase01-market-landscape-report.md](phase01-market-landscape-report.md), write 3 bullet points on which vertical you'd target first for a portfolio project, and why.

## 8. Exercises

**Easy**
1. List the 6 robot categories and one industry example each.
2. Define RaaS in one sentence and name one vendor using it.

**Medium**
3. Compare AGV vs. AMR: what changed technically (not just marketing) to enable the shift?
4. Name two open-source projects that most commercial robotics companies build on top of, and explain why they don't reinvent them.

**Hard**
5. Argue both sides: is the humanoid-robot investment wave overhyped or justified, using unit-economics reasoning (cost per task vs. purpose-built alternative)?
6. Design (on paper) the minimum data pipeline a RaaS AMR vendor needs to bill customers accurately and detect predictive-maintenance issues — name the components.

## 9. Assignments

1. **Opportunity Brief:** Write a 1-page brief (as if pitching to a hiring manager or investor) on one vertical (pick from manufacturing, warehouse, agriculture, healthcare, mining, ports, airports), covering: market size (rough), current robot adoption, the biggest unsolved data/platform problem, and how your data-engineering background solves it.
2. **Vendor Deep-Dive:** Pick one vendor from your matrix and research: funding history, business model, and (if findable) any public info on their data/platform architecture.

## 10. Mini Project

**Robotics Market & Vendor Landscape Report + Opportunity Map**

Delivered at: [docs/notes/phase01-market-landscape-report.md](phase01-market-landscape-report.md)

**Acceptance criteria (met):**
- ✅ Vendor/segment table (15+ vendors, 6+ segments).
- ✅ At least one Mermaid diagram (opportunity map).
- ✅ Explicit "where my data-engineering skills apply" mapping.
- ✅ Saved under `docs/notes/`.

**Stretch goals (optional, not required for Phase 02):**
- Expand to 50+ vendors with funding-round data.
- Add a cited TAM/SAM/SOM estimate per segment.
- Build an interactive Streamlit dashboard over the CSV.

## 11. Assessment

**Knowledge**
- Q: What distinguishes an AMR from an AGV? *A: AMRs use onboard perception/SLAM to navigate dynamically; AGVs follow fixed physical/guided paths.*
- Q: Name 3 robotics business models. *A: Hardware+software, RaaS, data/services layer.*

**Practical**
- Q: Where would you insert a data pipeline in a warehouse AMR fleet to support predictive maintenance? *A: Between the robot's onboard telemetry export and the cloud lakehouse — aggregate sensor/battery/motor data, feed a model trained on failure-labeled history.*

**Troubleshooting**
- Q: A robotics startup's fleet analytics dashboard is showing stale data for 20% of robots. What would you check first, as the platform engineer? *A: Connectivity/edge-gateway health for the affected robots, then message-queue backpressure/ingestion pipeline lag, before assuming a robot hardware fault.*

## 12. References

**Reports/News**
- IEEE Spectrum Robotics (ieeespectrum.org robotics section)
- The Robot Report (therobotreport.com)
- International Federation of Robotics — World Robotics report (ifr.org)
- A3 (Association for Advancing Automation) — automation.org

**Open-source**
- ROS 2 documentation (docs.ros.org)
- Open Robotics / OSRF (openrobotics.org)
- Awesome-Robotics (GitHub curated list)

**Books** *(optional/commercial)*
- *Robot Operating System (ROS) for Absolute Beginners* — general orientation (optional).
- *Springer Handbook of Robotics* — reference-depth, optional/commercial.

**Video**
- Boston Dynamics YouTube channel (capability showcases)
- IEEE Spectrum / The Robot Report YouTube channels

**Datasets** — see [DATASETS.md](../../DATASETS.md).

## 13. Best Practices

- Follow The Robot Report and IFR World Robotics reports quarterly/annually — the vendor landscape shifts fast; don't memorize, track.
- Distinguish vendor marketing from independent analysis (IEEE Spectrum, academic sources) especially for humanoid-robot timelines.
- Map every new robotics trend back to "what data does this create, and who needs a pipeline for it" — that's your professional lens.

## 14. Common Mistakes

- Assuming humanoid robots will replace AMRs/arms soon — ignores unit economics.
- Treating "robotics" as one market — the manufacturing, warehouse, and humanoid segments have wildly different maturity, buyers, and sales cycles.
- Underestimating regulatory friction (healthcare, drones, mining) as "just an engineering problem."
- Confusing AGV and AMR, or RaaS and leasing — precise vocabulary matters in interviews.

## 15. Completion Checklist

Before moving to Phase 02, confirm (mirrors the completion checklist in [.github/prompts/phase01-robotics-industry-overview.prompt.md](../../.github/prompts/phase01-robotics-industry-overview.prompt.md)):
- [ ] Can name major robot categories with an industry example each.
- [ ] Can explain AGV vs AMR vs cobot vs manipulator vs humanoid.
- [ ] Can describe robotics use in warehouse, healthcare, agriculture, mining, ports, airports.
- [ ] Understand 3+ business models incl. RaaS.
- [ ] Can name key vendors and open-source players.
- [ ] Can articulate 3 future trends.
- [ ] Vendor/market landscape table built (✅ done).
- [ ] Mermaid value-chain diagram produced (✅ done).
- [ ] Mapped data generation/consumption in one vertical (✅ done, warehouse).
- [ ] Mini project report + opportunity map saved to `docs/notes/` (✅ done).

---

### Files created this phase
- [scripts/phase01_landscape_analysis.py](../../scripts/phase01_landscape_analysis.py) — pandas landscape-analysis script (verified working).
- [datasets/samples/phase01_vendor_landscape.csv](../../datasets/samples/phase01_vendor_landscape.csv) — generated data.
- [assets/phase01_segment_landscape.png](../../assets/phase01_segment_landscape.png) — generated chart.
- [docs/notes/phase01-market-landscape-report.md](phase01-market-landscape-report.md) — mini project deliverable.
- [docs/notes/phase01-phase-notes.md](phase01-phase-notes.md) — filled phase notes.

---

### 🤔 Reflection Questions

1. Given your Azure/Databricks/ADF background, which single vertical (manufacturing, warehouse, agriculture, healthcare, mining, ports, airports) would you target first for a portfolio project, and why — based on data-pipeline familiarity, not hype?
2. Can you explain, in your own words to a non-technical person, why a RaaS business model requires the vendor to be good at data engineering, not just robotics?
3. Which of the "future trends" (embodied AI, sim-to-real, fleet learning) do you think will create the most *data engineering* jobs in the next 2-3 years, and why?
