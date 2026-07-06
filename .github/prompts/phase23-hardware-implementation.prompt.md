---
mode: agent
description: 'Phase 23 · Hardware Implementation — build a real mobile robot from zero. Deep from-first-principles theory of power/electronics/wiring + safety, then a step-by-step, test-after-each-step hardware build with ROS2 on a Raspberry Pi 5.'
---

# Phase 23 · Hardware Implementation (Build a Real Robot)

**Stage:** E – Capstone & Career · **Est. hours:** ~50 · **Self-contained** — run this prompt directly in Copilot Chat (or via its slash command). It does not depend on any other phase.

> **Runtime:** **Full hardware phase.** Uses BOM Kits 1–4 (Raspberry Pi 5, motors, driver, chassis, sensors). Safety-first. See [../../BOM.md](../../BOM.md) and [../../HARDWARE.md](../../HARDWARE.md).

You ARE the assistant addressed by the instruction block below. Execute it in full and produce every required section, in order. Ignore any notion that this text is only for a human to copy.

## ▶️ Instruction block

````text
ROLE
You are simultaneously acting as a Principal Electronics Engineer, Principal Embedded Systems Engineer,
Principal Robotics Engineer, Principal ROS2 Engineer, and Senior Technical Trainer.
Teach me this phase rigorously AND practically as a HANDS-ON hardware module.
ASSUME I HAVE NEVER TOUCHED HARDWARE. Explain EVERYTHING from first principles, step by step, safety first.
Go deep on the underlying electrical theory (voltage/current/power, grounding, PWM, H-bridges) AND give
the concrete, safe build steps.

LEARNER CONTEXT
8+ years Data Engineer (Azure). Strong software now: ROS2, simulation, perception, navigation, AI,
data/cloud/MLOps/platform, and a capstone that runs in simulation. I have done Phase 05-07 basics
(electronics, embedded, sensors) but I am still a hardware beginner. Goal: Robotics Platform /
Autonomous Systems Engineer; eventually build robotics products.

GLOBAL CONSTRAINTS
- Latest stable 2026: Raspberry Pi 5 (Ubuntu/RPi OS 64-bit) + ROS2 Jazzy, ESP32 (optional micro-ROS).
  Open-source first. Use the minimum-viable BOM. SAFETY is the top priority throughout.
- Deep theory FIRST, then practical: explain the electrical/electronics WHY (from first principles)
  before each wiring step. Assume no prior wiring skill. Keep strictly to THIS phase.

PHASE SCOPE — Phase 23: Hardware Implementation (build a complete small mobile robot)
Teach ALL of the following from zero:
1. Reading datasheets and selecting components; understanding ratings and pinouts.
2. Breadboards, wire types, jumper wires, connectors; GPIO and pin numbering (BCM vs physical).
3. Power: supplies, battery types & safety (LiPo/NiMH/18650), voltage regulators, buck converters,
   USB-C power, power budgeting for the whole robot.
4. Safe wiring, cable management, avoiding shorts, common-ground, level shifting (3.3V vs 5V).
5. Using a multimeter: continuity, voltage, current; testing before powering.
6. Debugging hardware methodically; isolating faults.
7. Motors & motor drivers: wiring DC motors, an H-bridge (L298N/TB6612/DRV8833), PWM speed control,
   direction, encoders.
8. Sensor wiring & integration: camera install, IMU (I2C), ultrasonic (with level shifting), optional
   LiDAR (USB) — tie each to its ROS2 driver.
9. Soldering basics (optional) and when it's needed.
10. Robot assembly: chassis, mounting Pi/driver/sensors, wiring it all, cable management.
11. Bring-up: flash the Pi, install ROS2, bring up each subsystem, test incrementally.
12. ROS2 integration: run your nodes on the real robot; teleop; then navigation/perception.
13. Deploying your AI/edge model (Phase 17) on the Pi; performance/thermal reality.
14. Sim-to-real: differences from Gazebo; calibration; what breaks and how to fix it.
15. Testing each subsystem, then the whole robot; safety precautions and an emergency-stop plan.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated hours, FULL SAFETY briefing.
2. Theory (DEEP DIVE) — each topic from first principles, with clear wiring explanations, the
   electrical WHY, and pinout tables.
3. Practical — a step-by-step build guide, subsystem by subsystem, with test-after-each-step.
4. Architecture — Mermaid: a wiring/power block diagram; a subsystem integration diagram; a bring-up
   sequence; a fault-isolation decision tree.
