---
name: api-endpoint
description: "Use when the user asks to create a new API integration file, add a new backend endpoint function, scaffold a fetch wrapper, or add a new -api.ts file in lib/. Triggers on keywords: API, endpoint, fetch, backend, integration, rails."
---

## Placement

A file one area reads lives in that area's folder (`lib/<area>/`, beside its readers); the `lib/` root holds what two or more areas read. Name it kebab-case with an `-api.ts` suffix. `__tests__/invariants/lib-placement-scan.test.ts` refuses a new single-area file in the `lib/` root.

## Quick Reference

| Element | Pattern |
|---|---|
| **Transport** | `import { railsFetch } from '@/lib/api/boundary'`. Only `lib/api/boundary.ts` calls `fetch`; `__tests__/invariants/raw-fetch-scan.test.ts` refuses it anywhere else |
| **Base URL** | `import { API_BASE_URL } from '@/lib/api-config'`; every path starts `/api/v1/` |
| **Headers** | `getAuthenticatedRailsHeaders()` (signed in) or `getRailsHeaders()` (public) from `@/lib/rails-headers` |
| **Reply** | `railsFetch` returns `{ kind: 'ok', status, body }` or an `http` refusal (`status`, `body`), and throws only when the request never arrived |
| **Validated read** | `railsJson(url, init, zodSchema, { http: '<what did not load>' })` from `@/lib/private-lessons/rails-json` parses the body and throws `RailsHttpError` or `RailsPayloadInvalid` |
| **Function prefixes** | `get*` (GET), `create*` (POST), `update*` (PATCH/PUT), `delete*` (DELETE), `list*` (paginated GET) |

## Code Example (from `lib/check-in-notes-api.ts`)

```typescript
import { z } from 'zod'

import { API_BASE_URL } from '@/lib/api-config'
import { railsFetch } from '@/lib/api/boundary'
import { railsJson, RailsHttpError } from '@/lib/private-lessons/rails-json'
import { getAuthenticatedRailsHeaders } from '@/lib/rails-headers'

const NOTES_URL = `${API_BASE_URL}/api/v1/teachers/check_in_notes`

const notesSchema = z.object({
  items: z.array(z.object({ id: z.string(), read: z.boolean() })),
  unread_count: z.number().int().nonnegative(),
})

// --- Validated GET ---

function getCheckInNotes() {
  return railsJson(
    NOTES_URL,
    { method: 'GET', headers: getAuthenticatedRailsHeaders() },
    notesSchema,
    { http: 'Unable to load check-in notes', invalid: 'Invalid check-in notes response', notFound: 'http' },
  )
}

// --- POST with no body to read ---

async function markCheckInNotesRead(checkInIds: readonly string[]): Promise<void> {
  const reply = await railsFetch(`${NOTES_URL}/mark_read`, {
    method: 'POST',
    headers: getAuthenticatedRailsHeaders(),
    body: JSON.stringify({ check_in_ids: checkInIds }),
  })
  if (reply.kind !== 'ok') {
    throw new RailsHttpError(reply.status, {}, 'Unable to mark check-in notes read', { cause: reply })
  }
}
```

Components reach these functions through a hook or a query (the file above exports `useCheckInNotesQuery`), never through `fetch`.
