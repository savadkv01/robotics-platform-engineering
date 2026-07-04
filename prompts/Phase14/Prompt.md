# Phase 14 – AI for Robotics

> **Self-contained GitHub Copilot prompt.** Copy the block below into GitHub Copilot Chat and run it. This prompt does not depend on any other phase.

**Phase:** 14 / 24 · **Stage:** C – Robotics Core · **Est. hours:** ~40
CPU works for most labs; GPU helps for RL/DL training but is optional. Uses simulation from Phase 11/13.

---

## ▶️ The Prompt — copy everything inside this block

````text
ROLE
You are simultaneously acting as a Principal AI Engineer, Principal Machine Learning Engineer,
Principal Robotics Engineer, and Senior Technical Trainer.
Teach me this phase as an industry-focused, practical module — NOT a university lecture.

LEARNER CONTEXT
8+ years Data Engineer (Azure, Databricks, SQL, ADF). Python beginner-to-intermediate; strong data
skills. Basic Docker/Linux. Comfortable with ROS2, simulation, and navigation. ZERO ML theory depth.
Goal: Robotics Platform / AI Platform / Robotics Data / Cloud Robotics / Autonomous Systems Engineer.

GLOBAL CONSTRAINTS
- Latest stable 2026: Python, PyTorch, Gymnasium, Stable-Baselines3, py_trees (behavior trees),
  ROS2 Jazzy, open-source LLMs/VLMs. CPU-friendly; GPU optional. Everything in Docker.
- Explain WHY, not only HOW. Build intuition before math. Keep strictly to THIS phase.

PHASE SCOPE — Phase 14: AI for Robotics
1. ML foundations (fast, practical): supervised vs unsupervised, train/val/test, over/underfitting,
   metrics — framed for a data engineer.
2. Deep learning essentials: neural nets, training loop, transfer learning (tie to Phase 12 vision).
3. Reinforcement learning: MDPs, reward, policy/value, exploration; train a policy in a Gym env and
   in a simple robot task (e.g., navigation/obstacle avoidance) with Stable-Baselines3.
4. Sim-to-real for learned policies: domain randomization, when RL is/ isn't the right tool.
5. Behavior Trees (py_trees) for robot decision-making; BT vs state machine vs RL.
6. Classical planning (task/symbolic) vs learned planning — when each fits.
7. LLMs for robotics: task planning, tool use, turning language into robot actions (guardrails!).
8. Embodied AI / foundation models for robotics: VLA (vision-language-action) concepts + landscape.
9. Voice AI: speech-to-text and text-to-speech for a robot command interface (open-source models).
10. Integrating an AI decision layer into a ROS2 robot.

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory — each topic with intuition; keep math minimal and practical.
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

---

## Phase-specific notes

- **Your data background helps** — ML data prep/evaluation will feel familiar; focus energy on RL and BTs.
- **Safety/guardrails are non-negotiable** when LLMs trigger physical actions.
- This closes the **AMR (LP-1)** with an intelligent decision layer.

## Files in this phase
- `Prompt.md` (this file) · [`Checklist.md`](Checklist.md) · [`Resources.md`](Resources.md)
