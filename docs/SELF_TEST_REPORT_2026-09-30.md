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

The user-provided Render dashboard screenshot shows `skaititaji-db-oregon` as
**Free database expired**, status **Suspended**, and warns that the database
and underlying data will be deleted in **2 days** unless upgraded to a paid
compute plan. This is direct evidence for that database resource. The separate
replacement resource mentioned in local notes (`skaititaji-db-2026`, purported
expiry **2026-10-24**) has not been verified in the dashboard, and it is not
safe to assume the running application uses it. GitHub `main` still contains
the former **2026-09-18** expiry, and the open expiry issue has no assignee.
Treat database ownership/connection and data preservation as immediate
critical actions.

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
the expired database's data is safe. Confirm the actual connection in Render
without exposing the `DATABASE_URL` value.

## Free infrastructure and expiry

- The provided Render screenshot shows **`skaititaji-db-oregon`** is expired,
  suspended, and scheduled to have its database and underlying data deleted
  in **2 days** unless upgraded. With the report timestamp of 2026-09-30, that
  means approximately **2026-10-02**; the relative countdown shown by Render is
  the source, not a live provider API query.
- Local notes and the unpushed workflow refer to a different database,
  **`skaititaji-db-2026`**, purportedly expiring **2026-10-24**. Neither its
  existence nor that later expiry was confirmed by the screenshot or a live
  Render query. The local expiry workflow has now been corrected to warn for
  `skaititaji-db-oregon` by **2026-10-02**, based on the screenshot's two-day
  warning. This correction is local and has not yet run in GitHub Actions.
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

**Conclusion:** the site is currently reachable, but one database visibly
faces deletion in about 2 days. Confirm immediately whether production uses
that exact resource. If its data is needed, preserve it before deletion by
upgrading the resource or following Render's recovery/export options; do not
delete, detach, or replace it before a verified backup. The site may remain
available only if the service is using a different, healthy database.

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

- Local `main` is **9 commits ahead** of `origin/main`, including the newest
  locally committed report and expiry-workflow correction; none have been
  published to GitHub.
- Therefore recent local changes—including DB readiness and the corrected
  expiry alert—are not in GitHub or production.
- Full local test suite: **147 passed**.
- Ruff: **passed**.

## Required actions, in priority order

1. **Immediately preserve the expired database.** In Render, upgrade
   `skaititaji-db-oregon` to a paid compute plan or use Render's supported
   recovery/export procedure before the displayed two-day deletion deadline.
   Do not assume an export exists or that another database has this data.
2. **Immediately verify the production connection.** In the web service's
   environment settings, identify which database resource its `DATABASE_URL`
   references without copying the secret into chat. Confirm whether
   `skaititaji-db-2026` really exists, is healthy, and contains the needed
   data. Take a backup and test restore before changing or deleting anything.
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
