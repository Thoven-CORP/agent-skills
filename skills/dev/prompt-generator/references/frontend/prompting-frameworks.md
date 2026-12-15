# Prompting Frameworks Catalog

Reference for choosing prompting patterns when improving a pasted prompt. Full Thoven skill routing lives in [orchestrate's skill index](../../orchestrate/references/skill-index.md). The patterns below suit current Claude models, which reason natively between tool calls and check their own work.

## Task-Type Decision Matrix

| Task Type | Start With | Escalate To | Avoid |
|-----------|-----------|-------------|-------|
| API / module boundary design | `/api-design` (call sites + 6 lenses) | `/architect` | Scaffolding types before call sites |
| Unproven tool, library or browser limit | `/first-principles` (mechanism + spike + gate) | `/benchmark-checklist` | Shipping an unverified workaround |
| Codebase audit / parallel fan-out | `/swarm` | `/api-design` (SHA-pinned disproof) | Fixed sub-agent roles; a reviewer on every step |
| Simplifying / deleting dead layers | `/simplify` | `/swarm` (40–50% deletion lens) | Cosmetic rewrites or `/deslop` alone |
| Status catch-up / PR hand-back | `/catch-up` | `/pr-brief` + `/decisions` | Internal ledger dumps or bundled calls |
| Code generation (simple) | Goal, reason and done-condition | Few-shot when the output shape is unusual | Step lists whose order does not matter |
| Code generation (complex) | `/api-design` + `/architect` | `/simplify` after build | Coding before settling boundaries |
| Code debugging | A red check the agent runs, with its specific failure fed back | `/debug` | Asking for step-by-step reasoning without a check |
| Agentic / multi-tool | Goal, general tools (shell, SQL), the real time and token limits | `/swarm` when the work splits by the context each part needs | Mandatory delegation; overlapping single-purpose tools |
| Competing paths | `/arena` or `/prototype` | `/benchmark-checklist` for the measure | Tree-of-Thoughts branches scripted into the prompt |
| Logic / causal reasoning | Higher effort | A check the answer must pass | Chain-of-Thought or Self-Consistency instructions |
| Multi-step math / data analysis | Executable code (PAL) | Structured output | Free-form prose reasoning |
| Document Q&A / research | Context placed before the question, every claim cited | `/swarm` scouts + synthesis | Single monolithic prompt |
| Classification / extraction | Few-shot with diverse labels | Explicit output schema | Role prompting alone |
| Writing / copy | CO-STAR or CRISPE | Prompt chaining (outline-draft-refine) | Unstructured single prompts |

## What a prompt for a current model holds

- The goal, the reason behind it, and a done-condition a command or a reader checks on the finished work.
- Steps only where their order or completeness matters.
- Each rule it keeps says when it applies and why.
- The real time and token limits, and whether to finish fast or use what is available. Hard limits stay as backstops, sized to the task.
- When delegation pays (work that splits by the context each part needs), never a mandate or a fixed role list.
- In an unattended run: the stops to avoid, the approvals that stay, and where to report a broken environment (a missing file, a failing credential, a tool that fails without an error).
- When work comes back shallow, raise effort before adding instructions.

## What to cut

- Boosters: IMPORTANT, MUST, CRITICAL, alarm bold, "be extra careful". Effort sets how hard the model works.
- Scripted reasoning: "think step by step", brainstorm tags, Chain-of-Thought, Self-Consistency or Tree-of-Thoughts scaffolds. Current models reason natively, and Opus 5.5 may decline a request that asks it to write out its reasoning.
- Verification rituals: "double-check your work" and reviews of intermediate steps. Check the finished work once against the done-condition, send the specific failure back, and cap the retries.
- Rules a current model follows unasked, and rules decided in advance where the codebase should decide.

## Structural and Operational Techniques

- **CO-STAR** (Context, Objective, Style, Tone, Audience, Response format): professional writing and communications.
- **CRISPE** (Capacity, Insight, Statement, Personality, Experiment): creative tasks needing multiple options.
- **Few-Shot Prompting:** 3–5 diverse input/output examples when the output shape is hard to describe.
- **Prompt Chaining:** sequential stages, each with a check on its finished output.
- **Evaluator-Optimizer:** generate, check the finished output against a real check, send the specific failure back, and stop after a set number of rounds.
- **Executable code (PAL):** offload math, data analysis and symbolic checks to code.
- **XML Tag Structuring (Claude):** separate `<context>`, `<instructions>` and `<examples>`; place context before the task and be direct.
