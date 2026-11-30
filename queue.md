# Worker queue

What each worker does next, in order. Forward view only: what is next, never what is behind. Ordered from `docs/leftovers.md` and the PMBooks' open rows; finished work is recorded only in its PMBook.
**>>** = being worked on now. Grp = group, lowest runs first; X = waiting, grouped once it is free.

Updated: 2026-11-30 15:03

## Hub

1. Token budget until 2026-12-01 02:00 (weekly reset): scoped tests only, no parity or disparity checks, one full run at the end. Compliance closed.
2. UAT8 today: PS2 groups 1-2, shell B-219/B-220/B-221 merged; PS group 2 merged (61e8d267f); waits on advisor group 1 (B-171, B-172, B-173). Then Muhammed's go for the one full run (stop the demo-site http-server on 8765, PID 10704, first; Muhammed OK 30-11; PM-127), then the UAT release with the business changelog.
3. Go-live switches (Muhammed 30-11): Production ships with every risky feature off (Annature e-signing, outbound mail, timed jobs, DART, and anything else that could break unsupported over the closure), each turned on from an admin page only developers see. Audit done (docs/hub/analysis/2026-11-30-go-live-switches.md). One feature-switch table in the shell database and a developer-only admin page in the shell; every new feature ships with a switch there (Muhammed 30-11). Shell raises the table, page and contract; PS registers and reads its switches.
4. Acceptance testing (Luke): a timebox, no points, closes 2026-12-04. Feedback after that waits until after the office closure.
5. This week: Muhammed's DART retest (OFA-F-209 part 2), the February-peak load test (OFA-F-062). Monday 2026-11-30: Muhammed re-asks Luke about the product correction (OFA-F-141).
6. Dates: code freeze 2026-12-11; production deployed, tested (load test included) and live before the office closure, 2026-12-17 to 2027-01-05. Work order: Luke's bugs, then go-live switches and production, then other functional items, then look and feel. No idle worker.
7. Go-live gate (before prod): only the OFA database reads DataWarehouse and PowerBI (REL-022, code done).
8. Designer round 30-11: prompt written (22 rows: page clean-up to the nine pages K8, K9, B127, Q26 plus every other page off the nine; K4-K7, page minimum, L1-L5, P89, P98, Q25, B126, B128, carries O63, M40, W47). Waiting on Muhammed to send it. After it is synced: shell and advisor re-point board comments.
9. Each test-site release: the business changelog (page and PDF) in v2 `changelogs/` with a row in `uat-notes.json`.
10. With a stack up: load the wording starters (`docs/stash/OFA Workflow/references/Wording/Starters/`) into Muhammed's local database.
11. End sweep, last: after the designer's work is synced, built and hand-tested; every parity check.
12. Not ours: the testers' mailbox cannot receive mail it sends to itself (Mimecast); IT's issue.

## Shell (pointer: stand by)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | SHELL-F-176 | Move committed credentials to a secrets store | Functional | 3 | Held until after go-live (Muhammed 2026-11-25) |
| | X | PM-059 | No rate limiting | Functional | - | Kept, not now (Muhammed) |

## Portfolio Services (pointer: stand by)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | OFA-F-209 part 2 | Live DART filing check | Functional | - | Week of 2026-11-30, Muhammed's DART retest |
| | X | OFA-F-062 | February-peak load test | Functional | 3 | Written (PS2 group 30); runs once in the end-sweep load window |
| | X | OFA-F-141 | Correct a product, logged in the trail (plus migration 0222) | Functional | 5 | Blocked: Luke (his 27-11 reply answered the date, not the product; re-ask) |

## Portfolio Services 2 (pointer: stand by)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | OFA-F-032 | Attachment mover | Functional | - | Blocked: SharePoint live check, after go-live |

## Advisor (pointer: group 1, ADVISOR-DASHBOARD-B-173 building, then Integration)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | ADVISOR-DASHBOARD-B-171 | Book of business: Last update sits right above Balances as at close (Muhammed 30-11) | Functional | 1 | Review and board check passed |
| >> | 1 | ADVISOR-DASHBOARD-B-172 | National view: SMA model distribution, Avg equity brokerage and %, Avg equity consideration, and the Book's SMA column show data (Muhammed 30-11) | Functional | 3 | Review passed; proven on the local national seat |
| >> | 1 | ADVISOR-DASHBOARD-B-173 | Clicking an adviser's name selects them in the Adviser dropdown and filters the Book (Muhammed 30-11; design row B128) | Functional | 1 | Building now |
| | X | (after sync) | Re-point board comments after the 30-11 designer round: Advisor-Portfolio/OFA-Advisor to ofa-advisor-dashboard (book-table, arrange-panel, dashboard-controls, panel-catalogue); check status-chip-groups.ts `G` still matches the chip sheet section of ofa-portfolio-services (Q26) | Functional | 1 | After the round is synced |
| | X | PM-114..PM-126, PM-115 | Flaky business tests | Functional | ?? | Could: revisit only if they recur |

## Compliance (pointer: stand by)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
