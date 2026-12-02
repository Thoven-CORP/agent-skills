# Artifact layout

Before capturing baseline or treatment, read [check-build: disk budget](../../check-build/references/disk-budget.md): budget temporary runtime space and clean up owned scratch on completion or failure.

Baseline and treatment captures are scratch under a task-named directory, deleted after. The verdict block, with any capture it cites attached, is one `kind=check` reply in the build's thread (dispatch-work standing.md, "The thread"); outside a build, it is the reply. No claim, timeline or verdict file.

If captures may contain sensitive code, prompts, screenshots, HTTP bodies, or heap data, keep only the minimal inline evidence and attach nothing.
