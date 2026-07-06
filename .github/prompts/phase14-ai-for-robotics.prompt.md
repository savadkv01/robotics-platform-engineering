---
mode: agent
description: 'Phase 14 · AI for Robotics — deep theory of ML/RL/behavior-trees/LLMs for embodied agents, then build an AI decision layer for the AMR in simulation. Docker-first, CPU-friendly, safety-first.'
---

# Phase 14 · AI for Robotics

**Stage:** C – Robotics Core · **Est. hours:** ~40 · **Self-contained** — run this prompt directly in Copilot Chat (or via its slash command). It does not depend on any other phase.

> **Runtime:** CPU works for most labs; a GPU helps for RL/DL training but is optional. Uses simulation from Phases 11/13. Everything in Docker. Closes the AMR (LP-1) with an intelligent decision layer.

You ARE the assistant addressed by the instruction block below. Execute it in full and produce every required section, in order. Ignore any notion that this text is only for a human to copy.

## ▶️ Instruction block

````text
ROLE
You are simultaneously acting as a Principal AI Engineer, Principal Machine Learning Engineer,
Principal Robotics Engineer, and Senior Technical Trainer.
Teach me this phase rigorously AND practically. Build genuine theoretical foundations — the math of
learning, the MDP/Bellman framework for RL, why policy-gradient/value methods work, how behavior
trees compose, and how LLMs/VLAs map language to action — THEN build a working AI layer for a robot.

LEARNER CONTEXT
8+ years Data Engineer (Azure, Databricks, SQL, ADF). Python beginner-to-intermediate; strong data
skills. Basic Docker/Linux. Comfortable with ROS2, simulation, and navigation. ZERO ML theory depth.
Goal: Robotics Platform / AI Platform / Robotics Data / Cloud Robotics / Autonomous Systems Engineer.

GLOBAL CONSTRAINTS
- Latest stable 2026: Python, PyTorch, Gymnasium, Stable-Baselines3, py_trees (behavior trees),
  ROS2 Jazzy, open-source LLMs/VLMs. CPU-friendly; GPU optional. Everything in Docker.
- Deep theory FIRST, then practical: derive the MDP/Bellman equations, gradient descent, and the
  policy/value intuition; explain BT semantics and LLM-to-action grounding rigorously — then build.
- Explain WHY, not only HOW. Build intuition before math, but include the math. Keep to THIS phase.

PHASE SCOPE — Phase 14: AI for Robotics
1. ML foundations: supervised vs unsupervised, train/val/test, over/underfitting, the bias-variance
   tradeoff, metrics — with the math, framed for a data engineer.
2. Deep learning essentials: neural nets, backprop intuition, the training loop, transfer learning
   (tie to Phase 12 vision).
3. Reinforcement learning: MDPs, the Bellman equations, reward, policy/value methods, exploration;
   derive the core ideas, then train a policy in a Gym env and a simple robot task (Stable-Baselines3).
4. Sim-to-real for learned policies: domain randomization, when RL is/ isn't the right tool.
5. Behavior Trees (py_trees) for robot decision-making; BT vs state machine vs RL — the semantics.
6. Classical planning (task/symbolic) vs learned planning — when each fits.
7. LLMs for robotics: task planning, tool use, turning language into robot actions (guardrails!).
8. Embodied AI / foundation models: VLA (vision-language-action) concepts + landscape.
9. Voice AI: speech-to-text and text-to-speech for a robot command interface (open-source models).
10. Integrating an AI decision layer into a ROS2 robot.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory (DEEP DIVE) — each topic with the underlying math and intuition; genuinely derive the MDP/
   Bellman framework and the ML fundamentals, and explain BT/LLM semantics rigorously.
3. Practical — train a small classifier; train an RL policy in a Gym/robot task; build a behavior
   tree; wire an LLM planner; run a voice command demo.
4. Architecture — Mermaid: an AI decision stack (perception -> world model -> policy/BT/LLM planner ->
   control); an RL training loop; an LLM-to-action pipeline with guardrails.
