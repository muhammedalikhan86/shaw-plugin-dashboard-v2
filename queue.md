# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.


**Backlog** (Muhammed 07-12): each worker section ends with a `### Backlog (unscheduled)` table holding its Grp X rows (waiting, Later, Wishlist, unagreed). The table above it holds only scheduled work (>>, ready, numbered groups). When a backlog row is scheduled, move it up into the main table with a group number; when a new item is raised unscheduled, it goes straight into the backlog table. The checker reads both tables as the worker's queue.

**PERF** (Muhammed 07-12): every row about performance or speed (slow reads, locks, query plans, load tests, slow-procedure tracking) puts `PERF: ` straight after its `UAT <n>: `, `Later: ` or `Wishlist: ` tag, so the tag rule still holds. Add it when such a row is raised.
Updated: 2026-12-07 14:09

## Hub

**UAT 20 is on (2026-12-07 09:04, Muhammed):** the built work merges and the workers build UAT 20. Speed round 2, telemetry, the production pilot and the parity findings stay on hold. The UAT 18 feedback rows wait on Muhammed's read.

Stacks: hub checkout up for Muhammed (started 13:37); make down before tonight's 18:00 full run.

0. UAT 19 stabilisation: the handover to Luke; watch the test site; UAT 19 feedback goes to the shell worker's list first, ranked, then Muhammed decides.
1. UAT 18 feedback (OFA Tool UAT Feedback 04.12.26 and 06.12.26, Luke's copy 1 of 06.12 with screenshots): read by Muhammed 07-12. In UAT 20: D2-01, D2-02, D2-04a, D2-09, D1-01b, D2-06, D2-05, D2-03, D2-10b (D2-01, D2-02 ps2 group 3; D2-09, D2-10b ps group 4) and D1-02b (on main, 90e649fd3). Withdrawn by Luke: D2-08, D2-04b, D2-04d. The rest are Later rows in the Portfolio Services backlog.
2. UAT 20 merges (go 09:04): on main so far: ps2 group 1 (a121e3306), shell wave A (875aebe89), OFA-F-335 (d34bd8403), OFA-B-585 (0ca2d88cc), shell SHELL-B-272 to B-275 and OFA-B-563 part 1 (943c93a26, 30fad37cb), compliance's group (90e649fd3, migration 0318), advisor's SHELL-F-226 and T96 (c34c53fd6), ps group 1 (84ac66aca), advisor group 2 (8887d69ac), shell group 1 (3175baa0f), compliance group 1 (a43631ba7). Still to come: the full test run on main tonight (item 4).
3. UAT 20 plan, wave A only plus Luke's HIGH items (Muhammed 07-12); Monday check-first pages (items 17, 18, 35, 40) being written to docs/hub/2026-12-07-monday-check-first.md. Raising (Muhammed's "UAT 20 Consolidated Plan.docx" on his Desktop, items 1-41): being raised as PMBook rows, nothing built; then Muhammed prioritises. shell: 1, 3, 9, 10, 11+33, 18, 20, 22, 25, 30, 36, 37, 38, 40; ps: 2, 6, 7, 8, 12+13+34, 16, 17, 26, 35; advisor: 4, 5; compliance: 21+39, 23; hub (REL rows in docs/leftovers.md): 14, 15, 19, 24, 27, 28, 29, 31, 32; 41 (Kanban for the hub skill) goes to the Claude Improvements session.
4. Resumed on Muhammed's account 07-12 12:16; all five workers relaunched. Tonight after 18:00 (Muhammed 07-12): one full test run on main, `make down`, then `make test && npm run test:business` (manifests, 0318, 0322, seed data).
5. Sync fees on UAT (Muhammed 07-12): SQL refuses the test site's request to start the GridPay job, nothing changes; left as it is. Test Sync fees on production once it is deployed (go-live check).

### On hold

