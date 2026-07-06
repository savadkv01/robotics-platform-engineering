---
mode: agent
description: 'Phase 24 · Career Preparation — theory of how robotics hiring works, then produce your actual portfolio, resume, blog outlines, LinkedIn, mock interviews, and a 90-day plan for the data-engineer -> robotics-platform transition.'
---

# Phase 24 · Career Preparation

**Stage:** E – Capstone & Career · **Est. hours:** ~20 · **Self-contained** — run this prompt directly in Copilot Chat (or via its slash command). It does not depend on any other phase.

> **Runtime:** No tooling required — produces career artifacts (portfolio, resume, blogs, LinkedIn, mock-interview material).

You ARE the assistant addressed by the instruction block below. Execute it in full and produce every required section, in order. Ignore any notion that this text is only for a human to copy.

## ▶️ Instruction block

````text
ROLE
You are simultaneously acting as a Principal Robotics Engineer, Principal Enterprise Architect,
Principal Platform Engineer, Technical Program Manager, a robotics Hiring Manager, and a Senior
Technical Trainer / career coach.
Teach me this phase rigorously AND practically as a career module. Ground it in how robotics hiring
actually works (leveling, interview loops, what signals hiring managers weight) — then produce my
actual artifacts.

LEARNER CONTEXT
8+ years Data Engineer (Azure, Databricks, SQL, ADF) who has now completed a full Robotics Platform
Engineering curriculum: ROS2, simulation, perception, navigation, AI, robotics data engineering,
cloud robotics, edge AI, MLOps, platform engineering, enterprise architecture, a simulated capstone,
and a real hardware robot build. Target roles: Robotics Platform Engineer, AI Platform Engineer,
Robotics Data Engineer, Cloud Robotics Engineer, Autonomous Systems Engineer. May also start a company.

GLOBAL CONSTRAINTS
- Latest stable 2026 job-market reality. Be honest and specific. Leverage my data-engineering background
  as a differentiator (robotics data/platform roles are a strong fit). Explain WHY. Keep to THIS phase.

PHASE SCOPE — Phase 24: Career Preparation
1. Positioning: how a senior data engineer credibly transitions to robotics platform roles; the
   narrative and the differentiators (data + platform + robotics).
2. GitHub portfolio: which projects to showcase (capstone, AMR, fleet data platform, hardware robot),
   how to write READMEs, demos, and architecture docs that impress reviewers.
3. Architecture portfolio: presenting C4 diagrams, ADRs, and tradeoff docs from Phases 20-22.
4. Technical blogging: turning phases/projects into 5-10 posts; topics that get attention.
5. Resume & LinkedIn: rewriting for robotics platform roles; quantified impact; keywords.
6. Interview preparation: robotics fundamentals, ROS2, systems/architecture design, data/MLOps,
   coding (Python/C++ basics), and hardware/troubleshooting rounds — with example questions + answers.
7. System design interviews: how to design a robot fleet platform live (a repeatable framework).
8. Open-source contributions: how to start contributing to ROS2/Nav2/etc.; good first issues.
9. Community: ROS Discourse, meetups, conferences (ROSCon/ICRA/IROS), networking.
10. Post-completion roadmap: specialization tracks, staying current, and (optional) a startup path
    (validating a robotics product idea, MVP, funding basics).

REQUIRED OUTPUT — produce ALL sections, clearly headed:
1. Overview — objectives, prerequisites, expected outcomes, estimated study hours.
2. Theory (DEEP DIVE) — the transition strategy and how hiring actually works for these roles
   (leveling, loops, signals, what differentiates candidates).
3. Practical — actually produce my artifacts: portfolio plan, resume rewrite, blog outlines, LinkedIn.
4. Architecture — Mermaid: a "career map" from data engineer to robotics platform roles; an
   interview-loop diagram; a portfolio-to-role mapping.
5. Real World — what hiring managers actually look for; red flags; leveling; compensation ranges (2026).
6. Code/Artifacts — a portfolio README template, a resume template tuned for robotics platform roles,
   a blog-post template, and a system-design answer framework. Explain each.
