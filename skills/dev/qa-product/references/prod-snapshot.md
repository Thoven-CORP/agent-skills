# Prod snapshot — scoped extract → neutralize → thoven_qa → isolated harness

The setup for reproducing a production report on real data. It produces a local `thoven_qa` database seeded with neutralized production rows, and a running backend the frontend can talk to. Backend repo: `/Users/andresmartinez/thoven/backend`.

The pipeline: build a scoped extractor, a person runs the production `pg_dump` into a local scratch database, extract a neutralized scoped seed, load it into `thoven_qa`, set uniform credentials, start the isolated backend. You do every step except the production read. A snapshot beats a seed when the broken state is real but hard to build through the models' validations (the worked example at the end).

## The two safety gates

1. **A person runs the production read.** It copies real children's data. `QaSnapshot.assert_safe_database!` refuses to extract unless the resolved database host is `localhost`, `127.0.0.1` or `::1` and differs from `PROD_DATABASE_URL`'s host; it has no bypass flag. Build and validate the extractor against local or scratch data; the production read in step 3 is the person's to authorize and run.
2. **An ambiguous person stops the pick.** Real names collide three ways, all live: four parents share one display name; one name belongs to both a teacher and a parent; and one teacher's full name is a prefix of another's (a "Kim Lee" and "Kimberly Lee" shape), so a substring match picks the wrong person. Follow the rows: which account owns the reschedule or enrollment you care about. When it is still ambiguous, name the candidates and ask; never guess which real person.

## Step 1 — Scope the graph (what to pull)

Walk the seed users' relationship graph in dependency order. Two tiers:

- **Owner-scoped** (only the seed users' own rows): guardianships, teacher availabilities/templates/windows, time-off blocks, notifications, favorites, reviews.
- **Relationship-scoped** (seed user on either side; the counterparty gets a bare stub row for FK integrity, never its own sub-graph): teacher_classes, enrollments, invite links, materials, homework + submissions, sessions, wallet_entries, simple_booking_requests + slots + reschedule_requests, attendances, google_calendar_integrations + event mappings, live_lessons.

Leave out the money-adjacent tables (credit_accounts, credit_transactions, bundle_purchases, payment_methods, Stripe fields), except `wallet_entries`: the `check_intro_call_no_wallet` constraint makes `wallet_entry_id` NOT NULL for intro-call bookings, and the table carries only credit counters, no PII.

## Step 2 — Neutralize outbound contact (at extract time, every row, every table)

So an automated run cannot reach a real user:

| Column(s) | Neutralized to |
|---|---|
| `users.email`, `profiles.email`, `students.email`, `google_calendar_integrations.google_email` | deterministic `qa+<hash>@qatest.thoven.test` alias |
| `profiles.phone_number`, `profiles.phone_e164` | fixed `+15555550100` |
| `users.encrypted_password`, `students.encrypted_password` | blanked to `""`, not null: the column is `NOT NULL DEFAULT ''`, and Devise reads blank as no password set |
| `*.reset_password_token`, `*.unlock_token` | nulled |
| `*.jti` | regenerated |
| gcal `google_access_token`/`refresh_token`/`webhook_*` | nulled, `is_active` forced `false` |

The loader also inserts with raw SQL `INSERT ... ON CONFLICT (id) DO UPDATE`, never `Model.create!`, so callbacks that send mail (homework-assignment notify, reschedule notification) have no object lifecycle to fire on. Re-running `load` on the same file re-applies it with no change.

## Step 3 — Human runs the prod pull into a local scratch DB

The person runs this, the only step that touches `PROD_DATABASE_URL`, read-only:

```bash
createdb thoven_prod_snapshot
pg_dump "$PROD_DATABASE_URL" --no-owner --format=custom --file=/tmp/prod_snapshot.dump
pg_restore --no-owner -d thoven_prod_snapshot /tmp/prod_snapshot.dump
```

The restore can fail on a check constraint over dates now past: `check_proposed_date_not_past` on `simple_booking_reschedule_requests`. Drop that constraint in the scratch database only and reload those rows; production and dev keep it.

## Step 4 — Extract the neutralized scoped seed

Point the extractor at the local restored copy. It passes the localhost guard, since it is local Postgres seeded from a production dump:

```bash
DATABASE_URL="postgresql://localhost/thoven_prod_snapshot" \
  bundle exec rake qa_snapshot:extract EMAILS="a@x,b@y,c@z"
```

It writes a gitignored neutralized JSON to `db/seeds/qa_snapshot/output/<ts>_qa_snapshot.json`. Build the EMAILS list with SQL against the scratch database (for example, every parent enrolled in the target teacher's classes), never by transcribing names, which is how gate 2's collisions slip in.

## Step 5 — Load into thoven_qa (not dev)

Clone dev as the base, then load the snapshot on top:

```bash
createdb thoven_qa
pg_dump --no-owner --no-privileges thoven_development | psql thoven_qa
# drop check_proposed_date_not_past in thoven_qa too, so past-date rows load
bundle exec rake qa_snapshot:load FILE=db/seeds/qa_snapshot/output/<ts>_qa_snapshot.json
```

`ON CONFLICT (id)` cannot catch a unique index on a different column. Real case: `idx_live_lessons_unique_open_slot` (partial unique on `simple_booking_slot_id WHERE status IN (0,1)`). The dev-clone base already held an open live_lesson on a slot the snapshot re-owns under a different id, so the whole transaction rolled back. Delete the conflicting stale base rows and their children in `thoven_qa` only, keep the index, and reload.

## Step 6 — Uniform creds (raw SQL, callback-free)

- **Parents and teachers:** shared password `QAtestPass123!` — `UPDATE users SET encrypted_password = '<bcrypt cost 12>' WHERE email LIKE 'qa+%@qatest.thoven.test';`
- **Students:** passcode `123456` — `UPDATE student_credentials SET passcode_digest = '<bcrypt>' WHERE student_id IN (...)`. Only students with `allow_student_login=true` and a completed onboarding pass `can_access_student_portal?`: the passcode authenticates at the credential layer, but the portal gate sits upstream.

## Step 7 — Start the isolated harness (the CORS gotcha)

The backend CORS allowlist is `:3000`, `:5173` and `:5000` only. So the frontend runs on `:3000` and points at the QA backend on `:3002`, which runs on `thoven_qa`, apart from your dev backend on `:3001`.

Isolate on three axes: port, database and pidfile. The Rails pidfile is per directory (`tmp/pids/server.pid`), not per port, so `-p 3002` alone collides with the dev server running from the same checkout and dies with `A server is already running (pid: NNNNN)`. That reads like a stale pidfile and usually is not: check whether the pid is live (`ps -p NNNNN`) before you kill anything, because it is likely the dev backend on `:3001` you want to keep.

Start the backend single-mode. With no forked worker, it avoids the macOS `objc fork()` crash and a worker holding a stale secret:

```bash
OBJC_DISABLE_INITIALIZE_FORK_SAFETY=YES \
WEB_CONCURRENCY=0 \
RAILS_MAX_THREADS=5 \
DATABASE_URL="postgresql://localhost/thoven_qa" \
RAILS_ENV=development \
bin/rails s -b 0.0.0.0 -p 3002 --pid tmp/pids/server-qa.pid
```

Login check: `POST http://localhost:3002/api/v1/auth/login` `{email, password: "QAtestPass123!"}`; student `POST /api/v1/students/auth/login` `{username, passcode: "123456"}`.

## Step 8 — Destroy the full-PII scratch DB

Once the neutralized seed is in `thoven_qa`, run `dropdb thoven_prod_snapshot` and `rm -f /tmp/prod_snapshot.dump`. Done when the only artifacts left are `thoven_qa` and the gitignored neutralized JSON, and `thoven_development` is untouched.

---

## Worked example — the reschedule live-vs-expired A/B

**Bug:** an expired teacher-reschedule request still showed the parent actionable Approve and Decline buttons; it should be refresh-only.

**Why a snapshot, not a seed:** the broken state is a `simple_booking_reschedule_requests` row that is `status: pending` yet past `expires_at`. Real data reaches it (a background job had not flipped it yet), but the model's validations make it awkward to build. Real rows gave both arms of the A/B.

**Setup:** a scoped snapshot around three real teachers (Teacher A, Teacher B, Teacher C) plus the 11 parents enrolled in Teacher A's classes: 14 neutralized seeds. Two reschedule rows carried the test:
- **Live, pending:** Parent A and Teacher A, `expires_at` in the future.
- **Expired:** Parent B and Teacher B, `status: expired`, past expiry.

**Run (A/B on the teacher Notifications surface, real UI login):**
- Teacher A (live reschedule from Parent A): Approve and Decline present, so actionable.
- Teacher B (expired reschedule from Parent B): no Approve or Decline, only Delete, so not actionable.

Result: the fix held on real data across both arms. The expected value was "no Approve or Decline button present", not "the buttons look disabled".