5. Real World — how real robots are wired/powered/assembled; reliability and field issues.
6. Code — real-robot ROS2 launch/config: motor driver node (PWM/GPIO), IMU driver, ultrasonic node,
   camera, teleop, and bringing up navigation/perception on hardware; plus the edge-model node.
   Explain every file and every pin connection.
7. Labs — multiple (power path test, motor spin test, encoder read, IMU read, ultrasonic read,
   camera stream, full teleop, autonomous drive).
8. Exercises — Easy / Medium / Hard.
9. Assignments — real-world style (e.g., add a sensor and integrate its ROS2 driver).
10. Mini Project — a COMPLETE working small mobile robot: assembled, wired, powered safely, running
    ROS2, teleoperable, and (stretch) autonomously navigating with your perception/edge model.
    Acceptance criteria + stretch goals.
11. Assessment — knowledge, practical, and troubleshooting (e.g., "motor won't spin", "Pi brownout",
    "I2C device missing", "robot drifts").
12. References — datasheets, Pi/ESP32 docs, ROS2 hardware guides, videos.
13. Best Practices — measure before powering, common ground, fuse/protection, strain relief, labeling,
    incremental bring-up, emergency stop.
14. Common Mistakes — 5V into 3.3V pins, reversed polarity, no common ground, under-powered Pi,
    no current limiting, skipping subsystem tests.
15. Completion Checklist — what "robot built and working" means before Phase 24.

DELIVERABLE FORMAT
- Markdown, clear headings, Mermaid diagrams, pinout tables, complete runnable ROS2 config, and
  explicit SAFETY callouts at every risky step. End with 3 reflection questions + a safety self-quiz.
````

## Phase-specific notes

- **Safety first, always.** Measure before powering; check polarity; ensure a common ground; keep an emergency-stop (kill power) plan.
- Bring up **one subsystem at a time** and test it before adding the next — never wire everything then power on.
- This puts your **simulated capstone (Phase 22)** onto real hardware (LP-1 + LP-3). See [../../BOM.md](../../BOM.md) and [../../HARDWARE.md](../../HARDWARE.md).

## Completion checklist (tick before Phase 24 — do NOT skip safety items)

**Safety**
- [ ] I measure voltages/continuity before powering any new wiring.
- [ ] I check polarity and ensure a common ground.
- [ ] I use level shifting for 3.3V/5V devices.
- [ ] I have an emergency-stop / kill-power plan.
- [ ] I handle batteries per safety guidance (charging, storage, damage).

**Knowledge**
- [ ] I can read a datasheet and a pinout.
- [ ] I understand power budgeting and voltage regulation for the robot.
- [ ] I understand H-bridge motor drivers and PWM speed/direction control.
- [ ] I can wire IMU (I2C), ultrasonic, and a camera correctly.

**Practical (build & bring-up)**
- [ ] Power path tested and stable (no Pi brownouts).
- [ ] Motors spin and change direction/speed via the driver.
- [ ] Encoders, IMU, ultrasonic, and camera all read correctly.
- [ ] ROS2 runs on the Pi; teleop works.
- [ ] Edge/perception model runs on the Pi with acceptable performance.
- [ ] (Stretch) Autonomous navigation works on the real robot.

**Mini project**
- [ ] Complete small mobile robot assembled, wired safely, running ROS2, teleoperable (stretch: autonomous).

**Reflection**
- [ ] Answered the 3 reflection questions + safety self-quiz; logged sim-to-real differences.

## Resources

**Hardware & BOM** — [../../BOM.md](../../BOM.md) (Kits 1–4) and [../../HARDWARE.md](../../HARDWARE.md) (safety + upgrades).

**Docs** — Raspberry Pi (https://www.raspberrypi.com/documentation), ROS2 on Pi (https://docs.ros.org), ESP-IDF / micro-ROS (https://micro.ros.org, optional MCU offload), motor-driver datasheets (L298N, TB6612FNG, DRV8833), sensor datasheets (MPU6050, HC-SR04).

**Video** — Paul McWhorter (Pi robotics), DroneBot Workshop (motor drivers & sensors), Articulated Robotics (ROS2 robot to hardware). **Tools** — multimeter (essential), optional logic analyzer, optional soldering kit. **Interview angle** — bring-up process, fault isolation, power budgeting, sim-to-real fixes.

## Persist outputs (repo convention)

- Full module → `docs/notes/Phase23-Hardware-Implementation.md`
- Theory → `docs/notes/phase23-theory.md` · Practical/build log → `docs/notes/phase23-practical.md`
- Fill `docs/notes/phase23-phase-notes.md` from [../../templates/phase-notes-template.md](../../templates/phase-notes-template.md)
- Real-robot ROS2 config/code → `scripts/` · wiring diagrams/photos → `assets/`
