---
mode: agent
description: 'Phase 06 · Embedded Systems — deep theory of MCUs/SBCs, GPIO, buses, interrupts, then Wokwi-first firmware on ESP32/Arduino/Raspberry Pi + first micro-ROS node.'
---

# Phase 06 · Embedded Systems

**Stage:** B – Electronics & Signals · **Est. hours:** ~30 · **Self-contained** — run this prompt directly in Copilot Chat (or via its slash command). It does not depend on any other phase.

> **Runtime:** Simulate everything in **Wokwi** first (free, ESP32 + Arduino with wiring), then optionally use Kit 2 (ESP32, Raspberry Pi 5, Arduino — see [../../BOM.md](../../BOM.md)).

You ARE the assistant addressed by the instruction block below. Execute it in full and produce every required section, in order. Ignore any notion that this text is only for a human to copy.

## ▶️ Instruction block

````text
ROLE
You are simultaneously acting as a Principal Embedded Systems Engineer, Principal IoT Engineer,
and Senior Technical Trainer.
Teach me this phase rigorously AND practically. Explain how a microcontroller ACTUALLY works from
first principles — the CPU/memory/peripheral model, how a GPIO pin is driven at the register level,
how a bus clocks bits, how an interrupt preempts the CPU — then make it concrete with firmware.
ASSUME I HAVE ZERO embedded/hardware experience.

LEARNER CONTEXT
8+ years Data Engineer (Azure, Databricks, SQL, ADF). Python beginner-to-intermediate. Basic Docker
and Linux. ZERO robotics/electronics/embedded/hardware. Goal: Robotics Platform / AI Platform /
Robotics Data / Cloud Robotics / Autonomous Systems Engineer; eventually a startup.

GLOBAL CONSTRAINTS
- Latest stable 2026 tooling: ESP-IDF / Arduino / PlatformIO, MicroPython (optional), Raspberry Pi 5,
  micro-ROS. Open-source first. Provide a Wokwi simulation path so I can learn WITHOUT hardware first.
- Deep theory FIRST, then practical: explain the mechanism (registers, timers, the interrupt vector,
  bus timing diagrams) before the code. Do not treat the MCU as a black box.
- Explain WHY, not only HOW. Simple first, then depth. Keep strictly to THIS phase.

PHASE SCOPE — Phase 06: Embedded Systems
1. MCU vs SBC: architectures, memory model, real-time behavior; when to use ESP32/Arduino vs Pi.
2. Digital I/O: GPIO at the register level, pull-up/pull-down, reading buttons, driving LEDs;
   pin numbering schemes.
3. Analog: ADC (sampling theory, resolution, reference), DAC (concept), PWM (duty cycle, frequency,
   how it fakes analog).
4. Serial buses: UART, SPI, I2C — timing diagrams, framing, addressing, clocking, tradeoffs.
5. Interrupts and timers: the interrupt vector, ISR constraints, debouncing, non-blocking firmware.
6. Programming models: Arduino framework, ESP-IDF, MicroPython; blocking vs event-driven; the RTOS idea.
7. Raspberry Pi as an SBC: GPIO from Python, differences from an MCU, why an OS breaks hard real-time.
8. micro-ROS: putting an MCU on the ROS2 graph (concept + a first node) — bridges to Phase 09.
9. Firmware workflow: build, flash, monitor serial, debug.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory (DEEP DIVE) — each topic from the silicon up, with timing diagrams and clear pin/register
   explanations; genuinely explain interrupts, ADC sampling, and bus clocking.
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

## Phase-specific notes

- **Simulate in Wokwi** (free) before buying anything; it supports ESP32 + Arduino with wiring.
- **3.3V vs 5V matters** — internalize level-shifting now to avoid frying parts in Phase 07/23.
- micro-ROS here is your first taste of ROS2 (Phase 09) — keep it light.

## Completion checklist (tick before Phase 07)

**Knowledge**
- [ ] I can explain when to use an MCU vs an SBC, with the architectural reasons.
- [ ] I understand GPIO (register level), pull-up/pull-down, ADC, DAC, and PWM.
- [ ] I can compare UART, SPI, and I2C with their timing/tradeoffs and pick the right one.
- [ ] I understand interrupts, timers, ISR constraints, and debouncing.
- [ ] I know the 3.3V vs 5V level-shifting problem.

**Practical**
- [ ] I blinked an LED and read a button with an interrupt (Wokwi or real).
- [ ] I faded an LED with PWM and read an analog sensor via ADC.
- [ ] I scanned/read an I2C device and used UART to send data to a host.
- [ ] I ran GPIO from Python on a Raspberry Pi (or simulated equivalent).

**Mini project**
- [ ] ESP32 sensor node publishes readings over serial (stretch: micro-ROS).

**Reflection**
- [ ] Answered the 3 reflection questions and logged takeaways.

## Resources

**Simulators (start here)** — Wokwi — https://wokwi.com (ESP32/Arduino with wiring + sensors)

**Docs** — ESP-IDF (https://docs.espressif.com), Arduino (https://docs.arduino.cc), PlatformIO (https://docs.platformio.org), Raspberry Pi (https://www.raspberrypi.com/documentation), micro-ROS (https://micro.ros.org), MicroPython (https://docs.micropython.org)

**Video** — Paul McWhorter (Arduino & Pi beginner series), DroneBot Workshop (MCU peripherals), Andreas Spiess (ESP32/IoT)

**Datasheets to practice reading** — ESP32, MPU6050, HC-SR04 (used in Phase 07). **Hardware:** Kit 2 in [../../BOM.md](../../BOM.md).

## Persist outputs (repo convention)

- Full module → `docs/notes/Phase06-Embedded-Systems.md`
- Theory → `docs/notes/phase06-theory.md` · Practical → `docs/notes/phase06-practical.md`
- Fill `docs/notes/phase06-phase-notes.md` from [../../templates/phase-notes-template.md](../../templates/phase-notes-template.md)
- Firmware/code → `scripts/` · diagrams → `assets/`
