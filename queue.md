# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.

Updated: 2026-12-02 18:47

## Hub

1. Load test on UAT 12 (OFA-F-062): run 1 (02-12 14:55, scripted) not valid: the month held 0 S-Accounts though 3,400 were loaded (Issuance saw 3,000 to settle), Review the answers answered 500 after 30 s, the adviser questionnaire took 5.3 s; UAT restored (switches, hold off as found, settings out, restarted), load-test data still in for the fix. Next: PS2 finds why and fixes; then the hub re-runs prep, run, restore, cleanup (Annature on with the Stub for the window only); then Muhammed runs scripts\uat\uat-refresh.ps1 to refill the OFA register (the early cleanup on 02-12 restored the Book; the register stays empty until the refresh).
2. Telemetry collector (Muhammed, 02-12): traces of every flow with spans, stored in our own database, developer view in the portal; plan in `docs/stash/telemetry/2026-12-02-telemetry-plan.md`; triage with Muhammed first (viewer: own plugin or off the shelf), then overnight runs on Muhammed's account, Shell worker; not before the load-test re-run.
3. Production pilot (Luke, 02-12) = the first go-live (REL-016, REL-017 pilot load, REL-018, REL-035): chosen advisers plus Luke and the OFA Team, Exceptions check and basic functions; Adviser Dashboard on for pilot members; not waiting on the load test. Needs a new go-live load that picks only the pilot advisers' accounts with a select modal (shared accounts shown apart): API merged 02-12 (OFA-F-291/293/295); the dialog OFA-F-297 waits on O71 (designer prompt 2026-12-02 (4), not yet sent). Luke names the advisers.
4. Speed round 2 (Muhammed, 02-12): after the switch and the load-test re-run, take the re-run's slow reads plus the Advisor item below; target every query under 1 s at the peak.
5. Account switch to Muhammed: right after PS2's group merges (ps already parked; Muhammed, 02-12); the designer's return, UAT 13 and the load-test re-run happen on Muhammed's account.

### Waiting on others

1. Luke: the product correction (OFA-F-141).
2. Agility: create the DART type `OFAREN` (DART filing).
3. Lachlan: how to tell `OFACON` from `OFAREN` (Complii into DART group).
4. No owner yet: DART's open-a-document address, and whether staff have DART logins.

### When Muhammed logs in (John's account cannot add design files)

1. Design project: add the handed-back Shell-Pilots copy (or `docs/design/artboards/shell/Shell-Pilots.dc.html`) as `project/Shell-Pilots.dc.html`, then the B166 prompt, so B166-B168 come back.
2. Design project: remove `Advisor-Portfolio.dc.html` (B127 is done).
3. Next designer prompt: B166-B168 when Muhammed logs in (Shell-Pilots added to the design project).

## Designer rows (not yet back)

| Board | Row | What the designer does | For | Status |
|---|---|---|---|---|
| Adviser | T44 | Questionnaire Salutation column: one greeting naming every party by first name | ADVISOR-DASHBOARD-F-183 | Sent 02-12 (prompt 2026-12-02 (3)) |
| Portfolio Services | O68 | Prepare dialog: the greeting built from the ticked signers' first names | OFA-F-289 | Sent 02-12 (prompt 2026-12-02 (3)) |
| Shell | B166 | Shell-Pilots becomes a page of the design project (Muhammed adds the file first) | Pilot tool | Built outside the project; waits on Muhammed adding the file |
| Shell | B167 | Pilots page names its plugins as the app does | Pilot tool | Built outside the project; waits on Muhammed adding the file |
| Portfolio Services | O66 | Drop "The termination email can now be sent." from the terminate snackbar | OFA-B-421 | Sent 02-12 (prompt 2026-12-02 (3)) |
| Shell | B168 | Pilots page: pick members from the staff list | SHELL-F-218 | Built outside the project; waits on Muhammed adding the file |
| Portfolio Services | O69 | Review the answer: note boxes drawn at the app's 72/54px dialog rows, not 110px | OFA-F-244 | Sent 02-12 (prompt 2026-12-02 (3)) |
| Portfolio Services | O70 | Initial OFA prepare: each holder consents their own way (online or wet signature) on one account, if the board forces one format | OFA-F-023 answer | Sent 02-12 (prompt 2026-12-02 (3)) |
| Portfolio Services | O71 | Pilot load dialog on the Import screen: accounts per pilot adviser code, shared ones apart with select boxes | OFA-F-297 | Sent 02-12 (prompt 2026-12-02 (4)) |
| Portfolio Services | O72 | DART document preview dialog from the record's Documents card | OFA-F-301 | Sent 02-12 (prompt 2026-12-02 (4)) |
| Adviser | T95 | OFA Notification Form: consent format chosen per holder, signatories shown for paper | OFA-F-290 (Adviser share) | Sent 02-12 (prompt 2026-12-02 (3)) |
## Go-live (Maintenance and Fixes, hub-owned)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | REL-012 | UAT: End sweep on main before go-live | Cosmetic | 3 | Every component's sweep fixes on main; D-04 (PS sweep list picks) waits on Muhammed |
| | 2 | REL-013 | PROD: Live settings filled in | Functional | 2 | PS values in (merged 02-12); the rest at the live release |
| | 3 | REL-030 | PROD: Approved test-site wordings replace the starters before the production build | Functional | 2 | Before REL-016; ps |
| | 3 | REL-016 | PROD: Live release with every safety switch thrown; the OFA pilot on with Luke only | Functional | 2 | After the load test; Muhammed deploys |
| | 3 | REL-022 | PROD: Check: live, the OFA tool reads the warehouse and PowerBI only through OFA procedures | Functional | 0 | At the live release |
| | 3 | REL-017 | PROD: Pilot load, only the pilot advisers' ticked accounts | Functional | 2 | After the live release; needs OFA-F-295 and F-297 |
| | 3 | REL-018 | PROD: Live checks, the read-only checklist | Functional | 3 | After the load |
| | 3 | REL-035 | PROD: Pilot start: advisers on the pilot, Adviser Dashboard on for them, mail held for Luke | Functional | 1 | After REL-018; Luke names the advisers |
| | 4 | REL-036 | PROD: Full go-live load (top-up) | Functional | 1 | After the pilot and W-11: stakeholder sign-off (Luke, pilot advisers, Compliance) |
| | 4 | REL-019 | PROD: Go-live switch-on from the admin page | Functional | 1 | Last |
| | X | REL-024 | HK: Handover: training, user documents, sign-off | Functional | ?? | Unsized |
| | X | REL-034 | HK: Remove the unused database attachment store (PS, Adviser, Compliance APIs; OFA-F-032 retired) | Functional | ?? | After go-live |

