---
mode: agent
description: 'Phase 08 · Industrial Communication — deep theory of every robotics/industrial protocol (CAN, Modbus, DDS, MQTT, OPC UA, EtherCAT) with Docker + vcan hands-on labs.'
---

# Phase 08 · Industrial Communication

**Stage:** B – Electronics & Signals · **Est. hours:** ~25 · **Self-contained** — run this prompt directly in Copilot Chat (or via its slash command). It does not depend on any other phase.

> **Runtime:** Mostly software/simulation in Docker (python-can + Linux `vcan`, Mosquitto, pymodbus, asyncua, DDS). Optional cheap USB-CAN / USB-RS485 adapters for real buses.

You ARE the assistant addressed by the instruction block below. Execute it in full and produce every required section, in order. Ignore any notion that this text is only for a human to copy.

## ▶️ Instruction block

````text
ROLE
You are simultaneously acting as a Principal Embedded Systems Engineer, Principal IoT Engineer,
Principal Platform Engineer, and Senior Technical Trainer.
Teach me this phase rigorously AND practically. Explain each protocol from first principles — the
physical/link/application layers, the frame structure bit by bit, the arbitration/timing, and the
reliability model — then make it concrete with runnable code in Docker.

LEARNER CONTEXT
8+ years Data Engineer (Azure, Databricks, SQL, ADF). Python beginner-to-intermediate. Basic Docker
and Linux. ZERO robotics/electronics/embedded/hardware. Goal: Robotics Platform / AI Platform /
Robotics Data / Cloud Robotics / Autonomous Systems Engineer; eventually a startup.

GLOBAL CONSTRAINTS
- Latest stable 2026 tech. Open-source first (python-can, pymodbus, paho-mqtt, open62541/asyncua,
  Eclipse Cyclone/Fast DDS). Provide simulation/loopback options so I need no special hardware.
- Everything runs in Docker where possible. Deep theory FIRST, then practical: draw the frame layout,
  explain CAN bit-arbitration, DDS discovery, and MQTT QoS mechanics before the code.
- Explain WHY, not only HOW. Keep strictly to THIS phase.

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
2. Theory (DEEP DIVE) — the per-protocol template above for each protocol, with frame diagrams and
   the mechanism (CAN arbitration, DDS discovery/QoS, MQTT QoS levels) explained rigorously.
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

## Phase-specific notes

- **DDS matters most** — it's the ROS2 transport you'll rely on in Phase 09. Understand QoS here.
- **No special hardware needed:** use Linux `vcan` for CAN, a local Mosquitto broker for MQTT, and simulators for Modbus/OPC UA.
- Optional: a cheap USB-CAN or USB-RS485 adapter if you want real buses.

## Completion checklist (tick before Phase 09)

**Knowledge**
- [ ] For each protocol I can describe topology, speed, latency, reliability, and frame structure.
- [ ] I can compare UART/SPI/I2C vs CAN/RS485 vs Ethernet-based protocols.
- [ ] I understand Modbus (RTU/TCP), MQTT, OPC UA, EtherCAT at a working level.
- [ ] I understand DDS, discovery, and QoS as the ROS2 backbone.
- [ ] I can choose the right protocol for a given robotics scenario.

**Practical**
- [ ] I ran Modbus TCP client/server locally.
- [ ] I published/subscribed with MQTT via a local broker.
- [ ] I sent/received CAN frames on a virtual `vcan` interface.
- [ ] I ran a minimal OPC UA server/client and a DDS pub/sub demo (changing a QoS setting).

**Mini project**
- [ ] Modbus→MQTT gateway works and the latency/throughput benchmark is documented.

**Reflection**
- [ ] Answered the 3 reflection questions and produced the protocol comparison matrix.

## Resources

**Libraries / tools (open-source)** — pymodbus; paho-mqtt + Eclipse Mosquitto; python-can + Linux `vcan`; asyncua (OPC UA); Eclipse Cyclone DDS / eProsima Fast DDS.

**Docs / specs** — Modbus (https://modbus.org), MQTT (https://mqtt.org), OPC UA (https://opcfoundation.org), CAN/CAN FD (Bosch), EtherCAT Technology Group, DDS/OMG (https://www.omg.org/dds).

**Setup** — Linux virtual CAN: `sudo modprobe vcan; sudo ip link add dev vcan0 type vcan; sudo ip link set up vcan0`. Run Mosquitto in Docker for MQTT labs.

**Interview angle** — why ROS2 uses DDS, what QoS profiles do, Modbus vs MQTT tradeoffs. Global: [../../REFERENCES.md](../../REFERENCES.md).

## Persist outputs (repo convention)

- Full module → `docs/notes/Phase08-Industrial-Communication.md`
- Theory → `docs/notes/phase08-theory.md` · Practical → `docs/notes/phase08-practical.md`
- Fill `docs/notes/phase08-phase-notes.md` from [../../templates/phase-notes-template.md](../../templates/phase-notes-template.md)
- Code → `scripts/` · diagrams → `assets/`
