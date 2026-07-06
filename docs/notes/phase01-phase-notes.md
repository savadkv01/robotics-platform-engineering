# Phase Notes — Phase 01: Robotics Industry Overview

- **Date started:** 2026-07-04
- **Date completed:** 2026-07-04
- **Estimated hours / actual hours:** ~12 / _fill in actual_

## Key Concepts Learned
- Robot category taxonomy: manipulators, AMR/AGV, drones/UAV, legged, humanoid, cobots.
- Industry verticals and how robotics is applied in each (manufacturing, warehouse, agriculture, healthcare, mining, ports, airports).
- Business models: hardware+software, RaaS, data/services layer.
- Humanoid robotics landscape is early-stage; realistic timelines are longer than media hype suggests.
- The data/platform layer (fleet telemetry, digital twins, MLOps) is where a data-engineering background transfers most directly.

## Practical Work Done
- Built a vendor/segment landscape table (19 vendors, 8 segments) — see [phase01-market-landscape-report.md](phase01-market-landscape-report.md).
- Wrote and ran [scripts/phase01_landscape_analysis.py](../../scripts/phase01_landscape_analysis.py) (pandas) to summarize vendor counts and open-source share per segment.
- Exported a segment bar chart to [assets/phase01_segment_landscape.png](../../assets/phase01_segment_landscape.png).

## Diagrams Produced
- Robotics industry value-chain (Mermaid) — in the phase deliverable.
- Generic robot component view (Mermaid) — in the phase deliverable.
- Fleet-of-robots data-flow view (Mermaid) — in the phase deliverable.
- Opportunity map (Mermaid) — in [phase01-market-landscape-report.md](phase01-market-landscape-report.md).

## Mini Project
- **Repo/link:** [phase01-market-landscape-report.md](phase01-market-landscape-report.md)
- **What it does:** Market & vendor landscape report + opportunity map showing where data-engineering skills transfer into robotics.
- **Tradeoffs & decisions:** Kept the seed vendor dataset small (19 rows) for a fast first pass; flagged expansion to 50+ vendors with funding data as a stretch goal.

## Assessment Results
- Knowledge: _self-score after answering the phase assessment questions_
- Practical: _self-score after completing the labs_
- Troubleshooting: _self-score after the troubleshooting Q&A_

## Open Questions / To Revisit
- How fast will humanoid robot unit economics reach parity with AMRs for logistics use cases?
- Which cloud vendors (AWS/Azure/GCP) are investing most heavily in robotics-specific platform services, and how does that align with my existing Azure background?

## Links
- Prompt used: [.github/prompts/phase01-robotics-industry-overview.prompt.md](../../.github/prompts/phase01-robotics-industry-overview.prompt.md)
- References that helped: see the References section of the Phase 01 deliverable and the Resources section of the phase prompt.
