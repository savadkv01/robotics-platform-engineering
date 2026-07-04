# prompts/

One folder per phase (`Phase01` … `Phase24`). Each folder contains:

| File | Purpose |
|------|---------|
| `Prompt.md` | The **self-contained GitHub Copilot prompt**. Copy its prompt block into Copilot Chat to generate the full learning material for that phase. |
| `Checklist.md` | The completion checklist to tick before moving on. |
| `Resources.md` | Curated links and starting points for that phase. |

## How to run a phase

1. Open the phase's `Prompt.md`.
2. Copy the fenced **PROMPT** block into GitHub Copilot Chat.
3. Run it. Work through the generated material, labs, and mini project.
4. Save your notes into `docs/` using the [phase notes template](../templates/phase-notes-template.md).
5. Complete `Checklist.md`, then advance.

## Design rules for these prompts

- **Self-contained** — each prompt restates the learner profile and constraints; no prompt depends on another.
- **Token-lean** — each prompt targets exactly one phase.
- **Consistent output contract** — every prompt asks Copilot for the same section set: Overview, Theory, Practical, Architecture, Real World, Code, Labs, Exercises, Assignments, Mini Project, Assessment, References, Best Practices, Common Mistakes, Completion Checklist.