## Shell (pointer: idle)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | SHELL-F-219 | `make test-targeted C=<c> ITEMS=<ids>`: run only the tests a change touches (hub test tiers) | Functional | 3 | Build after UAT 12; tier: component; then hub.json testing.affectedCommand switches to it |
| | X | - | REL-019 line in leftovers: DART filing only after Agility confirms OFAREN and the DataConnectors relay is live on the live site | Docs | - | Folded into shell's next group (REL-019 itself is sized under Go-live) |
| | X | - | B166-B168 check and B168 parity | Design | - | When Muhammed logs in: Shell-Pilots added to the design project |

## Portfolio Services (pointer: parked)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | OFA-F-297 | Pilot load dialog on the Import screen | Functional | 3 | Waits on design row O71 |
| | X | OFA-F-299 | DART document preview, API: reads through the relay's Get with the API's identity; a read relay address apart from filing so UAT reads while filing stays off | Functional | 5 | After the account switch |
| | X | OFA-F-301 | DART document preview dialog from the record's Documents card | Functional | 3 | Waits on design row O72 |
| | X | OFA-F-141 | Correct a product, logged in the trail | Functional | 5 | Built; waits on Luke's Q3 |
| | X | OFA-F-289 | Initial OFA: greeting built from the ticked signers' first names | Functional | 2 | Waits on design row O68 |

Groups 1 and 2 ("Complii into DART") merged 2026-12-02. OFA-F-281 closed 02-12 (Get proven on UAT); the OFAREN type still waits on Agility; Lachlan to tell OFACON from OFAREN.

## Advisor (pointer: idle)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | ADVISOR-DASHBOARD-F-183 | Questionnaire Salutation column follows the joint greeting | Functional | 2 | Waits on design row T44 |
| | X | - | Raise: questionnaire read makes ~11 register calls one after another (2.9-4.8 s at 20 at once after PS 0245); light reads (/ofa/counts, /ofa/freshness) lose ~1.5 s inside the Advisor API (scope per request, uncached guard read, new DB session per read) | Functional | ?? | From PS2's OFA-F-292 (02-12); raise and size after the switch; goes into the speed round after the load-test re-run (target: every read under 1 s) |
| | X | ADVISOR-DASHBOARD-F-184 | Adviser share of OFA-F-290: the OFA Notification Form chooses consent format per holder; Show signatories on paper forms | Functional | 3 | Taken in: before go-live, after the load test and UAT 12 (Muhammed, 02-12); waits on T95 and OFA-F-290's API |

## Portfolio Services 2 (pointer: >> load-test run 1 findings)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | OFA-B-426 | Review the answers times out on a full month (entries query 22 s; set-wise fix) | Functional | 3 | tier: affected; urgent, the load test waits; building first |
| | 1 | OFA-B-428 | Load-test harness stops after step 1 when the review read fails or the book is empty | Functional | 1 | same group |
| | 1 | OFA-B-430 | Load-test harness step 4 quarantines the held accounts (OfaTeamMoved) so step 7 can work | Functional | 1 | same group |
| | 1 | OFA-F-292 | Adviser screens and Issuance under 2 s at the peak | Functional | 3 | same group |
| | 1 | OFA-F-294 | Playwright browser timings beside the load test, idle vs loaded | Functional | 5 | same group; then UAT release and the re-run |
| | X | OFA-F-290 | Initial OFA: each holder chooses their own consent format (online or wet signature) on one account; DB, PS API, PS screen | Functional | 8 | tier: affected; Taken in: before go-live, after the load test and UAT 12 (Muhammed, 02-12); PS2's next group; waits on O70 and T95 |

## Compliance (pointer: idle)

Nothing queued.
