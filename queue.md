# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.


**Backlog** (Muhammed 07-12): each worker section ends with a `### Backlog (unscheduled)` table holding its Grp X rows (waiting, Later, Wishlist, unagreed). The table above it holds only scheduled work (>>, ready, numbered groups). When a backlog row is scheduled, move it up into the main table with a group number; when a new item is raised unscheduled, it goes straight into the backlog table. The checker reads both tables as the worker's queue.

**PERF** (Muhammed 07-12): every row about performance or speed (slow reads, locks, query plans, load tests, slow-procedure tracking) puts `PERF: ` straight after its `UAT <n>: `, `Later: ` or `Wishlist: ` tag, so the tag rule still holds. Add it when such a row is raised.
Updated: 2026-12-11 16:01

## Hub


Onboarding test 1a on UAT 24, running now (helper, 11-12): refresh UAT test data first, then the onboarding test in 4 with ps2 new file (10 rows, X91/X94/X99). Before Luke starts.
6. Sync fees on UAT is left as it is (SQL refuses the GridPay job there); test Sync fees on production once deployed (go-live check).
7. after compliance group B merges: docs/uat-runbook/compliance-officer.md 270-271 and 282 (12.6) to client-wordings-only; uat-20 copy untouched. After ps2 group 7 merges: uat-20/automation.md L105-108 wording (OFA-F-399)
8. Shell owes the live proof of Compliance 2.11, 11.1 and month-cycle 1.2/8.5 and OFA-B-639 are on main
20. Workers: shell, advisor, ps2 on UAT 25 (11-12); conservation mode, affected tests only, no full runs or parity checks.
22. Stack windows: a stack for Muhammed from 11-12; it comes down before the UAT 24 release. Owed after the release: OFA-F-447 O140, OFA-F-308 O70 + @review-O70, OFA-F-445 O141, SHELL-F-270/F-269 board parity
30. Rerun the UAT load test, ADVISOR-DASHBOARD-B-250, SHELL-B-309, COMPLIANCE-DASHBOARD-B-210 and OFA-B-711 are released to UAT (blocks go-live, Muhammed 10-12)
33. Next designer round (rows to number, O147/B222 on): PS Audit log 13px over its card at 1440 with Keep open; Advisor Back Office Requests S-Account wraps 1440/1680 (Adviser and SM); O143 follow-up: spare 31px in Next Reference Date + Master status; shell board: Events Board setting still shows Log rows tab
34. Function complete reached 11-12 (Muhammed). Hub now: full test run, UAT 24 runbook (35), UAT 24 release. Still held: load-test rerun, speed round 2, onboarding 1a, next designer round, telemetry, 03-12 parity findings, SHELL-F-231. January: production go-live steps, dry run, backups, security review, handover.
35. Runbook for UAT 24 done 11-12 (4297c0e07, c4b4e9962). After the release, route to a worker: business-tests flow-16-initial-ofa.feature (adviser) still expects OFA Notification Form / Platform account / Send to the OFA Team (now Add an arrangement by hand / Platform / Submit); flow-13-15-initial-ofas.feature @skip 15.7 can be lifted.
36. Next designer round: O140 board shows 7 Action choices and an Action chip; the API gives only Changed (OFA-F-447)
38. Route to shell (after 16-12, with the parity checks): toolkit filter chip outlined + neutral Clear filters, per board (found in OFA-F-451 parity)
39. ps2 (11-12, Muhammed), go given: hide the PS Account lookup for UAT 24, same group as OFA-B-722; ID to be raised by ps2. Workers: targeted tests only.
40. SHELL-F-231 gaps are in UAT 25 (Muhammed 11-12): PS OFA-B-726 raised; advisor to mark B-258 not deliberate when next opened.
41. advisor (11-12, Muhammed): ADVISOR-DASHBOARD-B-260 parked (on its branch, cb805e9f4): bulk answer save 503 at 30 s on UAT, a 30 s lock wait after the Issue; not reproduced locally. Query Store now on in Misc (11-12); the next UAT load test reads it for the holder.
42. UAT 24 load test re-run (11-12, Muhammed): catch the bulk-save blocker with Query Store; then fix it and the two slow spots.
43. Later: raise a Portfolio Services item to speed up the ArrangementEvent writes (usp_Trail_Write, usp_Answers_Submit) for the UAT 24 load-test p95 (2.15 s, target 2 s), then re-run the load test. ADVISOR-DASHBOARD-B-260 (30 s stall) parked until it recurs.

### On hold

1. Speed round 2: the slow reads left from the 03-12 UAT re-run (p95 5.0 s); target every query under 1 s at the peak; numbers in docs/hub/speed-log.md.
2. Telemetry collector (Muhammed, 02-12): plan in `docs/stash/telemetry/2026-12-02-telemetry-plan.md`; triage with Muhammed first.
3. Production pilot (Luke, 02-12) = the first go-live (REL-016, REL-017, REL-018, REL-035); needs OFA-F-297's adviser select modal (built, merges after the load test); Luke names the advisers.
4. Parity findings of 03-12 (all five components): each owning worker runs Findings Intake.

### Waiting on others

1. Lachlan: how to tell `OFACON` from `OFAREN` (Complii into DART group).

## Release plan

**UAT 24** (released 11-12 12:02; shell, Portfolio Services, Advisor Dashboard, Compliance Dashboard): see docs/releases.md.

