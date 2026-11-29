# Worker queue

What each worker does next, in order. Forward view only: what is next, never what is behind. Ordered from `docs/leftovers.md` and the PMBooks' open rows; finished work is recorded only in its PMBook.
**>>** = being worked on now. Grp = group, lowest runs first; X = waiting, grouped once it is free.

Updated: 2026-11-30 08:31

## Hub

1. UAT 7 (last test-site release; the test-site phase closes with it, 2026-11-30): the final full test run is running on main; release when green (Muhammed's go, 30-11). Parts changed since the last release: shell, Portfolio Services, Adviser Dashboard, Compliance. A stuck item is left out rather than holding the release. Before the release, Muhammed pushes main (a release needs main to match origin/main).
2. Go-live switches (Muhammed 30-11): Production ships with every risky feature off (Annature e-signing, outbound mail, timed jobs, DART, and anything else that could break unsupported over the closure), each turned on from an admin page only developers see. Audit done (docs/hub/analysis/2026-11-30-go-live-switches.md). The page is in the shell, for all plugins (Muhammed 30-11); shell raises the page and contract, PS its switches.
3. Acceptance testing (Luke): a timebox, no points, closes 2026-12-04. Feedback after that waits until after the office closure.
4. This week: Muhammed's DART retest (OFA-F-209 part 2), the February-peak load test (OFA-F-062). Monday 2026-11-30: Muhammed re-asks Luke about the product correction (OFA-F-141).
5. Dates: code freeze 2026-12-11; production deployed, tested (load test included) and live before the office closure, 2026-12-17 to 2027-01-05. Work order: Luke's bugs, then go-live switches and production, then other functional items, then look and feel. No idle worker.
6. Go-live gate (before prod): only the OFA database reads DataWarehouse and PowerBI (REL-022, code done).
7. Next designer round, once the current sync lands: carry W47 (Field library) and the 1280 x 720 floor on the seven boards; rows owed: the board's Q13 margin note (a declined notice is not a close, Luke 27-11) to drop; OFA-B-345 (next reference date on the record); O53 board fix (Move to cull list offers "Deceased estate, no OFA" only when DART marks the estate, OFA-F-211 A3).
8. Each test-site release: the business changelog (page and PDF) in v2 `changelogs/` with a row in `uat-notes.json`.
9. With a stack up: load the wording starters (`docs/stash/OFA Workflow/references/Wording/Starters/`) into Muhammed's local database.
10. At the next switch to Muhammed's account: he uploads the two returned shell boards (NotificationPanel.dc.html, Main.dc.html) into his design project.
11. End sweep, last: after the designer's work is synced, built and hand-tested; every parity check.
12. Not ours: the testers' mailbox cannot receive mail it sends to itself (Mimecast); IT's issue.

## Shell (pointer: go-live switch page, raising)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | new | Developer-only admin page for go-live switches, the switch contract, run-time plugin lock | Functional | ~14 | Raising now; code after the UAT 7 full run |
| | X | SHELL-F-176 | Move committed credentials to a secrets store | Functional | 3 | Held until after go-live (Muhammed 2026-11-25) |
| | X | PM-059 | No rate limiting | Functional | - | Kept, not now (Muhammed) |

## Portfolio Services (pointer: group 86)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | OFA-B-387 | Live hosts never track signing status or file in DART (SigningTracker registered on test hosts only) | Bug | 3 | Group 86; merge after UAT 7 |
| >> | 1 | OFA-F-247 | Production guard tests: Word converter off, DART relay empty | Functional | 1 | Group 86; merge after UAT 7 |
| >> | 1 | OFA-F-245 | Seed Portfolio figures for the advisor test seats X91–X99 (holdings, Net New Money, revenue, SMA rows), like F-102/F-103 | Functional | 3 | Group 86; merge after UAT 7; advisor B-162 reads them |
| | 2 | new | Go-live switches, PS side: run-time switch table, every outbound path checks it, per-job switches | Functional | ~13 | Group 87; after the shell switch contract is on main |
| | X | OFA-F-209 part 2 | Live DART filing check | Functional | - | Week of 2026-11-30, Muhammed's DART retest |
| | X | OFA-F-062 | February-peak load test | Functional | 3 | Week of 2026-11-30 |
| | X | OFA-F-141 | Correct a product, logged in the trail (plus migration 0222) | Functional | 5 | Blocked: Luke (his 27-11 reply answered the date, not the product; re-ask) |

## Portfolio Services 2 (pointer: idle, nothing doable until a design row or a routed red)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | OFA-B-345 | The next reference date on the record (scenario part merged) | Functional | 1 | Waits on its design row |
| | X | OFA-F-032 | Attachment mover | Functional | - | Blocked: SharePoint live check, after go-live |

## Advisor (pointer: open, stand by for the UAT 7 full run)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | 3 | ADVISOR-DASHBOARD-B-162 | Book and Portfolio read the seeded figures for test people; then the 8 book scenarios are rewritten once to seeded data and the 6 blocked ones switched on | Bug | 3 | After UAT 7; waits on PS seeding |
| | X | PM-114..PM-126, PM-115 | Flaky business tests | Functional | ?? | Could: revisit only if they recur |

## Compliance (pointer: open, stand by for the UAT 7 full run)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
