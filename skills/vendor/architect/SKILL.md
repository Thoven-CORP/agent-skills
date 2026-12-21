---
name: architect
description: "Sketch types, signatures, and module structure before code, then stay in the loop while implementation fills in. Use for /architect, 'architect this', 'design this', or non-trivial work where jumping to code would lock in the wrong shape."
metadata:
  internal: true
---

# Architect

Before writing code, trace every system the change touches, then sketch two different shapes for it (types, signatures, module boundaries) and pick the one where each piece of state has one owner, each task has one way to do it, and callers need to know least. Redesign instead of patching if workarounds repeat.

For a large or contested design, run the **arena** skill instead of sketching alone.

In a Thoven Project, the Project's Architecture document is an input: what it already decides binds, and the design covers what it leaves open. Judge the candidate shapes by the Architecture's four fixed measures, in this order: builds on what exists before adding; one job per module, behind a small interface; simple over clever; each unit provable on its own. Under the first, each concern builds on the module that does that job today, named by path, or the candidate names what replaces that module and where its callers go. Score on these four alone. Which units can be built at the same time is the Units table's Alongside column, filled after the shape is chosen, and never a measure. Every structural difference between candidates (a module added, moved, merged or deleted) is grafted or rejected by name with one line of why, and a candidate that contradicts the Architecture document goes to main as a finding. The chosen design goes into the Project's Architecture document: the Shape paragraph, one Units row per unit, and the Data and contract section. A choice that breaks one of the four measures says so beside it, with its reason. The synthesis note and the candidate folders stay scratch. Thoven law's Authority says which source wins when the code, a doc and a frame disagree.