1. Speed round 2: the slow reads left from the 03-12 UAT re-run (p95 5.0 s); target every query under 1 s at the peak; numbers in docs/hub/speed-log.md.
2. Telemetry collector (Muhammed, 02-12): plan in `docs/stash/telemetry/2026-12-02-telemetry-plan.md`; triage with Muhammed first.
3. Production pilot (Luke, 02-12) = the first go-live (REL-016, REL-017, REL-018, REL-035); needs OFA-F-297's adviser select modal (built, merges after the load test); Luke names the advisers.
4. Parity findings of 03-12 (all five components): each owning worker runs Findings Intake.

### Waiting on others

1. Lachlan: how to tell `OFACON` from `OFAREN` (Complii into DART group).

## Release plan

**UAT 19** (released 07-12 08:31; shell, Portfolio Services, Advisor Dashboard, Compliance Dashboard, web and API each): see docs/releases.md.

**UAT 20** (next)
0. On main: SHELL-B-270 the Refresh test data button reads white on the top bar (09f32d134); OFA-F-343 the test-site seed's OFA Team quarantines carry their own month's date (8c35be96e, migration 0317); COMPLIANCE-DASHBOARD-B-189 the Closed months read does about an eighth of the work (385277507); ps2 group 1 (a121e3306): design round 04-12 test fits and screen-title tweaks (the tracker drops "Filed in DART"), OFA-F-337 Last fee charged column on All OFA Arrangements, hidden by default, PS SQL sweep 3b waves 2 and 3 (OFA-B-469, B-473, B-485, B-487, B-489, B-491, B-499, B-501, B-503, B-505); shell wave A (875aebe89): SHELL-F-227 test tools out of production, SHELL-F-228 feature switch audit, SHELL-F-229 pilot access test, SHELL-F-230 Shaw Central tagging.; OFA-F-335 Waiting rows: bulk move to cull or quarantine (d34bd8403); OFA-B-585 email tables with every outline (0ca2d88cc); SHELL-B-272 live web.configs name Production, SHELL-B-273 uat-refresh refuses live targets, SHELL-B-274 test host guard, SHELL-B-275 remaining guard tests (943c93a26); SHELL-F-228 switch fixes OFA-B-569, 571, 575, 577, 579, 581 and ADVISOR-DASHBOARD-B-215; COMPLIANCE-DASHBOARD-B-191 "Fees as at" from the GridPay load with OFA-B-583, 587, 589 and ADVISOR-DASHBOARD-B-216 (90e649fd3, migration 0318); SHELL-B-276 directory fallbacks and environment checks, OFA-B-563 the load-test route UAT-only and the seed-instant guard test (30fad37cb, d2b263e65); SHELL-F-226 make commands kept current and the T96 row test (advisor, c34c53fd6); ps group 1 (84ac66aca, migrations 0310, 0311): OFA-B-551 Issuance shows the Adviser for entries added after the build, ADVISOR-DASHBOARD-F-197 editable salutation, OFA-B-557 wording Preview open to everyone who can load a version, COMPLIANCE-DASHBOARD-B-188 a loaded wording with a per-item field outside a table row is refused at load, OFA-B-561 a carried quarantine entry keeps its reason note, OFA-F-341 No OFA answer moves to the cull list with master status Terminated (date + evidence file) or No OFA; advisor group 2 (8887d69ac, migration 0325): (UAT18 D2-04a) OFA-B-593 Add by hand asks only what the master status needs, (UAT18 D1-01b) OFA-B-595 Review the answers on issued months.; shell group 1 (3175baa0f): SHELL-B-271 a failed Act As lookup fails closed in all four APIs, SHELL-F-224 and SHELL-F-225 table toolkit drag to reorder and drag to freeze columns, SHELL-F-232 where logs live (SHELL-ADR-035), design sync B185, O103, O104 Done. Compliance group 1 (a43631ba7, migration 0322): OFA-F-365 the audit store, COMPLIANCE-DASHBOARD-F-061 audit logging, COMPLIANCE-DASHBOARD-F-062 privacy and retention note. SHELL-F-242 the test-clock control on the test site (UAT), never Production (d0c759985, f4929a498, 12ae31a8f). Advisor group 3 (36c3ec92d, migration 0326): (UAT18 D2-06) OFA-F-371 Exceptions select-all, (UAT18 D2-07) OFA-F-373 one Add to the master action on the Exceptions row menu, (UAT18 D2-05) OFA-B-597 Waiting to be let in carries day-one test data, (UAT18 D2-03) OFA-B-599 the Initial OFA request emails the Adviser a link to the site, per environment.
5. Synced and on main (fff2b9ab1): the 2026-12-07 designer round (13 rows: B184, M91, M92, T98, T99, T100, O71, O97, O98-O102); open for Muhammed: T99 chip colours, Sync fees buttons.
6. UAT 20, Luke's HIGH feedback items (Muhammed 07-12): (UAT18 D2-01) termination voids the open signing request and drops off the tracker and Pending lists, (UAT18 D2-02) cancel or correct and resend a signing request (both ps2); (UAT18 D2-04a), (UAT18 D1-01b), (UAT18 D2-06), (UAT18 D2-05), (UAT18 D2-03) and (UAT18 D2-07) are on main (see On main); (UAT18 D2-09) needs Luke's and Muhammed's design agreement first. The MED and LOW items wait until after UAT 20; added (Muhammed 07-12): (UAT18 D2-09) Download to print and sign fails on the first click, (UAT18 D2-10b) a preview of the Initial OFA before it is sent for e-signing.
7. UAT 20 wave A from Muhammed's plan (07-12, wave A only): OFA-F-355 email wall, OFA-F-353 Outbox screen enhanced (ps); OFA-F-359 read-only stored procedure scanner, OFA-F-351 test date everywhere, part A one database clock, and OFA-F-363 part B every business-date now through the database clock (ps2). The plan's other items are raised and wait until after UAT 20.
8. UAT 20 runbooks (hub 07-12): compliance group A: REL-044 new test runbooks from UAT 19 and UAT 20, SHELL-F-235 the Playwright runbook harness, SHELL-F-245 flow 1 the month cycle, SHELL-F-248 flow 4 Compliance flows and read-only tours; then compliance group B: SHELL-F-246 flow 2 OFA Team flows; advisor group 4: SHELL-F-247 flow 3 Adviser flows.
9. UAT 20 deploy order (compliance 07-12): the Portfolio Services API (it runs migration 0322) ships first or in the same release as the Compliance API; without 0322 Compliance exports, downloads and changes answer 503. After the deploy, re-run uat-warehouse-load so Fees as at binds.