**UAT 25**
1. shell (hub 11-12): SHELL-F-273 shell audit log open only to the app identity and
2. shell (hub 11-12): SHELL-F-274 test ties each manifest permission to its API
3. shell (hub 11-12): SHELL-B-313 permission review gap (see)
4. shell (hub 11-12): SHELL-B-314 permission review gap (see)
5. advisor (hub 11-12): ADVISOR-DASHBOARD-F-222 test a DART Adviser move end to end (OFA part
6. advisor (hub 11-12): ADVISOR-DASHBOARD-B-258 Advisor API checks no group (waits on Muhammed
7. advisor (hub 11-12): ADVISOR-DASHBOARD-B-259 dev role groups setting checked by environment
8. ps2 (hub 11-12): OFA-B-726 a DART Adviser move takes the open month across
9. ps2 (hub 11-12): OFA-B-728 PS Audit log filters line up with the toolkit
10. ps (hub 11-12): COMPLIANCE-DASHBOARD-B-213 Compliance API admits the developer group its

## Designer rows (out with the designer)

Round 2026-12-10 (c) sent by Muhammed (10-12): O142, O143, O144, O145, B218, B219, B220, B221, plus his direct ask that the Developer health section becomes a check matrix (settled, see rulings). Sync when the designer says done.

| Row | Item | For | Status |
|---|---|---|---|
| O128 | Stage the master spreadsheet dialog: filter by category and search (OFA-F-434) | ps2 | Drawn and built; ps2 marks it Done (row on its branch) |
| O143 | Arrangement record table is 35-79px wider than its card | ps | Open |
| O146 | PS Audit log: the S-Account filter box for rows with no S-Account reads No S-Account (OFA-F-447) | ps2 | Open |
| O147 | PS send dialog keeps only a note (OFA-B-720) | ps2 | Open |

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
| | X | REL-038 | Later: plan item 14: production dry run on UAT (or UAT2): production data loaded behind UAT's safeguards, the first real master spreadsheet load; access limited, a wipe date agreed, the email wall holds | Functional | ?? | Raised 07-12 |
| | X | REL-039 | Later: plan item 15: during the dry run, portal figures checked against the source system for 3 to 5 production accounts | Functional | ?? | Raised 07-12 |
| | X | REL-040 | Later: plan item 19: backups: one restore test; the SQL Agent jobs scripted for DB2 | Functional | ?? | Raised 07-12 |
| | X | REL-041 | Later: plan item 24: security review and secrets, starting with database credentials. Ambiguous: after go-live or sooner | Functional | ?? | Raised 07-12 |
| | X | REL-046 | Later: plan item 32: UAT exit criteria: all UAT 20 test cases pass, no open critical or high bugs, a sign-off period with Nick's and Luke's sign-off. Ambiguous: the period's length | Functional | 0 | Raised 07-12 |
| | X | REL-047 | Later: Pathway to Production section on the hub status page: every open critical, high and medium item blocking the production release, plus the go-live activities, each with owner and status (replaces SHELL-F-240). Ambiguous: how each PMBook marks critical, high and medium | Functional | ?? | Raised 07-12; hub-owned; severity source first |
| | X | REL-048 | Later: go-live check: Sync fees tested on production once deployed (UAT refuses the job, OFA-F-323) | Functional | 1 | Raised 07-12; after REL-016; Muhammed |
| | X | REL-024 | HK: Handover: training, user documents, sign-off | Functional | ?? | Unsized |
| | X | REL-034 | HK: Remove the unused database attachment store (PS, Adviser, Compliance APIs; OFA-F-032 retired) | Functional | ?? | After go-live |

## Shell (pointer: group 1: SHELL-F-273, SHELL-F-274, SHELL-B-313, SHELL-B-314 go given (hub 11-12))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | SHELL-F-273 | UAT 25: shell audit log open only to the app identity and developers (Ambiguous) | Functional | 1 | shell / go given (hub 11-12); tier: affected |
| >> | 1 | SHELL-F-274 | UAT 25: test ties each manifest permission to its API allowed groups | Functional | 1 | shell / go given (hub 11-12); tier: affected |
| >> | 1 | SHELL-B-313 | UAT 25: permission review gap (see SHELL-F-231 review) | Functional | 1 | shell / go given (hub 11-12); tier: affected |
| >> | 1 | SHELL-B-314 | UAT 25: permission review gap (see SHELL-F-231 review) | Functional | 1 | shell / go given (hub 11-12); tier: affected |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

## Portfolio Services (pointer: idle)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| held | X | COMPLIANCE-DASHBOARD-B-213 | UAT 25: Compliance API admits the developer group its manifest names | Functional | 1 | ps / held (hub 11-12): widening reverses COMPLIANCE-DASHBOARD-F-002 (developers only via Act As); Muhammed picks: accept as designed, drop dev group from manifest, or widen |

## Portfolio Services 2 (pointer: group 1: OFA-B-728, OFA-B-726 go given (hub 11-12))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | OFA-B-728 | UAT 25: PS Audit log filters line up with the toolkit siblings and O140 | Functional | 1 | ps2 / go given (hub 11-12); tier: affected |
| >> | 1 | OFA-B-726 | UAT 25: a DART Adviser move takes the open month across at once | Functional | 5 | ps2 / go given (hub 11-12); tier: affected |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

## Advisor (pointer: group 1: ADVISOR-DASHBOARD-B-258, ADVISOR-DASHBOARD-B-259 go given (hub 11-12); next: group 2)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | ADVISOR-DASHBOARD-B-258 | UAT 25: Advisor API checks no group (waits on Muhammed: deliberate?) | Functional | 2 | advisor / go given (hub 11-12); tier: affected |
| >> | 1 | ADVISOR-DASHBOARD-B-259 | UAT 25: dev role groups setting checked by environment where used | Functional | 1 | advisor / go given (hub 11-12); tier: affected |
| ready | 2 | ADVISOR-DASHBOARD-F-222 | UAT 25: test a DART Adviser move end to end (OFA part waits on PS) | Functional | 2 | advisor / ready, group 2 (hub 11-12); tier: affected |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

## Compliance (pointer: idle)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
