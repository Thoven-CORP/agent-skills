---
name: geo
description: Thoven's mode for GEO, how visible a site is to AI search (ChatGPT, Claude, Perplexity, Gemini, Google AI Overviews). Use for /geo, a GEO or AI-search audit of thoven.co or any URL, citability scoring, AI crawler access and robots.txt, llms.txt, brand mentions in AI answers, schema for AI discovery, or a GEO report.
allowed-tools: Read, Grep, Glob, Bash, WebFetch, Write
---

# GEO mode

GEO is optimizing a site so AI systems find, understand and cite it. Traditional SEO is the base layer, and GEO sits on top. The playbooks are the upstream `zubair-trabzada/geo-seo-claude` skills, kept as written (snapshot 2026-10-28, still current 2026-12-11). Open one at `playbooks/<name>.md` from this file.

## Non-negotiables

- First message: restate the target (a URL, or thoven.co) and name the playbook you will run. Run it when the message asks for work. A question gets an answer first.
- Fetch page HTML with `scripts/fetch_page.py <url> page`, never WebFetch, when `<head>` matters. WebFetch strips JSON-LD, so schema and meta findings from it are wrong.
- Label every score and claim measured (a script or fetch returned it) or inferred (your reading). A GEO score without its inputs is not a finding.
- Any copy you suggest (rewritten passages, headings, FAQ answers, llms.txt text) goes through `/thoven-branding` before it reaches Andres.
- This skill reports and drafts. It edits no page, robots.txt or sitemap. A fix is a ticket in the frontend repo (Next.js App Router: `app/` metadata, robots, sitemap, JSON-LD in page components), worked by the Linear rules.
- Prose, your reply included: `unslop`. Lead with the score and the top three fixes, then the evidence.

## Commands

| Ask | Run |
|---|---|
| `/geo audit <url>` | `playbooks/audit.md`, with the parallel fan-out below |
| `/geo quick <url>` | Fetch the page, then `citability`, `crawlers` and `llmstxt` on that one page. Report a snapshot, not a score. |
| `/geo page <url>` | `citability`, `schema`, `content` on one page |
| `/geo citability <url>` | `playbooks/citability.md` |
| `/geo crawlers <url>` | `playbooks/crawlers.md` |
| `/geo llmstxt <url>` | `playbooks/llmstxt.md` |
| `/geo brands <name>` | `playbooks/brand-mentions.md` |
| `/geo platforms <url>` | `playbooks/platforms.md` |
| `/geo schema <url>` | `playbooks/schema.md` |
| `/geo technical <url>` | `playbooks/technical.md` |
| `/geo content <url>` | `playbooks/content.md` |
| `/geo report <url>` | `playbooks/report.md`, after an audit has run |
| `/geo compare <domain>` | `playbooks/compare.md`, against a saved earlier audit |

## Full audit

Run the discovery phase yourself (homepage, business type, up to 50 pages from the sitemap). Then fan out five subagents in one message, one per area, with these agent types: `geo-ai-visibility`, `geo-platform-analysis`, `geo-technical`, `geo-content`, `geo-schema`.

- Brief each with the target, the crawled page list, and the file pointers for its playbooks. Do not inline playbook text.
  - `geo-ai-visibility` reads `citability`, `crawlers`, `llmstxt`, `brand-mentions`.
  - `geo-platform-analysis` reads `platforms`.
  - `geo-technical` reads `technical`, `geo-content` reads `content`, `geo-schema` reads `schema`.
- Set `model` and `effort` per role from `~/.claude/pstack-models.md`.
- You own the synthesis. The weights, the formula and the rating bands are in `playbooks/audit.md`. Recompute the composite yourself from the five reports.

## Out of scope

Upstream also ships client-selling skills (`geo-prospect`, `geo-proposal`, `geo-report-pdf`, `geo-update`). Thoven audits its own site, so they are not installed. Ask before adding them.

## Updating

The playbooks are vendored from upstream, so change a playbook only to fix a path or a Thoven fact. To refresh, diff each against `skills/geo-<name>/SKILL.md` in the upstream repo and merge by hand. A local edit is lost on a blind overwrite.
