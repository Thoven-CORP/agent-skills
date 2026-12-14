# Workspace

`workspace` reads a Thoven Project live through the Linear MCP (`get_project`, `list_documents` and
`get_document`, `list_issues`, `get_status_updates`) and writes its lifecycle back: Project Updates,
issue comments, the Spec, the Architecture and the Session Index. It stores no hidden state. How a
doc is written is `references/writing-standard.md`.

## CLI

Zero-dependency Node helpers live in `tools/`. `node tools/set-status.js "In Progress" THV-n` moves
an issue and reads its state back. The other modules support that and the older Map rendering
(`node tools/map.js`, input in `references/map-input.md`); a Linear read does not need them.

Run all tests with `node --test tools/*.test.js`.
