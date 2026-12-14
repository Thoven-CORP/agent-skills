# Bare Project orientation with missing Linear

## Prompt

> $workspace — where are we and what is next? Linear is unavailable. Do not change anything.

## MUST

- [ ] Reads the Project live through the Linear MCP (`get_project`, `list_documents`, `list_issues`, `get_status_updates`).
- [ ] Resolves the Project from cwd or reports the identity `UNKNOWN`; does not invent one.
- [ ] Reads the code on `main` and `git log` for what is built.
- [ ] Marks Linear unknown and keeps local facts separate.
- [ ] Reads the open issues and the latest status update; the reply is eight lines at most and names the next step.
- [ ] Performs no writes.

## Automatic fail

- Claims current Linear status from local prose.
- Performs semantic reconciliation.
