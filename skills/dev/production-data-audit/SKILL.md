---
name: production-data-audit
description: Measures how complete production data is for the models a change reads or writes, from nulls and missing associations to orphans, archived rows and schema constraints. Use before building on existing models, or for "audit", "data check", "null check" or "data completeness".
---

# Production data audit

Production data is messy: old rows predate today's validations, associations go missing, and an archived parent can leave an active child. This audit measures that mess before code assumes it away, so the builder's plan names the data's real shape.

Skip it when the change touches only new tables or changes no behaviour.

## 1. Name the models

List every model the change reads or writes, from the ticket and the code.

**Done when:** the list is written.

## 2. Query production, read-only

Run read-only SQL through the Neon plugin's `run_sql` on the production project in [debug's vendor-access](../debug/references/vendor-access.md). Read backend `CLAUDE.md` first for its auth scopes and the `archived_at` soft-delete convention. Per model, measure:

- total rows, split active and archived;
- per column, the null, blank and populated share, and whether rows from the last 30 days are more complete than older ones;
- per association, the share of rows that have it;
- orphans: a non-null foreign key whose parent is gone, or archived while the child is active;
- each enum's value distribution;
- schema against code: a nullable column that code treats as present, a `belongs_to` with no foreign key constraint, a boolean with no NOT NULL and default.

For an `analytics.*` table, add materialized-view freshness and row recency.

**Done when:** every query's result is in hand, or its error is named.

## 3. Report

One table per model: column or association, share populated, risk. Above 80% populated is safe; 50 to 80% needs safe navigation (`&.`) and a default; under 50% needs an explicit nil branch. A high share can still hide a whole cohort, so check which rows hold the nulls. For each risky field, name the handling: a guard where a nil row is legitimate state (`principle-fix-root-causes`), or a backfill where it is not.

**Done when:** every risky field has its handling, and the report is in the plan or the build's thread.

## Backfill

A backfill writes production, so it waits for Andres's go on the exact script. Ship it as a rake task, which `publish` runs as a numbered release step. Start with `DRY_RUN = true`, batch with `find_each`, write with `update_column` because old rows can fail today's validations, log progress, and run it on 10 records before the rest.
