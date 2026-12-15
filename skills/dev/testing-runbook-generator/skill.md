---
name: testing-runbook-generator
description: Plans how a feature is tested. Use when asked for a testing runbook, a QA checklist or a test plan for a feature.
---

# Testing runbook generator

A Thoven feature gets no separate runbook or QA checklist. Its test plan is three skills:

- `journey-map` writes the roles and journeys the feature reaches, with the screen each step should show and the seed each needs.
- `check-build` is the builder's proof per journey; `write-tests` decides where a test earns its place.
- `qa-product` walks those journeys as Thoven's users before the parent lands, and after a publish.

Run `journey-map` for the feature and hand its journeys to the build and to `qa-product`.
