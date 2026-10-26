# Self-test and infrastructure report — 2026-09-30

**Checked:** 2026-09-30 15:22 (Europe/Riga)
**Production:** `https://skaititaji.onrender.com`
**Repository:** `formytoys1-cmd/skaititaji`, branch `main`

## Executive summary

The site is responding, but the current production deployment is not fully
healthy from an operational perspective. The critical database readiness
endpoint returns **404**, and the running GitHub monitors are checking an older
revision that predates the readiness check and current demo data. A successful
monitor run therefore does not prove that the database is ready.

Read-only Render API checks confirm that the active Web Service
`skaititaji` is connected to **`skaititaji-db-2026`**, which is `available`
and expires at **2026-10-24 10:19:07 UTC**. The older
`skaititaji-db-oregon` is **suspended**, is not the database currently
connected to the site, and is scheduled for data deletion around
**2026-10-02**, according to the Render dashboard warning. Its possible
unique historical data still needs a recovery/backup check; no recovery,
restore, paid upgrade, or data migration has been performed. The old
database's imminent deletion is a data-preservation risk, not evidence that
the live website itself will stop on that date.

The Render API key was found in prior local session material and validated
with a read-only Render API request; its value was not printed or copied into
the repository. Rotate it after the required recovery checks because it was
stored in historical local files.

There is no evidence of a person or automated process checking the mailbox's
Spam folder, bounces, or actual email delivery. The application can silently
fall back to a local outbox after SMTP failure and still report success.

## Production self-test

| Check | Result | Notes |
|---|---|---|
| `/api/health` | PASS — HTTP 200 | Liveness only; does not prove database access. |
| `/api/ready` | **FAIL — HTTP 404** | Production does not expose the DB-backed readiness endpoint. |
| `/` | PASS — HTTP 200 | |
| `/demo` | PASS — HTTP 200 | |
| `/api/meter-types` | PASS — HTTP 200 | |
| Full reference/demo smoke check | **13 PASS, 1 FAIL** | All tested QR pages, links and demo logins passed; only readiness failed. |

The last GitHub `reference-monitor` run checked out commit `c057df0` and
reported success at 2026-09-30 08:53 UTC. Its version of
[`tools/reference_check.py`](../tools/reference_check.py) does not test
`/api/ready`. The local version does, and fails against production with 404.
Thus the green workflow is stale evidence, not a current full health check.
Although `/api/meter-types` returned 200 during this probe, this does not
identify which Render database the web service is connected to or prove that
the expired database's data is safe. A separate read-only Render API query
confirmed that the web service `DATABASE_URL` points to `skaititaji-db-2026`;
the connection string itself was not exposed.

## Free infrastructure and expiry

- The Web Service runs on Render's Free plan and is connected to
  **`skaititaji-db-2026`**. A read-only Render API query confirmed this
  database is `available` and expires **2026-10-24 10:19:07 UTC**. No
  upgrade or paid action has been taken.
- **`skaititaji-db-oregon`** is `suspended` and is not attached to the
  current Web Service. The Render dashboard screenshot warned that this
  older database and its underlying data would be deleted in two days from
  2026-09-30, or approximately **2026-10-02**. Whether it contains unique
  records has not been established. Check Recovery/export before the deletion
  date if those records matter; avoid paid recovery/upgrade without cost
  approval.
- The local expiry workflow now tracks both resources separately: it warns
  about legacy-data deletion and active-database expiry, but fails only after
  the **active** database expires. This change is local and has not yet run
  in GitHub Actions.
- GitHub `main` still has the old value **2026-09-18** and identifies the
  removed `skaititaji-db-oregon` database.
- The latest inspected GitHub expiry workflow ran successfully on 2026-09-29
  against that stale revision. Its run did not include the newer fail-after-
  expiry guard present locally.
- Open GitHub issue [#20](https://github.com/formytoys1-cmd/skaititaji/issues/20)
  is unassigned and repeats the old expiry. No owner is recorded there.
- The keep-alive GitHub Action pings `/api/health` every 10 minutes. That may
  reduce Render cold starts, but it neither checks database readiness nor
  prevents a provider from expiring or deleting a free database.
- A Render Free web service may sleep/cold-start; the keep-alive ping is not an
  uptime or data-retention guarantee.

**Conclusion:** the site is currently reachable and uses an available
database that expires on **2026-10-24**, not the suspended database facing
deletion around **2026-10-02**. The immediate legacy-resource task is to
determine whether its historical data is needed and whether Render
Recovery/export can preserve it. Separately, plan a tested backup/restore
and next host for the active database before October 24.

## Email, spam, and ownership

The application code in [`app/email.py`](../app/email.py) sends registration
messages through SMTP only when configured. If SMTP is missing or errors, it
writes the message under `data/outbox/`, logs a line, and returns success to
the caller. On an ephemeral hosting filesystem, that outbox is not a durable
delivery queue. The application does not process provider delivery events,
bounces, complaints, or spam placement.

The checked repository contains no mailbox/Spam-folder watcher or email
delivery monitor. GitHub issue search found no open issue explicitly tracking
spam, bounce, or undelivered verification messages. The Render environment
variables and Gmail/SMTP account could not be inspected from this session, so
it is **not confirmed** whether production SMTP is configured or which mailbox
is receiving mail.

Responsibility based on the available evidence:

- **GitHub Actions bots** perform the scheduled HTTP checks and expiry reminder.
- **No named human** is assigned to the open infrastructure issue.
- **The project owner/operator** must verify the Render database expiry,
  maintain backups, and assign a person to check provider delivery reports and
  the mailbox Spam folder. No such person or automated process is evidenced.

## Repository and local quality checks

- Local `main` contains multiple commits not published to `origin/main`,
  including the expiry-workflow correction and this report.
- Therefore recent local changes—including DB readiness and the corrected
  expiry alert—are not in GitHub or production.
- Full local test suite: **148 passed** after the updated report and expiry
  workflow were in place.
- Ruff: **passed**.

## Required actions, in priority order

1. **Check legacy-data recovery immediately.** Determine whether
   `skaititaji-db-oregon` contains unique records and inspect Render's
   supported Recovery/export options before its approximate 2026-10-02
   deletion. Do not assume recovery exists or approve paid recovery without
   a cost decision.
2. **Plan active-database continuity.** `skaititaji-db-2026` is available
   and connected to production, but expires **2026-10-24 10:19:07 UTC**.
   Back up and test restore, then select an approved long-term host/tier
   before changing `DATABASE_URL`.
3. **Publish the pending commits after GitHub authentication is restored.**
   Then wait for Render deploy and require `/api/ready` to return
   `{"status":"ready"}` before treating the deployment as healthy.
4. **Make monitoring prove readiness.** Confirm the updated GitHub
   `reference-monitor` and `db-expiry-watch` workflows ran on the new commit.
   Assign a human owner to issue #20; a green scheduled run alone is not
   migration ownership.
5. **Verify outbound email without using a real customer's address.** Check
   Render's SMTP configuration without exposing secret values, send a test to
   a controlled mailbox, inspect Inbox and Spam, and check the SMTP/provider
   delivery log.
6. **Replace the success-shaped email fallback for production.** Persist and
   retry failed mail, surface delivery failures, and add provider webhook or
   equivalent bounce/complaint monitoring. Configure and validate SPF, DKIM,
   and DMARC for the sender domain where applicable.
