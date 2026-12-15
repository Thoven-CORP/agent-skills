---
name: implementation
category: feature-execution
type: implementation
description: "Prompt template for feature implementation, bugfixes, and refactoring tasks"
triggers:
  - "implement", "build", "add feature", "bugfix", "refactor"
frameworks: [goal-and-done, constraints]
---

# Implementation Prompt Template

## Quality Checklist
- [ ] Clear goal statement
- [ ] Scope boundaries (in/out)
- [ ] Exit criteria, each with one runnable Check (command or route, expected value)
- [ ] Workflow copied from the ticket, each step with why and done lines
- [ ] Output format specified
- [ ] Edge cases explicitly listed
- [ ] Owner modules to extend (the module that does the job today, or what replaces it)
- [ ] Testing requirements (the seam each test sits at)
- [ ] Error handling expectations
- [ ] Files/modules likely affected
- [ ] Dependencies and ordering constraints

## Recommended Sections
1. **Goal** — What to build/fix and why
2. **Scope** — What's included, what's explicitly excluded
3. **Technical Context** — Owner modules, files to reference, architectural constraints
4. **Requirements** — Numbered list of specific behaviors
5. **Edge Cases** — Explicit list of boundary conditions to handle
6. **Exit Criteria** — Outcomes a person sees, each with its Measured line
7. **Workflow** — The ticket's Workflow section, word for word
8. **Check** — One line per exit criterion: command or route, expected value
9. **Testing Requirements** — What tests to write, and at which seam
10. **Owner Modules** — the module that does the job today, to extend, or what replaces it and where its callers go

## Framework
**Goal, constraints and a done-condition.** Requirements are behaviours with their reasons; an order is prescribed only where it matters. On wide changes that touch a contract, settle real call sites with `/api-design` before editing. If blocked by an apparent library, browser or API limit, escalate to `/first-principles` instead of adding a workaround. After refactors, run `/simplify` to delete dead layers and duplicate state while keeping checks green. Hand back PRs in main with `/pr-brief`.

## Example

### Goal
Implement booking cancellation flow allowing teachers to cancel upcoming sessions with automatic credit refund.

### Scope
**In:** Cancel button on session card, confirmation modal, API call to cancel endpoint, credit refund logic, success/error states.
**Out:** Batch cancellation, cancellation policies, refund to payment method (credits only).

### Technical Context
- Extend `lib/booking-api.ts` for API calls
- Use `getAuthenticatedRailsHeaders()` for auth
- Component style follows `components/booking/SessionCard.tsx`
- State management via React Context (`BookingContext`)

### Requirements
1. Teacher sees "Cancel" button on future sessions only
2. Clicking shows confirmation modal with session details
3. On confirm, call `DELETE /api/v1/sessions/:id`
4. On success, refund credits to teacher balance
5. Show success toast, remove session from list
6. On error, show error toast, keep session unchanged

### Edge Cases
- Session less than 24 hours away: show warning but allow
- Session already started: disable cancel button
- Network failure during cancel: show Try again option
- Concurrent cancel (another user cancels same session): handle 404 gracefully

### Exit Criteria
- A teacher cancels a future session and sees it leave the list, and the credits return to the balance. Measured: an e2e test that cancels and reads the list and the balance.
- A failed cancel shows an error toast and keeps the session. Measured: a component test with the request failing.

### Workflow
The ticket's Workflow section, copied word for word.

### Check
- Exit 1: `pnpm exec playwright test e2e/cancel-session.spec.ts` → 1 passed, and the balance read after cancel is the old balance plus the session's credits
- Exit 2: `pnpm exec vitest run components/booking/SessionCard.test.tsx` → the failing-request test passes and finds the session still listed

### Testing Requirements
- Unit tests for cancellation logic
- Component tests for modal interaction
- Integration test for API call + state update
- Test each edge case explicitly

### Owner Modules
- `lib/booking-api.ts` — the API call module to extend
- `components/booking/SessionCard.tsx` — the component to extend
- `lib/booking-api.test.ts` — the test seam for both
