# HARDWARE

Hardware is introduced **only in the later phases** (mainly Phase 23). Everything before that runs in **simulation + Docker**. Buy nothing until you reach the phase that needs it.

> Budget philosophy: **minimum viable hardware**. Start cheap, upgrade only when a project demands it.

---

## When You Actually Need Hardware

```mermaid
flowchart LR
    P05[Phase 05 Electronics] -->|cheap breadboard kit| K1[Starter Electronics Kit]
    P06[Phase 06 Embedded] -->|MCU + SBC| K2[ESP32 + Raspberry Pi]
    P07[Phase 07 Sensors] -->|a few sensors| K3[IMU, Ultrasonic, Camera]
    P23[Phase 23 Robot Build] -->|full robot| K4[Chassis + Motors + Driver]
```

- **Phases 01–04, 08–22:** no hardware required (simulation only).
- **Phase 05:** cheap electronics starter kit (breadboard, LEDs, resistors).
- **Phase 06–07:** ESP32, Raspberry Pi 5, a handful of sensors.
- **Phase 23:** full mobile robot build.

---

## Core Recommended Hardware (Minimum)

| Item | Purpose | Introduced |
|------|---------|-----------|
| **Raspberry Pi 5 (8 GB)** | Robot brain / edge compute | Phase 06 |
| **MicroSD card (64 GB, A2)** | Pi OS + storage | Phase 06 |
| **Regulated USB-C power supply (5V/5A)** | Reliable Pi power | Phase 06 |
| **Raspberry Pi Camera Module 3** *or* **USB webcam** | Vision | Phase 07 |
| **MPU6050 IMU** | Orientation / motion | Phase 07 |
| **HC-SR04 Ultrasonic** | Distance sensing | Phase 07 |
| **ESP32 dev board** | Microcontroller / micro-ROS | Phase 06 |
| **Arduino Uno/Nano** | Learn MCUs (concept only) | Phase 06 |
| **Breadboard(s)** | Prototyping | Phase 05 |
| **Jumper wires (M-M, M-F, F-F)** | Wiring | Phase 05 |
| **LEDs, resistors, push buttons** | First circuits | Phase 05 |
| **Multimeter** | Measure V / continuity | Phase 05 |
| **Motor driver (L298N or DRV8833/TB6612)** | Drive DC motors | Phase 23 |
| **Small DC motors (2×) with wheels** | Locomotion | Phase 23 |
| **Robot chassis kit (2WD/4WD)** | Robot body | Phase 23 |
| **Battery pack + holder** | Mobile power | Phase 23 |
| **Power bank (optional)** | Portable Pi power | Phase 23 |

Full purchasing detail with quantities and price bands is in [BOM.md](BOM.md).

---

## Optional Upgrades (later / advanced)

| Item | Adds | When |
|------|------|------|
| **RPLIDAR A1/C1** | 2D LiDAR for SLAM/Nav2 | After Phase 13 |
| **Intel RealSense D435i** | RGB-D depth | After Phase 12 |
| **Luxonis OAK-D** | On-camera AI (depth + inference) | After Phase 12 |
| **NVIDIA Jetson Orin Nano** | GPU edge AI (upgrade from Pi) | After Phase 17 |
| **Soldering iron kit** | Permanent connections | Phase 23 (optional) |
| **Bench power supply** | Safer power experiments | Phase 05 (optional) |
| **Logic analyzer / USB oscilloscope** | Debug signals/buses | Phase 08 (optional) |

> **Jetson is an upgrade, not a starting point.** Learn everything on the Raspberry Pi first, then move compute-heavy AI to Jetson if needed.

---

## Safety First

- Never exceed a component's rated voltage/current.
- Double-check polarity before powering on.
- Use a multimeter before connecting new circuits.
- Treat LiPo batteries with care (charging, storage, physical damage).
- Full safety guidance is generated in [Phase 05](.github/prompts/phase05-electronics-fundamentals.prompt.md) and [Phase 23](.github/prompts/phase23-hardware-implementation.prompt.md).

---

## Compute Alternatives (if you have no hardware yet)

- **Everything through Phase 22** works on a laptop with Docker.
- A machine with **16 GB RAM** is comfortable; **an NVIDIA GPU** helps for Phases 12/14/17 but is optional (ONNX Runtime CPU works).
- Cloud VMs (any provider) can substitute for a strong local machine for simulation.
