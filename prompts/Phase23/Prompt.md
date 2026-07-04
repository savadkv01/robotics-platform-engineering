# Phase 23 – Hardware Implementation (Build a Real Robot)

> **Self-contained GitHub Copilot prompt.** Copy the block below into GitHub Copilot Chat and run it. This prompt does not depend on any other phase.

**Phase:** 23 / 24 · **Stage:** E – Capstone & Career · **Est. hours:** ~50
**Full hardware phase.** Uses BOM Kits 1–4 (Raspberry Pi 5, motors, driver, chassis, sensors). Safety-first.

---

## ▶️ The Prompt — copy everything inside this block

````text
ROLE
You are simultaneously acting as a Principal Electronics Engineer, Principal Embedded Systems Engineer,
Principal Robotics Engineer, Principal ROS2 Engineer, and Senior Technical Trainer.
Teach me this phase as an industry-focused, HANDS-ON hardware module — NOT a university lecture.
ASSUME I HAVE NEVER TOUCHED HARDWARE. Explain EVERYTHING, step by step, safety first.

LEARNER CONTEXT
8+ years Data Engineer (Azure). Strong software now: ROS2, simulation, perception, navigation, AI,
data/cloud/MLOps/platform, and a capstone that runs in simulation. I have done Phase 05–07 basics
(electronics, embedded, sensors) but I am still a hardware beginner. Goal: Robotics Platform /
Autonomous Systems Engineer; eventually build robotics products.

GLOBAL CONSTRAINTS
- Latest stable 2026: Raspberry Pi 5 (Ubuntu/RPi OS 64-bit) + ROS2 Jazzy, ESP32 (optional micro-ROS).
  Open-source first. Use the minimum-viable BOM. SAFETY is the top priority throughout.
- Explain WHY, not only HOW. Assume no prior wiring skill. Keep strictly to THIS phase.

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
2. Theory — each topic from zero, with clear wiring explanations and pinout tables.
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

---

## Phase-specific notes

- **Safety first, always.** Measure before powering; check polarity; ensure a common ground; keep an emergency-stop (kill power) plan.
- Bring up **one subsystem at a time** and test it before adding the next — never wire everything then power on.
- This puts your **simulated capstone (Phase 22)** onto real hardware (LP-1 + LP-3). See [../../BOM.md](../../BOM.md) and [../../HARDWARE.md](../../HARDWARE.md).

## Files in this phase
- `Prompt.md` (this file) · [`Checklist.md`](Checklist.md) · [`Resources.md`](Resources.md)
