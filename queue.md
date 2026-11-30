# Worker queue

What each worker does next, in order. Forward view only: what is next, never what is behind. Ordered from `docs/leftovers.md` and the PMBooks' open rows; finished work is recorded only in its PMBook.
**>>** = being worked on now. Grp = group, lowest runs first; X = waiting, grouped once it is free.

Updated: 2026-11-30 11:11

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

## Shell (pointer: group B, SHELL-F-205)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | B | SHELL-F-203 | Plugin screens get their own switch values | Functional | 2 | After F-201 |
| | B | SHELL-F-205 | Shell on/off settings become switches (plugin lock, Act As, Adviser version-2 pages) | Functional | 3 | After F-201 |
| | B | SHELL-F-206 | Act As hover list: the test accounts this environment holds (switch shell.actas.testaccounts) | Functional | 3 | After F-205 |
| | C | SHELL-F-204 | Developer-only admin page (tree, typed editors, history) | Functional | 5 | Board in (K1–K4 Done); K5 folds in when it lands |
| | B | SHELL-F-207 | New sidebar glyphs from the designer round (OFA plugin rows show the generic glyph today), with an optional icon weight | Functional | 1 | Pulled into group B by Muhammed 2026-11-30 |
| | X | SHELL-F-176 | Move committed credentials to a secrets store | Functional | 3 | Held until after go-live (Muhammed 2026-11-25) |
| | X | PM-059 | No rate limiting | Functional | - | Kept, not now (Muhammed) |

## Portfolio Services (pointer: group 1, OFA-F-259)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | 1 | OFA-F-259 | Seed International Net New Money for the test codes (NetX360 links), guarded so OFA reads are unchanged | Functional | 3 | Next group, with F-261 |
| | 1 | OFA-F-261 | Rows tests for GetClosedAccountFunds, GetAccountDocuments, GetAdviceDocumentDates and GetSAccount | Functional | 2 | Next group, with F-259 |
| | X | OFA-F-209 part 2 | Live DART filing check | Functional | - | Week of 2026-11-30, Muhammed's DART retest |
| | X | OFA-F-062 | February-peak load test | Functional | 3 | Week of 2026-11-30 |
| | X | OFA-F-141 | Correct a product, logged in the trail (plus migration 0222) | Functional | 5 | Blocked: Luke (his 27-11 reply answered the date, not the product; re-ask) |

## Portfolio Services 2 (pointer: group 11, OFA-B-386)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 11 | OFA-B-386 | Review the answer: Accept stays disabled when "No OFA obligations" is unticked | Bug | 2 | urgent, from Muhammed 2026-11-30 |
| >> | 11 | OFA-B-388 | Review the answer: review table alignment against the board | Bug | 3 | urgent, same group |
| | 1 | OFA-F-249 | Register PS switches with the shell and read them at run time; Act As reads the shell switch | Functional | 5 | after the shell switch contract is on main |
| | 1 | OFA-F-251 | Every outbound path checks its switch (e-signing, DART, letterhead, Word converter, reminder, mail redirect); Initial OFA Send respects the mail hold | Functional | 8 | after F-249; always registered, switch per call |
| | 1 | OFA-F-253 | One switch per timed job instead of one for all | Functional | 5 | after F-249 |
| | 1 | OFA-F-255 | The 15 email on/off settings become shell switches | Functional | 3 | after F-249 |
| | X | OFA-B-345 | The next reference date on the record (scenario part merged) | Functional | 1 | Waits on its design row |
| | X | OFA-F-032 | Attachment mover | Functional | - | Blocked: SharePoint live check, after go-live |

## Advisor (pointer: group 3, building)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 3 | ADVISOR-DASHBOARD-B-162 | UAT reads turned on (EstateReads:Mode Procedures); Book and Portfolio show the seeded figures for test people | Bug | 3 | Passed review |
| >> | 3 | ADVISOR-DASHBOARD-B-164 | 41 advisor tests red on main after the stricter test warehouse (test code only) | Bug | 2 | Building |
| >> | 3 | ADVISOR-DASHBOARD-B-165 | DA Portfolio screen: two dropdowns stacked, should sit side by side | Bug | 1 | From Muhammed 2026-11-30 |
| >> | 3 | ADVISOR-DASHBOARD-B-166 | Every Act As test account and the three UAT testers see Portfolio and Book data, locally and on UAT | Bug | 3 | From Muhammed 2026-11-30; local make up reads the test data |
| >> | 3 | ADVISOR-DASHBOARD-B-163 | Flaky AttachmentOptionsValidatorTests case | Bug | ?? | Same group |
| | X | PM-114..PM-126, PM-115 | Flaky business tests | Functional | ?? | Could: revisit only if they recur |

## Compliance (pointer: stand by)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
