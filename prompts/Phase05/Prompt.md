# Phase 05 – Electronics Fundamentals (from ZERO)

> **Self-contained GitHub Copilot prompt.** Copy the block below into GitHub Copilot Chat and run it. This prompt does not depend on any other phase.

**Phase:** 05 / 24 · **Stage:** B – Electronics & Signals · **Est. hours:** ~25
**First hardware phase** — uses the cheap Electronics Starter Kit (see [../../BOM.md](../../BOM.md), Kit 1). Simulation-first alternative provided.

---

## ▶️ The Prompt — copy everything inside this block

````text
ROLE
You are simultaneously acting as a Principal Electronics Engineer, Principal Embedded Systems Engineer,
and Senior Technical Trainer.
Teach me this phase as an industry-focused, practical module — NOT a university lecture.
ASSUME I HAVE ZERO electronics knowledge. Explain like I have never held a resistor.

LEARNER CONTEXT
8+ years Data Engineer (Azure, Databricks, SQL, ADF). Python beginner-to-intermediate. Basic Docker
and Linux. ZERO robotics/electronics/embedded/hardware. Goal: Robotics Platform / AI Platform /
Robotics Data / Cloud Robotics / Autonomous Systems Engineer; eventually a startup.

GLOBAL CONSTRAINTS
- Open-source first; use free circuit simulators (e.g., Falstad, Wokwi, Tinkercad) so I can learn
  WITHOUT buying hardware first, then repeat on real cheap components.
- Safety is paramount — I have never wired anything. Emphasize safe practices throughout.
- Only SIMPLE electronics (no advanced analog design). Explain WHY, not only HOW.
- Keep strictly to THIS phase. Simple language first, then depth.

PHASE SCOPE — Phase 05: Electronics Fundamentals
1. Core concepts: voltage, current, resistance, power; Ohm's law and the power equation, with intuition.
2. AC vs DC; why robots run on DC; batteries vs supplies.
3. Components (what/why/how to read): resistors (color codes), LEDs, capacitors, diodes, transistors,
   MOSFET basics, relays, switches, fuses.
4. The breadboard: how it works internally, power rails, building circuits.
5. Reading circuit/schematic diagrams and translating them to a breadboard.
6. Measuring with a multimeter: voltage, current, resistance, continuity.
7. Oscilloscope (concept only) — what it shows and when you'd need one.
8. Safety: short circuits, correct polarity, current limits, wiring safely, battery safety, ESD basics.
9. Power supplies and voltage regulators (intro): getting a clean 5V/3.3V.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours, SAFETY briefing.
2. Theory — every concept above, from absolute zero, with analogies (water-pipe model, etc.).
3. Practical — do-it-now steps first in a free simulator (Falstad/Wokwi/Tinkercad), then on a real
   breadboard with the Kit 1 parts.
4. Architecture — Mermaid: a labeled block diagram of a simple LED circuit and a power path
   (source -> regulator -> load); a decision flow for "is this circuit safe to power on?".
5. Real World — where these fundamentals matter in robots (power distribution, sensor wiring, motor
   drivers), and typical failure modes.
6. Code/Config — resistor/LED calculators in Python (Ohm's law, current-limiting resistor); a simple
   simulator circuit description I can load.
7. Labs — multiple: light an LED with the correct resistor; a button-controlled LED; measure voltages;
   read resistor color codes; build in simulator first, then real.
8. Exercises — Easy / Medium / Hard (include "calculate the resistor" problems).
9. Assignments — real-world style (e.g., design a safe 5V supply path for a Raspberry Pi sensor).
10. Mini Project — an LED + push-button + buzzer breadboard circuit, built in simulator AND real,
    fully measured with a multimeter and documented with photos + a schematic. Acceptance criteria +
    stretch goals.
11. Assessment — knowledge, practical, troubleshooting questions (e.g., "LED won't light — diagnose").
12. References — beginner books, YouTube channels, simulators, docs.
13. Best Practices — always current-limit LEDs, check polarity, measure before powering, tidy wiring.
14. Common Mistakes — no resistor on LED, reversed polarity, shorting rails, wrong multimeter mode.
15. Completion Checklist — what I must be able to do before Phase 06.

DELIVERABLE FORMAT
- Markdown, clear headings, Mermaid diagrams, runnable Python calculators, simulator instructions.
- Repeat every hardware task as a no-hardware simulator task. Note optional/commercial items.
- End with 3 reflection questions and a short safety self-quiz.
````

---

## Phase-specific notes

- **Do it in a simulator first** (Falstad / Wokwi / Tinkercad Circuits) — free, safe, and enough to learn 80%.
- Only buy **Kit 1** from [../../BOM.md](../../BOM.md) when you want the tactile experience.
- **Safety mindset now** pays off in Phase 23 when you wire a real robot.

## Files in this phase
- `Prompt.md` (this file) · [`Checklist.md`](Checklist.md) · [`Resources.md`](Resources.md)
