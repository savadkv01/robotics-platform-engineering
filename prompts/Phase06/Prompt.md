# Phase 06 – Embedded Systems

> **Self-contained GitHub Copilot prompt.** Copy the block below into GitHub Copilot Chat and run it. This prompt does not depend on any other phase.

**Phase:** 06 / 24 · **Stage:** B – Electronics & Signals · **Est. hours:** ~30
Uses Kit 2 (ESP32, Raspberry Pi 5, Arduino) — but everything can be simulated first in **Wokwi**.

---

## ▶️ The Prompt — copy everything inside this block

````text
ROLE
You are simultaneously acting as a Principal Embedded Systems Engineer, Principal IoT Engineer,
and Senior Technical Trainer.
Teach me this phase as an industry-focused, practical module — NOT a university lecture.
ASSUME I HAVE ZERO embedded/hardware experience.

LEARNER CONTEXT
8+ years Data Engineer (Azure, Databricks, SQL, ADF). Python beginner-to-intermediate. Basic Docker
and Linux. ZERO robotics/electronics/embedded/hardware. Goal: Robotics Platform / AI Platform /
Robotics Data / Cloud Robotics / Autonomous Systems Engineer; eventually a startup.

GLOBAL CONSTRAINTS
- Latest stable 2026 tooling: ESP-IDF / Arduino / PlatformIO, MicroPython (optional), Raspberry Pi 5,
  micro-ROS. Open-source first. Provide a Wokwi simulation path so I can learn WITHOUT hardware first.
- Explain WHY, not only HOW. Simple first, then depth. Keep strictly to THIS phase.

PHASE SCOPE — Phase 06: Embedded Systems
1. Microcontroller (MCU) vs Single-Board Computer (SBC): when to use ESP32/Arduino vs Raspberry Pi.
2. Digital I/O: GPIO, pull-up/pull-down, reading buttons, driving LEDs; pin numbering schemes.
3. Analog: ADC (reading sensors), DAC (concept), PWM (LED dimming, servo/motor speed).
4. Serial buses: UART, SPI, I2C — how each works, wiring, addressing, tradeoffs, when to use which.
5. Interrupts and timers: responsive, non-blocking firmware; debouncing.
6. Programming models: Arduino framework, ESP-IDF, MicroPython; blocking vs event-driven.
7. Raspberry Pi as an SBC: GPIO from Python, differences from an MCU, real-time limitations.
8. micro-ROS: putting an MCU on the ROS2 graph (concept + a first node) — bridges to Phase 09.
9. Firmware workflow: build, flash, monitor serial, debug.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory — each topic explained from zero, with clear wiring/pin explanations.
3. Practical — do it in Wokwi first, then on real ESP32/Arduino/Raspberry Pi.
4. Architecture — Mermaid: a block diagram of an MCU-based sensor node; a sequence diagram of an
   interrupt-driven read; an I2C/SPI/UART comparison diagram.
5. Real World — how MCUs and SBCs split responsibilities in real robots (real-time control vs compute).
6. Code — complete firmware examples (Arduino/ESP-IDF or MicroPython) for GPIO, PWM, ADC, I2C, UART;
   a Raspberry Pi Python GPIO example; and a first micro-ROS node. Explain every file and every pin.
7. Labs — multiple (blink+button with interrupt, PWM LED fade, read an analog sensor, I2C scan,
   UART echo, publish a value over serial/micro-ROS).
8. Exercises — Easy / Medium / Hard.
9. Assignments — real-world style (e.g., build a debounced button counter; a PWM servo sweep).
10. Mini Project — an ESP32 sensor node that reads a sensor and publishes readings over serial (and,
    stretch, via micro-ROS) to a host. Acceptance criteria + stretch goals.
11. Assessment — knowledge, practical, troubleshooting questions (e.g., "I2C device not detected").
12. References — datasheets to read, docs, books, videos.
13. Best Practices — non-blocking code, debouncing, pin planning, power/level-shifting (3.3V vs 5V).
14. Common Mistakes — 5V into 3.3V pins, floating inputs, blocking delays, wrong I2C address.
15. Completion Checklist — what I must be able to do before Phase 07.

DELIVERABLE FORMAT
- Markdown, clear headings, Mermaid diagrams, complete firmware code, Wokwi links/instructions.
- Note anything optional/commercial. End with 3 reflection questions.
````

---

## Phase-specific notes

- **Simulate in Wokwi** (free) before buying anything; it supports ESP32 + Arduino with wiring.
- **3.3V vs 5V matters** — internalize level-shifting now to avoid frying parts in Phase 07/23.
- micro-ROS here is your first taste of ROS2 (Phase 09) — keep it light.

## Files in this phase
- `Prompt.md` (this file) · [`Checklist.md`](Checklist.md) · [`Resources.md`](Resources.md)
