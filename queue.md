# Worker queue

What each worker does next, in order. Forward view only: what is next, never what is behind. Ordered from `docs/leftovers.md` and the PMBooks' open rows; finished work is recorded only in its PMBook.
**>>** = being worked on now. Grp = group, lowest runs first; X = waiting, grouped once it is free.

Updated: 2026-11-30 17:30

## Hub

1. Token budget until 2026-12-01 02:00 (weekly reset): scoped tests only, no parity or disparity checks, one full run at the end. Compliance closed.
2. UAT 8: released 30-11 15:49, data loaded, changelog and status committed locally (v2 4f64a98, 5f9d78b). Blocked: the plugins' feature switches were never created on UAT (shell API started before the new manifests landed), so Portfolio and Book of business stay hidden and PS mail and timed jobs read off. No recycle (Muhammed 30-11): wait for SHELL-B-222, then release UAT 9 (skip tests, parts shell at least); its first switch read seeds the missing switches; then the per-user checks.
3. Go-live switches (Muhammed 30-11): Production ships with every risky feature off (Annature e-signing, outbound mail, timed jobs, DART, and anything else that could break unsupported over the closure), each turned on from an admin page only developers see. Audit done (docs/hub/analysis/2026-11-30-go-live-switches.md). One feature-switch table in the shell database and a developer-only admin page in the shell; every new feature ships with a switch there (Muhammed 30-11). Shell raises the table, page and contract; PS registers and reads its switches.
4. Acceptance testing (Luke): a timebox, no points, closes 2026-12-04. Feedback after that waits until after the office closure.
5. Luke, email "OFA tool: open questions before go-live": questions 2 and 3 wait on his reply; he agreed to come back. Q2 = PRD Q17, joint-account signing (OFA-F-023; the tool keeps each party signing their own way meanwhile). Q3 = OFA-F-141, product correction (a: OFA Team corrects it in the tool, logged; b: fix in the source system). This week: Muhammed's DART retest (OFA-F-209 part 2), the February-peak load test (OFA-F-062).
6. Dates: code freeze 2026-12-11; production deployed, tested (load test included) and live before the office closure, 2026-12-17 to 2027-01-05. Work order: Luke's bugs, then go-live switches and production, then other functional items, then look and feel. No idle worker.
7. Go-live gate (before prod): only the OFA database reads DataWarehouse and PowerBI (REL-022, code done).
8. Designer round 30-11: synced by ps (17 rows Done), merged 052b0ecca, demo refreshed locally (v2 723d16f). Left: B127 (fold Advisor-Portfolio into ofa-advisor-dashboard) goes to the next round. L1: "an Ongoing Fee Arrangement" (Muhammed 30-11); advisor builds it so, board fixed next round. Going page files deleted from the design project by Muhammed. Was: prompt written (22 rows: page clean-up to the nine pages K8, K9, B127, Q26 plus every other page off the nine; K4-K7, page minimum, L1-L5, P89, P98, Q25, B126, B128, carries O63, M40, W47). Sent; designer done 30-11; ps syncing. After it is synced: shell and advisor re-point board comments.
9. Each test-site release: the business changelog (page and PDF) in v2 `changelogs/` with a row in `uat-notes.json`.
10. With a stack up: load the wording starters (`docs/stash/OFA Workflow/references/Wording/Starters/`) into Muhammed's local database.
11. End sweep, last: after the designer's work is synced, built and hand-tested; every parity check.
12. Later (Muhammed 30-11, "can wait"): cost-benefit, the software engineer's hours given back a year should be the hours a traditional build would have taken.
13. Not ours: the testers' mailbox cannot receive mail it sends to itself (Mimecast); IT's issue.

## Shell (pointer: SHELL-B-222)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | SHELL-B-222 | Feature switches for a newly arrived plugin are created on the first read, no restart | Functional | 2 | Building |
| | X | SHELL-F-176 | Move committed credentials to a secrets store | Functional | 3 | Held until after go-live (Muhammed 2026-11-25) |
| | X | PM-059 | No rate limiting | Functional | - | Kept, not now (Muhammed) |

## Portfolio Services (pointer: stand by)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | OFA-F-209 part 2 | Live DART filing check | Functional | - | Week of 2026-11-30, Muhammed's DART retest |
| | X | OFA-F-062 | February-peak load test | Functional | 3 | Written (PS2 group 30); runs once in the end-sweep load window |
| | X | OFA-F-141 | Correct a product, logged in the trail (plus migration 0222) | Functional | 5 | Blocked: Luke, Q3 of the 30-11 email (in the tool, or in the source system); he will come back |

## Portfolio Services 2 (pointer: full run and fixes)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | OFA-F-032 | Attachment mover | Functional | - | Blocked: SharePoint live check, after go-live |

## Advisor (pointer: stand by)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | ADVISOR-DASHBOARD-B-174 | ProcPowerBiBookReaderTests fixture repoint not holding (13/21 red) | Functional | 2 | Taken by ps2 in the full-run fix job |
| | X | (after sync) | Re-point board comments after the 30-11 designer round: Advisor-Portfolio/OFA-Advisor to ofa-advisor-dashboard (book-table, arrange-panel, dashboard-controls, panel-catalogue); check status-chip-groups.ts `G` still matches the chip sheet section of ofa-portfolio-services (Q26) | Functional | 1 | After the round is synced |
| | X | PM-114..PM-126, PM-115 | Flaky business tests | Functional | ?? | Could: revisit only if they recur |

## Compliance (pointer: stand by)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
