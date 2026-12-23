# Free mini space

Run when the mini's `df -h /` is under its `minDiskFreeGiB` (15 GiB), where the load gate refuses heavy runs, or when asked. Run it from the laptop, which holds the GitHub and Linear keys:

1. **Judge.** `~/thoven/agent-skills/enforcement/bin/thoven-gc --host mini` removes nothing. It prints COLLECT, ASK and KEEP rows with a reason each, and writes a plan.
2. **Show** him the COLLECT rows, the ASK rows and what KEEP rows will have cleared.
3. **Apply** on his yes: `thoven-gc --apply <plan>`. An ASK row goes only when he names it: `--apply <plan> --only <name>`.
4. **Report** what was removed, what was refused, where the saved copies are, and `df -h /` before and after.

**Done when:** free space is above 15 GiB, or the report names what still holds the space and who owns it.