## Designer rows (out with the designer)

Waiting on Muhammed, from the 2026-12-07 round (synced, fff2b9ab1): T99 chips (board colours or the build's grey); Sync fees done/failed buttons (board's Close or the build's).

Later rounds: B186 (SHELL-F-236 developer landing page), a new screen, drawn only when that item is planned.

## Go-live (Maintenance and Fixes, hub-owned)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | 1 | REL-012 | UAT: End sweep on main before go-live | Cosmetic | 3 | On hold; every component's sweep fixes on main; D-04 (PS sweep list picks) waits on Muhammed |
| | 2 | REL-013 | PROD: Live settings filled in | Functional | 2 | PS values in (merged 02-12); the rest at the live release |
| | 3 | REL-030 | PROD: Approved test-site wordings replace the starters before the production build | Functional | 2 | Before REL-016; ps |
| | 3 | REL-016 | PROD: Live release with every safety switch thrown; the OFA pilot on with Luke only | Functional | 2 | After the load test; Muhammed deploys |
| | 3 | REL-022 | PROD: Check: live, the OFA tool reads the warehouse and PowerBI only through OFA procedures | Functional | 0 | At the live release |
| | 3 | REL-017 | PROD: Pilot load, only the pilot advisers' ticked accounts | Functional | 2 | After the live release; needs OFA-F-295 and F-297 |
| | 3 | REL-018 | PROD: Live checks, the read-only checklist | Functional | 3 | After the load |
| | 3 | REL-035 | PROD: Pilot start: advisers on the pilot, Adviser Dashboard on for them, mail held for Luke | Functional | 1 | After REL-018; Luke names the advisers |
| | 4 | REL-036 | PROD: Full go-live load (top-up) | Functional | 1 | After the pilot and W-11: stakeholder sign-off (Luke, pilot advisers, Compliance) |
| | 4 | REL-019 | PROD: Go-live switch-on from the admin page | Functional | 1 | Last |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | REL-038 | Later: plan item 14: production dry run on UAT (or UAT2): production data loaded behind UAT's safeguards, the first real master spreadsheet load; access limited, a wipe date agreed, the email wall holds | Functional | ?? | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | REL-039 | Later: plan item 15: during the dry run, portal figures checked against the source system for 3 to 5 production accounts | Functional | ?? | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | REL-040 | Later: plan item 19: backups: one restore test; the SQL Agent jobs scripted for DB2 | Functional | ?? | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | REL-041 | Later: plan item 24: security review and secrets, starting with database credentials. Ambiguous: after go-live or sooner | Functional | ?? | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | REL-042 | Later: plan item 27: how closely UAT matches production | Functional | ?? | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | REL-043 | Later: plan item 28: a UAT2 environment closer to production, no test tools, safeguards kept. Ambiguous: how it fits the path to production (Monday review) | Functional | ?? | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | REL-045 | Later: plan item 31: bug capture from the testers' Teams chat through a read-only Microsoft 365 connector. Ambiguous: adopt it or not (Monday review) | Functional | ?? | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | REL-046 | Later: plan item 32: UAT exit criteria: all UAT 20 test cases pass, no open critical or high bugs, a sign-off period with Nick's and Luke's sign-off. Ambiguous: the period's length | Functional | 0 | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | REL-047 | Later: Pathway to Production section on the hub status page: every open critical, high and medium item blocking the production release, plus the go-live activities, each with owner and status (replaces SHELL-F-240). Ambiguous: how each PMBook marks critical, high and medium | Functional | ?? | Raised 07-12; hub-owned; severity source first |
| | X | REL-048 | Later: go-live check: Sync fees tested on production once deployed (UAT refuses the job, OFA-F-323) | Functional | 1 | Raised 07-12; after REL-016; Muhammed |
| | X | REL-024 | HK: Handover: training, user documents, sign-off | Functional | ?? | Unsized |
| | X | REL-034 | HK: Remove the unused database attachment store (PS, Adviser, Compliance APIs; OFA-F-032 retired) | Functional | ?? | After go-live |

## Shell (pointer: doc-only, idle; closed by Muhammed; parked at db7e8c978)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | SHELL-F-231 | Later: plan item 20: permission checks review; waits on ADVISOR-DASHBOARD-F-196 (plan item 4) | Functional | ?? | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | SHELL-F-233 | Later: plan items 25 + 36: one health check per API that PRTG polls and the developer page reads | Functional | 3 | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | SHELL-F-234 | Later: plan item 25: business alerts, a daily summary email and a support guide | Functional | 5 | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | SHELL-F-236 | Later: plan item 36: developer landing page; design row B186 first | Functional | ?? | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | SHELL-F-237 | Later: plan item 37: one ID per user action carried everywhere; browser errors captured | Functional | 5 | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | SHELL-F-238 | Later: PERF: plan item 37: slow procedures and deadlocks tracked, a log viewer; waits on SHELL-F-232 | Functional | ?? | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | SHELL-F-239 | Later: plan item 38: change alerts: feature switch, pilot group, email wall, Send all | Functional | 3 | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | SHELL-F-241 | Later: table-tools: save column choices per user between visits | Functional | ?? | Raised 07-12, held for intake |
| | X | SHELL-F-249 | Later: every table with the coloured chip (filter) bar shows it compact to begin with (Muhammed 07-12) | Functional | ?? | Backlog (Muhammed 07-12): toolkit status track opens folded; not built |
| | X | SHELL-F-243 | Later: the shell's own audit writes (switches, pilot group and role changes) into the audit store OFA-F-365 | Functional | 3 | Held for intake; OFA-F-365 on main (a43631ba7) |

## Portfolio Services (pointer: group 2 building; group 3 held (Muhammed); group 4 go given, UAT 20, after the current group: D2-09, D2-10b, F-357, B-601)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 2 | OFA-F-353 | UAT 20: plan items 13 + 34, rewritten by Muhammed 07-12: the Outbox screen enhanced: filters (type, status, recipient, date); bulk approve and bulk Don't send; the selected email opens in a bottom section where To and CC can be changed; bulk change of To and CC; never sent twice; Send all shows how many and to whom; every approval and To/CC change logged. No redirect, no allow-lists (plan item 12 dropped): the hold plus this control is the safeguard | Functional | 8 | ps / built, in review since 13:22; tier: affected |
| >> | 2 | OFA-F-355 | UAT 20: plan item 35: email wall, cut down by Muhammed (07-12): a confirmation box before a send, then a grace period (5 to 15 minutes) with Cancel before anything goes out. Not built: type SEND, alerts, holding the long-overdue, batches, roles; the Outbox (OFA-F-353) gives the fine control; ps rescopes and resizes the PMBook row to 5 | Functional | 5 | ps / building next, after F-353's review (migrations 0323, 0324); then one affected run for group 2 |
| held | 3 | OFA-F-347 | Later: plan item 6: a fake, redacted UAT master spreadsheet made by script from the UAT accounts, in 4 versions (baseline, same, changed, bad rows) | Functional | 3 | Group 3, one run: F-347 files first, then F-349, then F-345 (Muhammed 07-12: linked); held until his go; all ambiguities settled 07-12 (rulings), ready on his go; tier: affected, no stack (.NET tests on LocalDB) |
| held | 3 | OFA-F-345 | Later: master spreadsheet upload, as at go-live: day 1 the master; in the pilot only the selected accounts; later uploads add accounts new to the master; when the pilot is cleared the master again, and for every account already in the tool a choice: override the tool's data with the master, or keep the tool's data (new UI, design row O106). Tests: database tests, no stack | Functional | 5 | Group 3, one run: F-347 files first, then F-349, then F-345 (Muhammed 07-12: linked); held until his go; reworked by Muhammed 07-12 (rulings): ps rewrites the PMBook row and resizes; O106 to the designer; ready on his go |
| held | 3 | OFA-F-349 | Later: plan item 7: reset modes on UAT only: reset to empty then load a snapshot spreadsheet, and reset to December; a gap over OFA-F-326. Ambiguous: which snapshots; does Reset to December replace OFA-F-326's seed | Functional | 8 | Group 3, one run: F-347 files first, then F-349, then F-345 (Muhammed 07-12: linked); held until his go; all ambiguities settled 07-12 (rulings), ready on his go |
| | 4 | (UAT18 D2-09) | UAT 20: Luke: *Download to print and sign* on Separate Initial OFAs did nothing the first time and worked the second time. He also asks: (1) the Fixed/Estimate question should be the Adviser's, not the OFA Team's; (2) the tool should know whether the Adviser nominated a Reference Date; (3) the Adviser shouldn't be forced to give one, and the Initial OFA should carry the date wording only when one is given. Open question: when did it fail, so the test site's log can be read; default: re-test on UAT 19 and ask Luke to note the time of the next failure. Asks (1) to (3) need Luke and Muhammed to agree the design before sizing | Functional | ?? | will be OFA-F-379; go given (hub 07-12), ps group 4 after group 2; tier: affected; go given, UAT 20, after the current group |
| | 4 | (UAT18 D2-10b) | UAT 20: Luke (UAT 18 feedback, 06.12.26 copy 1): the OFA Team can preview the Initial OFA before *Prepare and send electronically* sends it, as *Download to print and sign* shows the document (Muhammed 07-12) | Functional | 3 | will be OFA-F-381; go given (hub 07-12), ps group 4 after group 2; tier: affected; go given, UAT 20, after the current group |
| | 4 | OFA-F-357 | Later: plan item 16: safe database scripts: versioned, safe to run twice, checked in review; on UAT run twice, run pending in order against a production schema copy, backup and transaction for data changes, compare schemas before go-live | Functional | 3 | go given (hub 07-12), ps group 4 after group 2; tier: affected; go given, UAT 20, after the current group |
| | 4 | OFA-B-601 | UAT 20: OFA dashboard Overview cards misaligned: lead figures, bar rows and legends don't line up across Days to expiry, Client closures, Needs attention (Muhammed 07-12; screenshot docs/design/screenshots/psdash-closure-alignment.png) | Functional | ?? | go given (hub 07-12), ps group 4; PMBook row with the code; go given, UAT 20, after the current group |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | (UAT18 D2-04c) | Later: Luke (UAT 18 feedback): a Reference Date more than 365 days ahead, or within 3 months of today, should ask the person to confirm, wherever a Reference Date is entered (he marked it for further discussion). Proposed: one shared confirmation on every Reference Date entry (by hand, *Add to the master*, *Correct the Reference Date*), once Luke settles the two limits. Open question: are 365 days and 3 months the limits, and do they apply on the Adviser's side too; default: those limits, on the OFA Team's screens only | Functional | 3 | After UAT 20 (Muhammed 07-12: HIGH only now); rank MED |
| | X | OFA-F-319 | Later: Go-live load brings in each arrangement's pre-go-live Complii OFA periods (with REL-017 and REL-036); ambiguous: the source and how far back | Functional | 3 | On hold |
| | X | OFA-F-321 | Later: The tool records an OFA period for each of its own renewals (new Source value, migration); ambiguous: which event, the span, who 'accepted by' is, No OFA and terminations | Functional | 3 | On hold; after F-319; the ambiguities go to Muhammed at build |
| | X | OFA-F-383 | Later: OFA dashboard > Overview, folded view: bars only, no numbers (Muhammed 07-12) | Functional | ?? | Backlog; ps raises the PMBook row with its next commit |
| | X | OFA-F-385 | Later: Back Office Requests: Send reminder option beside Close by hand; the email is a fixed template in a new wording slot, on the OFA Dashboard Wording page (OFA-F-387); first wording drafted by us (Muhammed 07-12) | Functional | ?? | Backlog; ps raises the PMBook row (PMBook row with the code); prerequisite for ADVISOR-DASHBOARD-F-202 |
| | X | OFA-F-387 | Later: OFA Dashboard > Wording: a wording page for every non-client email (adviser, OFA Team, back office, reminders); Compliance keeps only client wordings (Muhammed 07-12) | Functional | ?? | Backlog; ps raises the PMBook row with group 2 (PMBook row with the code); pairs with the Compliance row |
| | X | OFA-B-603 | Later: seeded issued notices fall back to the "[Test data] Renewal notice" stub when Chrome or the letterhead is missing; seed through the real renderer or fail loudly (Muhammed 07-12) | Functional | ?? | Backlog; PMBook row with the code; pairs with COMPLIANCE-DASHBOARD-F-065 |

## Portfolio Services 2 (pointer: G2 in Integration; G3 go given, UAT 20, after the current group: D2-01 + D2-02)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 2 | OFA-F-351 | UAT 20: plan item 8: the test date everywhere, stored procedures included, through one database "now"; audit keeps the real time; a gap over OFA-F-002 and SHELL-F-222. Ambiguous: does UAT get the time setter | Functional | 3 | ps2 / Integration since 13:23 (affected, ~25 min): 0321 re-based on main's latest usp_Answers_Save, usp_Cycle_MonthEnd and usp_Answers_AcceptNoOfa; allow-lists 0322's audit objects and 0299's usp_AccountGreeting_Set |
| >> | 2 | OFA-F-363 | UAT 20: plan item 8 part B: every business-date "now" in PS procedures goes through the database clock; audit stamps keep the real time | Functional | 5 | ps2 / Integration since 13:23 (G2 run, affected, ~25 min) |
| >> | 2 | OFA-F-359 | UAT 20: plan item 17: an automated check that scans the stored procedures for writes to other databases (Shaw Central, the warehouse stay read-only) | Functional | 3 | ps2 / Integration since 13:23 (G2 run, affected, ~25 min) |
| | 3 | (UAT18 D2-01) | UAT 20: Luke: terminating an OFA leaves its signing request open, so the Adviser and client keep getting follow-ups, and the account stays on the Renewal tracker and the Pending and Expired lists. Proposed: a termination voids the open signing request and records it in History; a terminated arrangement drops off the Renewal tracker (Adviser Dashboard) and Signing and expiry's Pending (Compliance Dashboard). Checked: today a request is cancelled only at its close date, on a resend or on a paper copy; the tracker and Pending half is unchecked. The void half can't be tested on the test site while e-signing is off there | Functional | 5 | will be OFA-F-375; UAT 20 (Muhammed 07-12: HIGH items now); built by ps2; PMBook row with the code; size at intake; go given, UAT 20, after the current group |
| | 3 | (UAT18 D2-02) | UAT 20: Luke: the OFA Team can't cancel a signing request, or send it again with corrected details (say a different fee), without terminating the OFA. Proposed: *Cancel the request* (voids it, recorded in History) and *Correct and send again* (re-made with the corrected details, replacing the old one). Today only a resend to another email address exists. Open question: which documents does it cover; default: renewal notices and Initial OFAs both. Can't be tested on the test site while e-signing is off | Functional | 8 | will be OFA-F-377; UAT 20 (Muhammed 07-12: HIGH items now); built by ps2; PMBook row with the code; size at intake; go given, UAT 20, after the current group |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | OFA-F-361 | Later: PERF: plan item 26: rerun the load tests on UAT 20 and publish the results to the status page; a gap over OFA-F-062 | Functional | 2 | Raised 07-12 by ps for ps2; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | OFA-B-497 | Later: PERF: the month-wide lock held through the issue; the 0315 fix was dropped (slower, more reads, untested lock order; ruling 05-12 05:29) | Functional | 1 | On hold, with speed round 2 |
| | X | OFA-B-525 | Later: PERF: Questionnaire_Read (highest definition, 0295): OPTION (RECOMPILE) on the statement that reuses a 13-code plan for one code; keep only if the one-code and 13-code reads both improve or hold | Functional | 2 | Parked for a cached-plan measurement; on hold, with speed round 2 |
| | X | OFA-F-308 | Later: the O70 Board Parity Check (1440px) and the @review-O70 scenario, then Done | Functional | 3 | Waits on Muhammed's O70 parity go |

## Advisor (pointer: group 4: ADVISOR-DASHBOARD-F-200 development since 13:52 (F-200)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 4 | ADVISOR-DASHBOARD-F-200 | Later: the Adviser Dashboard writes its own reads and changes into the audit store OFA-F-365 and sets ofa.real_person | Functional | 3 | advisor / development since 13:52 (F-200; SHELL-F-247 runs after compliance group A lands); tier: affected |
| held | 4 | SHELL-F-247 | UAT 20: runbook flow 3, Adviser flows | Functional | 8 | advisor / held (hub 07-12): paused by Muhammed, after UAT 20 |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | ADVISOR-DASHBOARD-F-196 | Later: plan item 4: Adviser transfers: what the new Adviser sees of an account moved to them. Ambiguous, for Karl or Nick: all history or from the transfer; does the old Adviser lose access at once; the old Adviser's notes, documents and messages; who reports and totals stay with; is the transfer recorded. Plan item 20 depends on it | Functional | ?? | Raised 07-12; waits on Karl or Nick, then Muhammed's priority |
| | X | ADVISOR-DASHBOARD-F-198 | Later: plan item 5: a Show all page size on every paged Adviser table, capped near 200 rows, "200 of N" at the cap; tested at 200, 400 and 1,000 rows. Ambiguous for Muhammed: label "All" or "200". Replaces the wishlist ask | Functional | 5 | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | ADVISOR-DASHBOARD-F-201 | Later: questionnaire table: always-on editors for Forecast ASF, Email (not the OFA inbox case), Payment Frequency and Next Reference Date, behind a feature switch, on in Development only; trial: Muhammed decides after seeing it; no design row until scheduled | Functional | ?? | Backlog (Muhammed 07-12): not scheduled; trial behind a switch when built |
| | X | ADVISOR-DASHBOARD-F-202 | Later: "My requests" renamed "Back Office Requests" as Portfolio Services calls it, with PS's options Close by hand and Send reminder email | Functional | ?? | Backlog (Muhammed 07-12); not built |

## Compliance (pointer: group A (23 pts): REL-044, SHELL-F-235, F-245, F-248; group B (8): SHELL-F-246 HELD (usage short, after UAT 20))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | A | REL-044 | UAT 20: plan item 29: new test runbooks from UAT 19 and UAT 20; Muhammed runs them first, then the testers (builds on REL-032) | Functional | 5 | compliance / building, group A (Phase 0 approved 13:28); tier: affected |
| >> | A | SHELL-F-235 | UAT 20: plan item 30: test runbooks run automatically in Playwright; depends on REL-044 | Functional | 5 | compliance / building, group A (Phase 0 approved 13:28); tier: affected |
| >> | A | SHELL-F-245 | UAT 20: runbook flow 1, the month cycle, in Playwright | Functional | 8 | compliance / building, group A (Phase 0 approved 13:28); tier: affected |
| >> | A | SHELL-F-248 | UAT 20: runbook flow 4, Compliance flows + read-only tours | Functional | 5 | compliance / building, group A (Phase 0 approved 13:28); tier: affected |
| held | B | SHELL-F-246 | UAT 20: runbook flow 2, OFA Team flows | Functional | 8 | queued (hub 07-12), compliance group B after group A; HELD (usage short, after UAT 20) |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | COMPLIANCE-DASHBOARD-F-063 | Later: the audit review screen: search and export the audit log | Functional | 3 | Held until design row C166 is Done |
| | X | REL-032 (time-travel flows) | Later: UAT runbook: end-to-end critical-path journeys run on a local stack with the test clock, one per branch; flow list to the hub first, then written | Docs | 5 | On hold; waits on Muhammed's A/B |
| | X | COMPLIANCE-DASHBOARD-F-064 | Later: Compliance wording page shows client wordings only (11 slots); the rest moves to OFA-F-387 | Functional | 3 | Backlog (Muhammed 07-12); PMBook row with the code; ships with OFA-F-387 |
| | X | COMPLIANCE-DASHBOARD-F-065 | Later: Closed month "Renewal notice as sent" PDFs are seeded placeholders ("[Test data] Renewal notice ..."); seed them through the real RenewalNotice wording and assembler (Muhammed 07-12; screenshot docs/design/screenshots/renewal-as-sent.png) | Functional | 2 | Backlog; tracking only; closes when OFA-B-603 lands |
