Writes to: frontend

Found in review of <issue id="05180643-d5d8-4a41-a58a-88352e284ba6" label="THV-2379" href="https://linear.app/thoven/issue/THV-2379/type-safety-lint-burn-down-2-of-3-components-app-hooks-and-contexts" /> (Code axis, 2026-12-03). Andres asked for this ticket and the fix on 2026-12-03.

## Outcome

A parent whose booking requests include an intro call sees the call's length, never a blank one ("1 slot × min").

## What to build

* The parent `BookingRequest` wire type (`lib/simple-booking-api.ts`) types `wallet_info`'s `duration_minutes`, `lessons_remaining` and `available_credits` as `number | null`, matching `SimpleBookingRequestSerializer` (`wallet&.x`; an intro-call request has no wallet entry). <issue id="05180643-d5d8-4a41-a58a-88352e284ba6" label="THV-2379" href="https://linear.app/thoven/issue/THV-2379/type-safety-lint-burn-down-2-of-3-components-app-hooks-and-contexts" /> made the same correction to the teacher type.
* BookingRequestsPanel and BookingRequestConfirmation show the length from the request's own slot (`duration_minutes`) when the wallet has none, so no new copy is written.

## Build from

* Backend `app/serializers/simple_booking_request_serializer.rb`, `wallet_info`.
* `GET /api/v1/parents/simple_booking_requests` lists intro calls with no booking_type filter (parents `simple_booking_requests_controller.rb#index`).
* The slot's `duration_minutes`, which the backend validates as present (15 for an intro call, `simple_booking_slot.rb`).
* Owner modules: `lib/simple-booking-api.ts` (the parent wire types, and `bookingKids` as the pattern for a helper both screens read), `components/parent/BookingRequestsPanel.tsx`, `components/booking/BookingRequestConfirmation.tsx`.
* Tests: `TESTING.md`, "MSW". The network answers through MSW with the real fetcher, because the frozen `landmines/no-test-doubles` count refuses a new `vi.mock` of `listBookingRequests`.

## Exit criteria

* A parent's booking requests list shows an intro call's length. Measured: the BookingRequestsPanel test with an intro-call request (wallet_info duration_minutes null, one 30-minute slot) reads "1 slot × 30 min".
* The confirmation after sending the request shows it too. Measured: the BookingRequestConfirmation test with an intro-call request (wallet duration null, one 60-minute slot) reads "1 lesson × 60 min".
* The type says what the server sends. Measured: `pnpm run type-check` exits 0 with the parent wallet_info counts typed `number | null`.

## Workflow

Class: fix · component, frontend data · narrow · settled
Blocks: bug-fix + ship
Principles: fix-root-causes, type-system-discipline
Steps

1. /debug: why the blank length is fixed where it starts, in the parent BookingRequest wire type that claims a duration the serializer sends as null for an intro call, done when the report names lib/simple-booking-api.ts and that serializer line as the cause.
2. /write-tests: why an intro call's length stays on screen, done when the panel test (MSW, real fetcher) and the confirmation test each fail on the old lines with "× min" and pass with the slot's length.
3. /check-build: why the three touched modules and two tests are checked, done when lint, type-check and both tests pass at the head SHA.

Checks

* Exit 1: `pnpm run test:run components/parent/BookingRequestsPanel.intro-call.test.tsx` passes, reading "1 slot × 30 min" for a request whose wallet duration is null (before the fix it found only "1 slot ×  min")
* Exit 2: `pnpm run test:run components/booking/BookingRequestConfirmation.test.tsx` passes, with the intro-call case reading "1 lesson × 60 min" (before the fix it failed)
* Exit 3: `pnpm run type-check` exits 0 with the parent wallet_info counts typed number | null

Main steps

1. /check-build: why the merged-with-main head is checked before review, done when scripts/ci/pre-enqueue.sh passes at the head SHA.
2. /review-change: why one review reads the final diff against these exit lines, done when every finding is fixed or answered and the review record exists for the head SHA.
3. /babysit-pr: why the PR is watched through the merge queue, done when it is merged into main.

## Leave alone

* The teacher booking type (fixed in <issue id="05180643-d5d8-4a41-a58a-88352e284ba6" label="THV-2379" href="https://linear.app/thoven/issue/THV-2379/type-safety-lint-burn-down-2-of-3-components-app-hooks-and-contexts" />).
* The copy on both lines.

Real record: not named. A read-only production lookup was refused in this session; the case is shown by the serializer and the unfiltered index.
