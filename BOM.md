# BOM — Bill of Materials

Minimum-viable purchasing list. **Buy nothing until the phase that needs it.** Prices are rough 2026 global bands in USD and vary by region/vendor — treat as indicative, not exact.

Legend: 🟢 Core (buy) · 🔵 Optional · 🟣 Upgrade

---

## Kit 1 — Electronics Starter (Phase 05)

| Item | Qty | Band (USD) | Priority | Notes |
|------|----:|-----------:|:--------:|-------|
| Breadboard (830-point) | 2 | 6–12 | 🟢 | Get two. |
| Jumper wires (M-M, M-F, F-F packs) | 1 set | 6–10 | 🟢 | ~120 wires. |
| Assorted resistors kit | 1 | 8–12 | 🟢 | Include 220Ω, 330Ω, 1kΩ, 10kΩ. |
| LEDs (assorted) | 1 pack | 5–8 | 🟢 | |
| Push buttons (tactile) | 10 | 4–6 | 🟢 | |
| Capacitors kit (ceramic + electrolytic) | 1 | 8–12 | 🟢 | |
| Diodes (1N4007) + a few MOSFETs/transistors | 1 pack | 6–10 | 🟢 | 2N2222, IRLZ44N, etc. |
| **Digital multimeter** | 1 | 15–35 | 🟢 | Essential. |
| Bench/USB power supply | 1 | 25–60 | 🔵 | Safer than batteries early on. |
| Small buzzer | 1 | 2–4 | 🔵 | |

**Kit 1 core subtotal:** ~$60–110

---

## Kit 2 — Compute & MCU (Phase 06)

| Item | Qty | Band (USD) | Priority | Notes |
|------|----:|-----------:|:--------:|-------|
| **Raspberry Pi 5 (8 GB)** | 1 | 80–100 | 🟢 | Robot brain. |
| Official active cooler / case | 1 | 10–20 | 🟢 | Pi 5 runs hot. |
| MicroSD 64 GB A2 | 1 | 8–15 | 🟢 | |
| USB-C PD supply (5V/5A, 27W) | 1 | 12–20 | 🟢 | Use the rated Pi 5 supply. |
| **ESP32 dev board** | 1–2 | 6–12 ea | 🟢 | Wi-Fi/BLE + micro-ROS. |
| Arduino Uno/Nano (clone ok) | 1 | 8–20 | 🟢 | Learn MCUs. |
| USB cables (data-capable) | 2 | 5–10 | 🟢 | Verify data, not charge-only. |

**Kit 2 core subtotal:** ~$130–190

---

## Kit 3 — Sensors (Phase 07)

| Item | Qty | Band (USD) | Priority | Notes |
|------|----:|-----------:|:--------:|-------|
| **MPU6050 IMU** | 1 | 3–6 | 🟢 | 6-axis. |
| **HC-SR04 Ultrasonic** | 1–2 | 2–4 ea | 🟢 | Use a level shifter/divider for 5V→3.3V. |
| **Raspberry Pi Camera Module 3** | 1 | 25–35 | 🟢 | Or a USB webcam (10–25). |
| Logic level shifter | 1 | 3–6 | 🟢 | For 5V/3.3V devices. |
| DHT22 temp/humidity | 1 | 4–8 | 🔵 | |
| Encoders (with motors) | — | — | 🟢 | Included in chassis kits often. |

**Kit 3 core subtotal:** ~$35–55

---

## Kit 4 — Robot Build (Phase 23)

| Item | Qty | Band (USD) | Priority | Notes |
|------|----:|-----------:|:--------:|-------|
| 2WD/4WD robot chassis kit (motors+wheels+encoders) | 1 | 15–40 | 🟢 | |
| Motor driver (L298N or TB6612/DRV8833) | 1 | 4–10 | 🟢 | TB6612 more efficient. |
| Battery holder + rechargeable cells (or LiPo + BMS) | 1 | 10–25 | 🟢 | Follow battery safety. |
| DC-DC buck converter (to 5V) | 1 | 4–8 | 🟢 | Clean Pi power. |
| Power bank (optional Pi power) | 1 | 15–30 | 🔵 | |
| Standoffs, screws, zip ties, velcro | 1 set | 6–12 | 🟢 | Assembly + cable mgmt. |
| Soldering iron kit | 1 | 20–40 | 🔵 | Optional but handy. |

**Kit 4 core subtotal:** ~$45–100

---

## Optional Upgrades

| Item | Band (USD) | Priority | When |
|------|-----------:|:--------:|------|
| RPLIDAR A1/C1 | 90–120 | 🟣 | After Phase 13 (SLAM/Nav2) |
| Intel RealSense D435i | 250–350 | 🟣 | After Phase 12 |
| Luxonis OAK-D (Lite) | 150–250 | 🟣 | After Phase 12 |
| NVIDIA Jetson Orin Nano dev kit | 250–500 | 🟣 | After Phase 17 |
| USB logic analyzer | 10–30 | 🔵 | Phase 08 debugging |

---

## Budget Summary

| Tier | Approx Total (USD) |
|------|-------------------:|
| **Bare minimum (Kits 1–4 core)** | **~$270–460** |
| + Common optionals | +$60–150 |
| + LiDAR/Depth/Jetson upgrades | +$300–900 |

> You can complete **Phases 01–22 with $0 hardware** using simulation + Docker. Hardware spend is concentrated in Phases 05–07 and 23.
