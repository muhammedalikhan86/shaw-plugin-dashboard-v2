# Worker queue

What each worker does next, in order. Forward view only: what is next, never what is behind. Ordered from `docs/leftovers.md` and the PMBooks' open rows; finished work is recorded only in its PMBook.
**>>** = being worked on now. Grp = group, lowest runs first; X = waiting, grouped once it is free.

Updated: 2026-11-30 09:22

## Hub

1. Go-live switches (Muhammed 30-11): Production ships with every risky feature off (Annature e-signing, outbound mail, timed jobs, DART, and anything else that could break unsupported over the closure), each turned on from an admin page only developers see. Audit done (docs/hub/analysis/2026-11-30-go-live-switches.md). One feature-switch table in the shell database and a developer-only admin page in the shell; every new feature ships with a switch there (Muhammed 30-11). Shell raises the table, page and contract; PS registers and reads its switches.
2. Acceptance testing (Luke): a timebox, no points, closes 2026-12-04. Feedback after that waits until after the office closure.
3. This week: Muhammed's DART retest (OFA-F-209 part 2), the February-peak load test (OFA-F-062). Monday 2026-11-30: Muhammed re-asks Luke about the product correction (OFA-F-141).
4. Dates: code freeze 2026-12-11; production deployed, tested (load test included) and live before the office closure, 2026-12-17 to 2027-01-05. Work order: Luke's bugs, then go-live switches and production, then other functional items, then look and feel. No idle worker.
5. Go-live gate (before prod): only the OFA database reads DataWarehouse and PowerBI (REL-022, code done).
6. Next designer round, once the current sync lands: carry W47 (Field library) and the 1280 x 720 floor on the seven boards; rows owed: the board's Q13 margin note (a declined notice is not a close, Luke 27-11) to drop; OFA-B-345 (next reference date on the record); O53 board fix (Move to cull list offers "Deceased estate, no OFA" only when DART marks the estate, OFA-F-211 A3).
7. Each test-site release: the business changelog (page and PDF) in v2 `changelogs/` with a row in `uat-notes.json`.
8. With a stack up: load the wording starters (`docs/stash/OFA Workflow/references/Wording/Starters/`) into Muhammed's local database.
9. At the next switch to Muhammed's account: he uploads the two returned shell boards (NotificationPanel.dc.html, Main.dc.html) into his design project.
10. End sweep, last: after the designer's work is synced, built and hand-tested; every parity check.
11. Not ours: the testers' mailbox cannot receive mail it sends to itself (Mimecast); IT's issue.

## Shell (pointer: SHELL-F-201)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | A | SHELL-F-201 | Switch and history tables in the shell database, admin and read routes | Functional | 5 | Building |
| | A | SHELL-F-202 | Shared reader for plugin APIs (typed, 30 s cache, fail safe) | Functional | 3 | After F-201 |
| | B | SHELL-F-203 | Plugin screens get their own switch values | Functional | 2 | After F-201 |
| | B | SHELL-F-205 | Shell on/off settings become switches (plugin lock, Act As, Adviser version-2 pages) | Functional | 3 | After F-201 |
| | B | SHELL-F-206 | Act As hover list: the test accounts this environment holds (switch shell.actas.testaccounts) | Functional | 3 | After F-205 |
| | C | SHELL-F-204 | Developer-only admin page (tree, typed editors, history) | Functional | 5 | Board in (K1–K4 Done); K5 folds in when it lands |
| | C | SHELL-F-207 | New sidebar glyphs from the designer round, with an optional icon weight | Functional | 1 | With F-204 |
| | X | SHELL-F-176 | Move committed credentials to a secrets store | Functional | 3 | Held until after go-live (Muhammed 2026-11-25) |
| | X | PM-059 | No rate limiting | Functional | - | Kept, not now (Muhammed) |

## Portfolio Services (pointer: group 88)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | 3 | OFA-F-257 | Declare the warehouse and PowerBI tables the Adviser figures read in the test data shape | Functional | 5 | Group 88; built while group 87 waits on the shell switch code |
| | 3 | OFA-F-245 | Seed Portfolio figures for the advisor test seats X91–X99 (holdings, Net New Money, revenue, SMA rows), like F-102/F-103 | Functional | 3 | Group 88; after F-257; advisor B-162 reads them |
| | 2 | OFA-F-249 | Register PS switches with the shell and read them at run time; Act As reads the shell switch | Functional | 5 | Group 87; after the shell switch contract is on main |
| | 2 | OFA-F-251 | Every outbound path checks its switch (e-signing, DART, letterhead, Word converter, reminder, mail redirect); Initial OFA Send respects the mail hold | Functional | 8 | Group 87; after F-249; always registered, switch per call |
| | 2 | OFA-F-253 | One switch per timed job instead of one for all | Functional | 5 | Group 87; after F-249 |
| | 2 | OFA-F-255 | The 15 email on/off settings become shell switches | Functional | 3 | Group 87; after F-249 |
| | X | OFA-F-209 part 2 | Live DART filing check | Functional | - | Week of 2026-11-30, Muhammed's DART retest |
| | X | OFA-F-062 | February-peak load test | Functional | 3 | Week of 2026-11-30 |
| | X | OFA-F-141 | Correct a product, logged in the trail (plus migration 0222) | Functional | 5 | Blocked: Luke (his 27-11 reply answered the date, not the product; re-ask) |

## Portfolio Services 2 (pointer: Settings page alignment)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | OFA-B-384 | Settings page alignment: the add-a-note area, and no scrollbar in the CAT2 section (Muhammed 30-11) | Bug | ?? | Raise, size and fix; compare against the Settings board |
| | X | OFA-B-345 | The next reference date on the record (scenario part merged) | Functional | 1 | Waits on its design row |
| | X | OFA-F-032 | Attachment mover | Functional | - | Blocked: SharePoint live check, after go-live |

## Advisor (pointer: stand by; F-178 after the shell switch reader)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | 2 | ADVISOR-DASHBOARD-F-178 | Act As reads the shell switch | Functional | 3 | After the shell switch contract and reader are on main |
| | 3 | ADVISOR-DASHBOARD-B-162 | Book and Portfolio read the seeded figures for test people; then the 8 book scenarios are rewritten once to seeded data and the 6 blocked ones switched on | Bug | 3 | After UAT 7; waits on PS seeding |
| | X | PM-114..PM-126, PM-115 | Flaky business tests | Functional | ?? | Could: revisit only if they recur |

## Compliance (pointer: stand by; F-057 after the shell switch reader)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | 1 | COMPLIANCE-DASHBOARD-F-057 | Act As reads the shell switch | Functional | 3 | After SHELL-F-200, F-201, F-202 are on main |
