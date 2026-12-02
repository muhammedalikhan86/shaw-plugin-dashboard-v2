# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.

Updated: 2026-12-02 19:26

## Hub

1. Speed round 2 (Muhammed, 02-12): started 19:55; load-test re-run done 02-12 19:23-19:37 (FAILED its pass line: p95 31 s, 323 errors, mostly 503 on adviser answers and submit; UAT put back and cleaned). Advisor building F-185; the PS 503s go to ps after OFA-F-299. Muhammed runs uat-refresh.ps1 when the hub says it is safe.
2. Telemetry collector (Muhammed, 02-12): traces of every flow with spans, stored in our own database, developer view in the portal; plan in `docs/stash/telemetry/2026-12-02-telemetry-plan.md`; triage with Muhammed first (viewer: own plugin or off the shelf), then overnight runs on Muhammed's account, Shell worker; not before the load-test re-run.
3. Production pilot (Luke, 02-12) = the first go-live (REL-016, REL-017 pilot load, REL-018, REL-035): chosen advisers plus Luke and the OFA Team, Exceptions check and basic functions; Adviser Dashboard on for pilot members; not waiting on the load test. Needs a new go-live load that picks only the pilot advisers' accounts with a select modal (shared accounts shown apart): API merged 02-12 (OFA-F-291/293/295); the dialog OFA-F-297 waits on O71 (designer prompt 2026-12-02 (4), not yet sent). Luke names the advisers.
4. Speed round 2 scope: take the re-run's slow reads plus the Advisor item below; target every query under 1 s at the peak; numbers kept in docs/hub/speed-log.md (add each run's timings).

### Waiting on others

1. Luke: the product correction (OFA-F-141).
2. Agility: create the DART type `OFAREN` (DART filing).
3. Lachlan: how to tell `OFACON` from `OFAREN` (Complii into DART group).
4. No owner yet: DART's open-a-document address, and whether staff have DART logins.

## Designer rows (not yet back)

| Board | Row | What the designer does | For | Status |
|---|---|---|---|---|
| Shell | B169 | Both Pilots dialogs (Add member, New pilot) redrawn to the build: outline fields, 20px title, 12px label, grey hint, black name, 18px input | SHELL-B-258 | Not sent; next designer prompt |
| Adviser | T44 | Questionnaire Salutation column: one greeting naming every party by first name | ADVISOR-DASHBOARD-F-183 | Sent 02-12 (prompt 2026-12-02 (3)) |
| Portfolio Services | O68 | Prepare dialog: the greeting built from the ticked signers' first names | OFA-F-289 | Sent 02-12 (prompt 2026-12-02 (3)) |
| Portfolio Services | O66 | Drop "The termination email can now be sent." from the terminate snackbar | OFA-B-421 | Sent 02-12 (prompt 2026-12-02 (3)) |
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

## Shell (pointer: standing by)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

Nothing queued. Next: the telemetry collector, after triage with Muhammed (Hub item 2).

## Portfolio Services (pointer: building G1)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | OFA-F-297 | Pilot load dialog on the Import screen | Functional | 3 | Waits on design row O71 |
| >> | 1 | OFA-B-423 | Questionnaire save, bulk save and submit time out (503) under the 20-adviser burst: blocking in usp_Answers_Save/_Submit/usp_Questionnaire_Read; fix by migration, plus a capture plan for the next UAT re-run | Functional | 5 | tier: affected; go 02-12 20:00, speed round 2 |
| >> | 1 | OFA-B-427 | Questionnaire SQL cost: one register call returning every month it shows (optional parameter or new procedure; old calls unchanged), plus usp_Signatories_Read and usp_MasterList_Read cost | Functional | 5 | tier: affected; folded into group 1 after B-423 (same procedure) |
| >> | 1 | OFA-B-425 | Load test send tail timed nothing (0 go out, 2,880 to settle): find why, and the harness stops with a clear "nothing to send: <why>" | Functional | 2 | tier: affected; same group, after B-423 |
| | 1 | OFA-F-301 | DART document preview dialog from the record's Documents card | Functional | 3 | Waits on design row O72 |
| | X | OFA-F-141 | Correct a product, logged in the trail | Functional | 5 | Built; waits on Luke's Q3 |
| | X | OFA-F-289 | Initial OFA: greeting built from the ticked signers' first names | Functional | 2 | Waits on design row O68 |

Groups 1 and 2 ("Complii into DART") merged 2026-12-02. OFA-F-281 closed 02-12 (Get proven on UAT); the OFAREN type still waits on Agility; Lachlan to tell OFACON from OFAREN.

## Advisor (pointer: building F-185)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | ADVISOR-DASHBOARD-F-183 | Questionnaire Salutation column follows the joint greeting | Functional | 2 | Waits on design row T44 |
| >> | 1 | ADVISOR-DASHBOARD-F-185 | Questionnaire read makes ~11 register calls one after another (2.9-4.8 s at 20 at once after PS 0245); light reads (/ofa/counts, /ofa/freshness) lose ~1.5 s inside the Advisor API (scope per request, uncached guard read, new DB session per read) | Functional | 3 | Integration 20:48, downscoped to the Advisor .slnx (API-only); closes on what is built (questionnaire p95 5.0 → 4.1 s locally, light reads under 1 s); tier: affected |
| >> | 1 | ADVISOR-DASHBOARD-F-186 | Questionnaire prefill stops the unused usp_ViewCounts_Read (~160 ms a request) | Functional | 1 | folded into the F-185 group 02-12 |
| | 2 | ADVISOR-DASHBOARD-F-187 | Questionnaire reads all its months in one register call (adopts OFA-B-427) | Functional | 2 | Waits on OFA-B-427 merging; after the F-185 group |
| | X | ADVISOR-DASHBOARD-F-184 | Adviser share of OFA-F-290: the OFA Notification Form chooses consent format per holder; Show signatories on paper forms | Functional | 3 | Taken in: before go-live, after the load test and UAT 12 (Muhammed, 02-12); waits on T95 and OFA-F-290's API |

## Portfolio Services 2 (pointer: standing by)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | OFA-F-290 | Initial OFA: each holder chooses their own consent format (online or wet signature) on one account; DB, PS API, PS screen | Functional | 8 | tier: affected; Taken in: before go-live, after the load test and UAT 12 (Muhammed, 02-12); PS2's next group; waits on O70 and T95 |

## Compliance (pointer: standing by)

Nothing queued.
