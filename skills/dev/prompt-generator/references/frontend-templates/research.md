---
name: research
category: research
type: research
description: "Prompt template for research, analysis, and investigation tasks"
triggers:
  - "research", "investigate", "analyze", "compare", "evaluate options"
frameworks: [structured-output]
---

# Research Prompt Template

## Quality Checklist
- [ ] Source qualification criteria (what counts as reliable)
- [ ] Citation/evidence requirements
- [ ] Depth boundaries (when to stop digging)
- [ ] Output structure (findings, analysis, recommendations)
- [ ] Comparison framework if evaluating options

## Recommended Sections
1. **Research Question** — Specific question(s) to answer
2. **Scope** — What's in bounds, what's out
3. **Source Requirements** — What qualifies as a valid source
4. **Depth** — How deep to go (surface survey vs. deep dive)
5. **Output Format** — Structure for findings (table, report, comparison matrix)
6. **Evaluation Criteria** — How to assess/compare findings
7. **Citation Requirements** — How to reference sources

## Framework
**Cited sources + `/swarm` when the question splits.** When it splits into independent sources (primary docs, prior art, the codebase mechanism), `/swarm` fans them out into one lossless strong synthesis pass. When investigating an apparent tool, API or library limit, use `/first-principles` to trace the mechanism and end with a spike and measurable gate. Walk any open call one per message with `/decisions`.

## Example

### Research Question
What are the top 5 vector database options for a music education RAG system, and which best fits our constraints?

### Scope
**In:** Open-source and managed vector DBs, embedding strategies for educational content, cost at our scale.
**Out:** Building a custom vector DB, non-vector search approaches, general-purpose databases.

### Source Requirements
- Official documentation (primary)
- Benchmark comparisons from reputable sources (secondary)
- Community experience reports for music/education use cases (tertiary)
- Disqualify: marketing materials without benchmarks, posts older than 12 months

### Depth
Medium — need enough to make a decision, not a PhD thesis. 2-3 hours equivalent research.

### Output Format
| DB | Hosting | Cost (our scale) | Embedding Support | Pros | Cons | Fit Score |
Followed by 1-paragraph recommendation with justification.

### Evaluation Criteria
1. Ease of integration with Rails/PostgreSQL stack
2. Cost at ~10K documents, ~1K queries/day
3. Quality of similarity search for educational content
4. Managed vs self-hosted options
5. Community support and documentation quality

## Workflow and Check

- **Workflow:** the ticket's Workflow section, copied word for word.
- **Check:** one line per exit criterion, made from its Measured line: a command or route, and the value it must return. Example: `<command or route>` → `<expected value>`.
