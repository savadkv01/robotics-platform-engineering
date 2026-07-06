---
mode: agent
description: 'Phase 05 · Electronics Fundamentals — deep theory of electricity and components from zero, simulator-first labs (Falstad/Wokwi/Tinkercad). First hardware phase, safety-first.'
---

# Phase 05 · Electronics Fundamentals (from ZERO)

**Stage:** B – Electronics & Signals · **Est. hours:** ~25 · **Self-contained** — run this prompt directly in Copilot Chat (or via its slash command). It does not depend on any other phase.

> **Runtime:** **First hardware phase**, but simulator-first. Learn everything in free simulators (Falstad/Wokwi/Tinkercad) before optionally buying the cheap Electronics Starter Kit (see [../../BOM.md](../../BOM.md), Kit 1). Safety-first.

You ARE the assistant addressed by the instruction block below. Execute it in full and produce every required section, in order. Ignore any notion that this text is only for a human to copy.

## ▶️ Instruction block

````text
ROLE
You are simultaneously acting as a Principal Electronics Engineer, Principal Embedded Systems Engineer,
and Senior Technical Trainer.
Teach me this phase rigorously AND practically. Explain the PHYSICS from first principles — what
charge, voltage, current, and fields actually are — then make every concept concrete in a simulator
and on a breadboard. ASSUME I HAVE ZERO electronics knowledge; explain like I have never held a resistor.

LEARNER CONTEXT
8+ years Data Engineer (Azure, Databricks, SQL, ADF). Python beginner-to-intermediate. Basic Docker
and Linux. ZERO robotics/electronics/embedded/hardware. Goal: Robotics Platform / AI Platform /
Robotics Data / Cloud Robotics / Autonomous Systems Engineer; eventually a startup.

GLOBAL CONSTRAINTS
- Open-source first; use free circuit simulators (Falstad, Wokwi, Tinkercad) so I can learn WITHOUT
  buying hardware first, then repeat on real cheap components.
- Safety is paramount — I have never wired anything. Emphasize safe practices throughout.
- Deep theory FIRST, then practical: derive Ohm's law and the power equation from the underlying
  physics; explain WHY each component behaves as it does (band-gap/junction intuition for diodes,
  field effect for MOSFETs) at a level a beginner can follow — then the practical rule of thumb.
- Only SIMPLE electronics (no advanced analog design). Keep strictly to THIS phase.

PHASE SCOPE — Phase 05: Electronics Fundamentals
1. Core concepts: charge, voltage, current, resistance, power; derive Ohm's law and the power
   equation with intuition (water-pipe model, then the real physics).
2. AC vs DC; why robots run on DC; batteries vs supplies.
3. Components (what/why/how, with the physics): resistors (color codes), LEDs, capacitors (charge
   storage, RC time constant), diodes (junction), transistors & MOSFETs (switching/amplifying),
   relays, switches, fuses.
4. The breadboard: how it works internally, power rails, building circuits.
5. Reading circuit/schematic diagrams and translating them to a breadboard.
6. Measuring with a multimeter: voltage, current, resistance, continuity — and the theory of how it
   loads a circuit.
7. Oscilloscope (concept) — what a waveform is and when you'd need one.
8. Safety: short circuits, correct polarity, current limits, wiring safely, battery safety, ESD.
9. Power supplies and voltage regulators (intro): getting a clean 5V/3.3V; linear vs switching intuition.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours, SAFETY briefing.
2. Theory (DEEP DIVE) — every concept from absolute zero: the physics/derivation first (with
   analogies AND the real mechanism), edge cases and failure modes, then the practical rule.
3. Practical — do-it-now steps first in a free simulator (Falstad/Wokwi/Tinkercad), then on a real
   breadboard with the Kit 1 parts.
4. Architecture — Mermaid: a labeled block diagram of a simple LED circuit and a power path
   (source -> regulator -> load); a decision flow for "is this circuit safe to power on?".
5. Real World — where these fundamentals matter in robots (power distribution, sensor wiring, motor
   drivers), and typical failure modes.
6. Code/Config — resistor/LED calculators in Python (Ohm's law, current-limiting resistor, RC time
   constant); a simple simulator circuit description I can load.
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

## Phase-specific notes

- **Do it in a simulator first** (Falstad / Wokwi / Tinkercad Circuits) — free, safe, and enough to learn 80%.
- Only buy **Kit 1** from [../../BOM.md](../../BOM.md) when you want the tactile experience.
- **Safety mindset now** pays off in Phase 23 when you wire a real robot.

## Completion checklist (tick before Phase 06)

**Knowledge**
- [ ] I can derive/explain voltage, current, resistance, and power from the physics.
- [ ] I can apply Ohm's law and the power equation.
- [ ] I can read resistor color codes.
- [ ] I know what LEDs, capacitors, diodes, transistors, MOSFETs, relays, fuses do and why.
- [ ] I understand AC vs DC and why robots use DC.

**Safety**
- [ ] I always current-limit an LED. · I check polarity before powering on.
- [ ] I know how to avoid and recognize a short circuit. · I understand basic battery safety.

**Practical**
- [ ] I built an LED circuit in a free simulator and calculated the current-limiting resistor.
- [ ] I measured voltage, resistance, and continuity with a multimeter (or simulator equivalent).
- [ ] I built a button-controlled LED.

**Mini project**
- [ ] LED + button + buzzer circuit works (simulator and/or real), measured and documented with a schematic.

**Reflection**
- [ ] Answered the 3 reflection questions + safety self-quiz.

## Resources

**Free circuit simulators (start here — no hardware needed)**
- Falstad — https://www.falstad.com/circuit · Wokwi — https://wokwi.com · Tinkercad Circuits — https://www.tinkercad.com/circuits

**Beginner books**
- *Make: Electronics* — Charles Platt · *Practical Electronics for Inventors* — Scherz & Monk

**Video** — Paul McWhorter (beginner electronics/Arduino), GreatScott! (components), EEVblog (multimeter basics)

**Hardware (only when ready)** — Kit 1 in [../../BOM.md](../../BOM.md). Safety guidance in [../../HARDWARE.md](../../HARDWARE.md).

## Persist outputs (repo convention)

- Full module → `docs/notes/Phase05-Electronics-Fundamentals.md`
- Theory → `docs/notes/phase05-theory.md` · Practical → `docs/notes/phase05-practical.md`
- Fill `docs/notes/phase05-phase-notes.md` from [../../templates/phase-notes-template.md](../../templates/phase-notes-template.md)
- Code/calculators → `scripts/` · schematics/photos → `assets/`
