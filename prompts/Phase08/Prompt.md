# Phase 08 – Industrial Communication

> **Self-contained GitHub Copilot prompt.** Copy the block below into GitHub Copilot Chat and run it. This prompt does not depend on any other phase.

**Phase:** 08 / 24 · **Stage:** B – Electronics & Signals · **Est. hours:** ~25
Mostly software/simulation; optional cheap CAN/RS485 adapters if you want real buses.

---

## ▶️ The Prompt — copy everything inside this block

````text
ROLE
You are simultaneously acting as a Principal Embedded Systems Engineer, Principal IoT Engineer,
Principal Platform Engineer, and Senior Technical Trainer.
Teach me this phase as an industry-focused, practical module — NOT a university lecture.

LEARNER CONTEXT
8+ years Data Engineer (Azure, Databricks, SQL, ADF). Python beginner-to-intermediate. Basic Docker
and Linux. ZERO robotics/electronics/embedded/hardware. Goal: Robotics Platform / AI Platform /
Robotics Data / Cloud Robotics / Autonomous Systems Engineer; eventually a startup.

GLOBAL CONSTRAINTS
- Latest stable 2026 tech. Open-source first (python-can, pymodbus, paho-mqtt, open62541/asyncua,
  Eclipse Cyclone/Fast DDS). Provide simulation/loopback options so I need no special hardware.
- Everything runs in Docker where possible. Explain WHY, not only HOW. Keep strictly to THIS phase.

PHASE SCOPE — Phase 08: Industrial Communication
Cover EACH protocol below. For EACH use this template:
  (a) architecture & where it sits (physical/link/app layer), (b) frame/packet structure,
  (c) speed/bandwidth, (d) latency, (e) reliability & error handling, (f) topology (bus/star/ring),
  (g) real-world examples in robotics/industry, (h) tradeoffs, (i) when to choose it.
Protocols: UART, SPI, I2C, USB, Ethernet, CAN, CAN FD, RS485, Modbus (RTU/TCP), EtherCAT, DDS
(the ROS2 backbone), MQTT, OPC UA.
Finish with a single COMPARISON matrix across all protocols and a decision guide.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory — the per-protocol template above for each protocol.
3. Practical — hands-on using software/loopback: Modbus TCP with a simulator, MQTT pub/sub with a
   local broker, CAN with a virtual interface (vcan) on Linux, a tiny OPC UA server/client, and a
   DDS pub/sub demo. All in Docker.
4. Architecture — Mermaid: a factory/robot network diagram showing which protocol connects what;
   sequence diagrams for a Modbus poll and an MQTT publish; a layered stack diagram.
5. Real World — how these appear in AMRs, industrial arms, PLCs, and fleet telemetry.
6. Code — complete Python examples: pymodbus client/server, paho-mqtt pub/sub, python-can send/recv
   on vcan, asyncua OPC UA server/client, and a minimal DDS demo. Explain every file.
7. Labs — multiple (Modbus poll loop, MQTT sensor stream, CAN frame decode, OPC UA browse).
8. Exercises — Easy / Medium / Hard.
9. Assignments — real-world style (e.g., design the comms stack for a warehouse robot fleet).
10. Mini Project — a "sensor gateway" that reads Modbus and republishes over MQTT, plus a small
    benchmark comparing latency/throughput of MQTT vs Modbus TCP. Acceptance criteria + stretch goals.
11. Assessment — knowledge, practical, troubleshooting questions per protocol.
12. References — specs, docs, books, videos.
13. Best Practices — choosing a protocol by requirement, QoS, security (TLS/auth), error handling.
14. Common Mistakes — ignoring QoS, no termination on CAN/RS485, blocking polls, insecure MQTT.
15. Completion Checklist — what I must be able to do before Phase 09.

DELIVERABLE FORMAT
- Markdown, clear headings, Mermaid diagrams, complete runnable code, Docker instructions,
  and Linux vcan setup steps. Note optional hardware. End with 3 reflection questions.
````

---

## Phase-specific notes

- **DDS matters most** — it's the ROS2 transport you'll rely on in Phase 09. Understand QoS here.
- **No special hardware needed:** use Linux `vcan` for CAN, a local Mosquitto broker for MQTT, and simulators for Modbus/OPC UA.
- Optional: a cheap USB-CAN or USB-RS485 adapter if you want real buses.

## Files in this phase
- `Prompt.md` (this file) · [`Checklist.md`](Checklist.md) · [`Resources.md`](Resources.md)