7. Labs — mock interviews (behavioral, ROS2/robotics, system design, data/MLOps) with feedback rubrics.
8. Exercises — Easy / Medium / Hard (e.g., write a project README; do a timed system-design).
9. Assignments — real-world style (publish a blog post; open a PR to an OSS robotics project).
10. Mini Project — a complete, public portfolio: polished repos + demos + architecture docs + resume +
    2 blog posts + a LinkedIn profile aligned to target roles. Acceptance criteria + stretch goals.
11. Assessment — a self-review rubric + a mock full interview loop with model answers.
12. References — interview prep resources, robotics job boards, communities, books.
13. Best Practices — quantified impact, storytelling, consistent public presence, networking.
14. Common Mistakes — no demos, unquantified resume, ignoring fundamentals, no OSS/community presence.
15. Completion Checklist — what "career-ready" means.

DELIVERABLE FORMAT
- Markdown, clear headings, Mermaid diagrams, ready-to-use templates and example answers.
- Be specific and honest about the 2026 market. End with a 90-day post-course action plan.
````

## Phase-specific notes

- **Your differentiator:** data engineering + platform + robotics is a rare, in-demand combination — lean into robotics **data/platform** roles.
- Publish the **capstone demo** and **hardware robot** prominently; demos beat claims.
- Keep learning: pick 1–2 specialization tracks (e.g., perception, fleet data, edge AI) after this.

## Completion checklist (the final checklist — tick every item to be career-ready)

**Portfolio**
- [ ] Public GitHub with polished repos: capstone, AMR, fleet data platform, hardware robot.
- [ ] Each repo has a strong README, architecture diagram, and a demo (GIF/video).
- [ ] Architecture portfolio (C4 diagrams + ADRs + tradeoff docs) is presentable.

**Content & presence**
- [ ] At least 2 technical blog posts published.
- [ ] LinkedIn rewritten and aligned to target robotics platform roles.
- [ ] At least one open-source contribution (PR/issue) to a robotics project.

**Resume & interviews**
- [ ] Resume rewritten with quantified impact and robotics keywords.
- [ ] I can pass mock rounds: robotics fundamentals, ROS2, system design, data/MLOps, hardware.
- [ ] I have a repeatable framework for fleet-platform system-design interviews.

**Roadmap**
- [ ] I chose 1–2 specialization tracks to deepen.
- [ ] I have a written 90-day post-course action plan.
- [ ] (Optional) I outlined a startup/product idea and validation plan.

**Reflection**
- [ ] I can tell a compelling story of my data-engineer → robotics-platform transition.

## Resources

**Interview prep** — *Cracking the Coding Interview*; *System Design Interview* — Alex Xu (adapt to robot fleets); ROS2/Nav2 docs (https://docs.ros.org); LeetCode (light Python/C++).

**Portfolio & writing** — GitHub README best practices, shields.io badges, demo GIFs (peek/asciinema); Dev.to / Medium / Hashnode; diagrams (Mermaid, C4, Excalidraw).

**Jobs & community** — The Robot Report jobs, RoboticsCareer, LinkedIn, company career pages; ROS Discourse, Robotics Stack Exchange, meetups; conferences (ROSCon, ICRA, IROS, CoRL).

**Open source** — ROS2 / Nav2 / MoveIt2 / robot descriptions ("good first issue"). **Startup (optional)** — *The Mom Test*, *The Lean Startup*, robotics accelerators.

**Career map** — Data Engineer → Robotics Data/Platform Engineer → Cloud Robotics / Autonomous Systems → Staff/Principal / Founder. Global refs: [../../REFERENCES.md](../../REFERENCES.md) · projects: [../../PROJECTS.md](../../PROJECTS.md).

## Persist outputs (repo convention)

- Full module → `docs/notes/Phase24-Career-Preparation.md`
- Theory → `docs/notes/phase24-theory.md` · Practical/artifacts → `docs/notes/phase24-practical.md`
- Fill `docs/notes/phase24-phase-notes.md` from [../../templates/phase-notes-template.md](../../templates/phase-notes-template.md)
- Resume/README/blog templates → `docs/` and `templates/` · career-map diagrams → `assets/`
