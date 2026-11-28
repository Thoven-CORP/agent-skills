# Delivery and freshness

## One document, one reading tab

Keep the canonical file path stable while revising the same artifact. Report the stable path and what changed in chat.

### Open a new artifact

Open a new completed artifact once, in the background, so the reader keeps their place.

- In Rex, when `REX_BLOCK` is set and `terminal-browser` is on the PATH, run `rex run --split right -b "$REX_BLOCK" --focus=false -- terminal-browser open <absolute path>`. The pane opens beside the agent and focus stays where it was. A page with a recording or workbook answers takes the plain route until a pane has shown one.
- Otherwise, in the Claude Code desktop app or without `terminal-browser`, run `open -g -a Dia <path>`. Dia opens behind the app. Use `open -g <path>` when Dia is missing.

**Done when:** the page is open and the reply names the stable path.

### Update an open artifact

Save the file, then refresh the reader's view.

- In Rex, find the pane that shows the file, close it, and open the file again with the command above. An empty lookup means the reader closed the pane, so open the file again.

  ```bash
  pane=$(terminal-browser ls --all --json | jq -r --arg u "file://<absolute path>" '.browsers[] | select(any(.tabs[]; .url == $u)) | .pane.pane')
  [ -z "$pane" ] || rex block close "$pane"
  ```

- Otherwise, locate the known tab through an available browser controller and refresh it. Without tab control, save the update and say that the open tab needs a refresh. A shell `open` call is not proof of tab reuse, so keep one URL per artifact and refresh the open tab on each revision.

A reopened pane starts at the top. Keep the reader's place and workbook answers when the available controls allow it, and describe any limit.

**Done when:** the pane shows the saved file, or the reply says the open tab needs a refresh. The reply says what changed.

## Freshness belongs beside the content

Show a simple updated date and source context when useful. Label stale media and distinguish email previews from actual delivery where the difference affects the reader. Reuse existing evidence metadata; do not create a new receipt for every item. Editing prose does not refresh embedded evidence.

Keep claims within the evidence already available and link technical records when useful. Packaging those records does not trigger another QA run.

## Optional live view — proposed capability, not shipped support

The current finisher produces a static file. Workbook autosave preserves answers; it does not refresh source content. No verified Dia tab-reuse or live-update helper ships with this skill.

For a waiting-heavy task, propose one stable live URL backed by a controlled session on the Mac mini, while retaining a self-contained snapshot for sharing. The live view should show last successful update, pending work and any refresh failure; changes should arrive in place while preserving scroll, answers and video playback. Pause/resume updates should be visible.

Live-update tooling is separate future work, not a prerequisite for an internal document. Until supported tooling exists, deliver the stable static file. Do not start a helper build or capability-probe run just to deliver an artifact.