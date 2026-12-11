# Prompting Frameworks Catalog

Reference for choosing prompting patterns when improving a pasted prompt. Full Thoven skill routing lives in [orchestrate's skill index](../../orchestrate/references/skill-index.md).

## Task-Type Decision Matrix

| Task Type | Start With | Escalate To | Avoid |
|-----------|-----------|-------------|-------|
| API / module boundary design | `/api-design` (call sites + 6 lenses) | `/architect` | Scaffolding types before call sites |
| Unproven tool, library or browser limit | `/first-principles` (mechanism + spike + gate) | `/benchmark-checklist` | Shipping an unverified workaround |
| Codebase audit / parallel fan-out | `/swarm` (4-stage + lossless strong pass) | `/api-design` (SHA-pinned disproof) | Single-pass sequential scan |
| Simplifying / deleting dead layers | `/simplify` (deletion lenses + verify green) | `/swarm` (40–50% deletion lens) | Cosmetic rewrites or `/deslop` alone |
| Status catch-up / PR hand-back | `/catch-up` (plain-English overview) | `/pr-brief` + `/decisions` | Internal ledger dumps or bundled calls |
| Code generation (simple) | Zero-shot + requirements | Few-shot with examples | Over-specified CoT |
| Code generation (complex) | `/api-design` + `/architect` | `/simplify` after build | Coding before settling boundaries |
| Code debugging | Reflexion loop + red check | ReAct with execution | CoT without feedback |
| Agentic / multi-tool | ReAct | `/swarm` (4-stage) + gates | Monolithic prompt |
| Complex problem-solving | Tree of Thoughts | Least-to-Most | Single-pass |
| Logic / causal reasoning | CoT (few-shot) | Self-Consistency | Over-instructing reasoning models |
| Multi-step math / data analysis | PAL (executable code) | CoT + structured output | Free-form prose reasoning |
| Document Q&A / research | RAG + context placement | `/swarm` scouts + synthesis | Single monolithic prompt |
| Classification / extraction | Few-shot with diverse labels | Explicit output schema | Role prompting alone |
| Writing / copy | CO-STAR or CRISPE | Prompt chaining (outline-draft-refine) | Unstructured single prompts |

## Thoven Skill Pairings

Point prompts at the owning skill instead of re-explaining its workflow:

- **Builder / engineering prompts:** `/api-design` (call-site ergonomics and 6-lens boundaries), `/first-principles` (evidence-based breakthrough when blocked by a tool/API/library ceiling), `/simplify` (active deletion of dead layers, duplicate state and indirection), `/swarm` (optional pre-scout, parallel cheap breadth, one lossless strong synthesis pass, optional spikes).
- **Main-session hand-back prompts:** `/catch-up` (3-second plain-English orientation), `/pr-brief` (one-screen PR walkthrough before merge/review calls), `/decisions` (strictly one open call per message).

## Reasoning Techniques

- **Chain of Thought (CoT):** Step-by-step reasoning before the final answer; use few-shot examples for hard logic or causal troubleshooting.
- **Self-Consistency:** Run 3–5 independent chains and compare; use when accuracy outweighs cost.
- **Tree of Thoughts (ToT):** Explore 2–3 competing branches, evaluate tradeoffs, backtrack; best for architecture and design.
- **ReAct (Reasoning + Acting):** Interleave search, tool calls and reasoning loops; best for agentic research and debugging.
- **Reflexion:** Evaluate failures against a real check and feed the reflection into the next attempt.
- **PAL (Program-Aided Language):** Offload math, data analysis and symbolic checks to executable code.
- **Least-to-Most:** Decompose into ordered subproblems and solve sequentially.
- **Step-Back Prompting:** State the governing principle or constraint before answering the specific case.

## Structural and Operational Techniques

- **CO-STAR** (Context, Objective, Style, Tone, Audience, Response format): professional writing and communications.
- **CRISPE** (Capacity, Insight, Statement, Personality, Experiment): creative tasks needing multiple options.
- **Few-Shot Prompting:** 3–5 diverse input/output examples after testing zero-shot.
- **Prompt Chaining + Gates:** Sequential stages with explicit validation gates between them.
- **Evaluator-Optimizer:** Generate, verify against a real check or critic, and iterate until the bar holds.
- **XML Tag Structuring (Claude):** Separate `<context>`, `<instructions>` and `<examples>`; place context before the task and be direct.