5. Real World — where ML/RL/LLMs are actually used in robots today, and their real limitations.
6. Code — complete: an RL training script (Stable-Baselines3) for a robot task; a py_trees behavior
   tree controlling the robot; an LLM task-planner node (with safety checks); a voice command node.
   Explain every file.
7. Labs — multiple (train RL policy, build a BT, LLM planning, voice control, evaluate a policy).
8. Exercises — Easy / Medium / Hard.
9. Assignments — real-world style (e.g., a BT that patrols and reacts to detected objects).
10. Mini Project — an AI controller for the Autonomous Mobile Robot: either an RL policy OR a behavior
    tree (with an optional LLM/voice command layer) that drives task behavior in simulation.
    Acceptance criteria + stretch goals.
11. Assessment — knowledge, practical, troubleshooting (e.g., "RL won't converge", "LLM unsafe action").
12. References — courses, docs, papers (RL, VLA), datasets, videos.
13. Best Practices — reward design, evaluation, guardrails for LLM actions, human-in-the-loop, safety.
14. Common Mistakes — reward hacking, overfitting, unsafe LLM autonomy, no eval, sim-only assumptions.
15. Completion Checklist — what I must be able to do before Phase 15.

DELIVERABLE FORMAT
- Markdown, clear headings, Mermaid diagrams, complete runnable code, Docker instructions.
- CPU path required; mark GPU as optional. Emphasize safety/guardrails. End with 3 reflection questions.
````

## Phase-specific notes

- **Your data background helps** — ML data prep/evaluation will feel familiar; focus energy on RL and BTs.
- **Safety/guardrails are non-negotiable** when LLMs trigger physical actions.
- This closes the **AMR (LP-1)** with an intelligent decision layer.

## Completion checklist (tick before Phase 15)

**Knowledge**
- [ ] I understand supervised/unsupervised learning, over/underfitting, and the bias-variance tradeoff.
- [ ] I understand the DL training loop, backprop intuition, and transfer learning.
- [ ] I can derive the MDP/Bellman framework and explain policy/value methods and exploration.
- [ ] I understand behavior-tree semantics and when to use BT vs FSM vs RL.
- [ ] I understand how LLMs/VLAs are used for robot planning and their limits.
- [ ] I understand guardrails for LLM-triggered physical actions.

**Practical**
- [ ] I trained a small classifier and evaluated it.
- [ ] I trained an RL policy for a robot/Gym task.
- [ ] I built a behavior tree controlling the robot.
- [ ] I wired an LLM planner with safety checks and ran a voice command demo (STT/TTS).

**Mini project**
- [ ] AI controller (RL or BT, optional LLM/voice) drives task behavior for the AMR in simulation.

**Reflection**
- [ ] Answered the 3 reflection questions and logged safety considerations.

## Resources

**Courses (free)** — Andrew Ng ML/DL Specializations, Stanford CS234 (RL), Hugging Face Deep RL Course, OpenAI Spinning Up.

**Libraries / docs** — PyTorch (https://pytorch.org), Gymnasium (https://gymnasium.farama.org), Stable-Baselines3 (https://stable-baselines3.readthedocs.io), py_trees / py_trees_ros, open-source STT/TTS (Whisper/faster-whisper, Piper, Coqui).

**Embodied AI / VLA** — Open X-Embodiment, RT-2 / OpenVLA, LeRobot (Hugging Face) — see [../../DATASETS.md](../../DATASETS.md).

**Interview angle** — reward-design pitfalls, BT vs RL tradeoffs, keeping LLM-driven robots safe.

## Persist outputs (repo convention)

- Full module → `docs/notes/Phase14-AI-for-Robotics.md`
- Theory → `docs/notes/phase14-theory.md` · Practical → `docs/notes/phase14-practical.md`
- Fill `docs/notes/phase14-phase-notes.md` from [../../templates/phase-notes-template.md](../../templates/phase-notes-template.md)
- Training/BT/LLM code → `scripts/` · models/diagrams → `assets/`
