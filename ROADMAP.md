# ROADMAP

The journey from **Data Engineer** to **Robotics Platform Engineer**, expressed as 24 focused phases across five stages. Each phase has a self-contained Copilot prompt under [.github/prompts/](.github/prompts/).

---

## Stage A — Foundations (Phases 01–04)

Build the mental model and the software toolchain. No hardware, no robotics jargon overload — just the industry landscape, the *practical* math, Python for robotics, and a rock-solid Linux + Docker workflow that everything else runs on.

- **Phase 01 – Robotics Industry Overview**
- **Phase 02 – Engineering Mathematics**
- **Phase 03 – Python for Robotics**
- **Phase 04 – Linux & Docker**

## Stage B — Electronics, Embedded & Signals (Phases 05–08)

Close the biggest gap for a data engineer: physical hardware, from zero. Still mostly simulation and cheap components. Learn how electrons, microcontrollers, sensors, and industrial buses actually work.

- **Phase 05 – Electronics Fundamentals**
- **Phase 06 – Embedded Systems**
- **Phase 07 – Sensors & Perception**
- **Phase 08 – Industrial Communication**

## Stage C — The Robotics Core (Phases 09–14)

The heart of modern robotics — all in simulation. ROS2, robot modeling, Gazebo/Isaac, computer vision, navigation, and AI. By the end you can build an autonomous robot entirely in Docker + simulation.

- **Phase 09 – ROS2 Deep Dive**
- **Phase 10 – Robot Modeling**
- **Phase 11 – Simulation**
- **Phase 12 – Computer Vision**
- **Phase 13 – Navigation**
- **Phase 14 – AI for Robotics**

## Stage D — Platform, Data & Cloud (Phases 15–20)

Where your data-engineering background becomes a superpower. Turn robots into a fleet: data pipelines, cloud/edge, model optimization, MLOps, platform engineering, and enterprise architecture.

- **Phase 15 – Robotics Data Engineering**
- **Phase 16 – Cloud Robotics**
- **Phase 17 – Edge AI**
- **Phase 18 – MLOps**
- **Phase 19 – Platform Engineering**
- **Phase 20 – Enterprise Robotics Architecture**

## Stage E — Capstone, Hardware & Career (Phases 21–24)

Design and build a complete platform, put it on real hardware, and package everything for the job market or a startup.

- **Phase 21 – Capstone Design**
- **Phase 22 – Capstone Implementation**
- **Phase 23 – Hardware Implementation**
- **Phase 24 – Career Preparation**

---

## Dependency Flow

```mermaid
flowchart TD
    subgraph A[Stage A · Foundations]
        P01[01 Industry] --> P02[02 Math] --> P03[03 Python] --> P04[04 Linux+Docker]
    end
    subgraph B[Stage B · Electronics & Signals]
        P05[05 Electronics] --> P06[06 Embedded] --> P07[07 Sensors] --> P08[08 Comms]
    end
    subgraph C[Stage C · Robotics Core]
        P09[09 ROS2] --> P10[10 Modeling] --> P11[11 Simulation]
        P11 --> P12[12 Vision] --> P13[13 Navigation] --> P14[14 AI]
    end
    subgraph D[Stage D · Platform & Cloud]
        P15[15 Data Eng] --> P16[16 Cloud] --> P17[17 Edge AI]
        P17 --> P18[18 MLOps] --> P19[19 Platform] --> P20[20 Enterprise Arch]
    end
    subgraph E[Stage E · Capstone & Career]
        P21[21 Capstone Design] --> P22[22 Capstone Build]
        P22 --> P23[23 Hardware] --> P24[24 Career]
    end
    A --> B --> C --> D --> E
```

---

## Large Projects That Span Phases

- **Autonomous Mobile Robot (AMR)** — begins in Phase 09, matures through 10–14, deployed in 22–23.
- **Fleet Data Platform** — begins in Phase 15, extended in 16, 18, 19.
- **Enterprise Capstone Platform** — designed in 21, implemented in 22, hardware in 23.

See [PROJECTS.md](PROJECTS.md) for the full project catalog.

---

## Sequencing Rules

- **Do the phases in order.** Later phases assume earlier competencies.
- **Simulation before hardware.** Do not buy hardware until Phase 23 (Phase 05–07 use only cheap breadboard parts).
- **Each phase ends** with Exercises → Assignments → Mini Project → Assessment → Completion Checklist.
