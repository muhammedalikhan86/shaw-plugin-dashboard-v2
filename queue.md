# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.


**Backlog** (Muhammed 07-12): each worker section ends with a `### Backlog (unscheduled)` table holding its Grp X rows (waiting, Later, Wishlist, unagreed). The table above it holds only scheduled work (>>, ready, numbered groups). When a backlog row is scheduled, move it up into the main table with a group number; when a new item is raised unscheduled, it goes straight into the backlog table. The checker reads both tables as the worker's queue.

**PERF** (Muhammed 07-12): every row about performance or speed (slow reads, locks, query plans, load tests, slow-procedure tracking) puts `PERF: ` straight after its `UAT <n>: `, `Later: ` or `Wishlist: ` tag, so the tag rule still holds. Add it when such a row is raised.
Updated: 2026-12-11 11:47

## Hub


1a. Onboarding test 1a on UAT 23 (not run yet): refresh UAT test data first, then the onboarding test in 4 with ps2's new file (10 rows, X91/X94/X99).
6. Sync fees on UAT is left as it is (SQL refuses the GridPay job there); test Sync fees on production once deployed (go-live check).
7. after compliance group B merges: docs/uat-runbook/compliance-officer.md 270-271 and 282 (12.6) to client-wordings-only; uat-20 copy untouched. After ps2 group 7 merges: uat-20/automation.md L105-108 wording (OFA-F-399)
8. Shell owes the live proof of Compliance 2.11, 11.1 and month-cycle 1.2/8.5 and OFA-B-639 are on main
20. Workers: none open (11-12); every worker queue is empty.
22. Stack windows: a stack for Muhammed from 11-12; it comes down before the UAT 24 release. Owed after the release: OFA-F-447 O140, OFA-F-308 O70 + @review-O70, OFA-F-445 O141, SHELL-F-270/F-269 board parity
30. Rerun the UAT load test, ADVISOR-DASHBOARD-B-250, SHELL-B-309, COMPLIANCE-DASHBOARD-B-210 and OFA-B-711 are released to UAT (blocks go-live, Muhammed 10-12)
33. Next designer round (rows to number, O147/B222 on): PS Audit log 13px over its card at 1440 with Keep open; Advisor Back Office Requests S-Account wraps 1440/1680 (Adviser and SM); O143 follow-up: spare 31px in Next Reference Date + Master status; shell board: Events Board setting still shows Log rows tab
34. Function complete reached 11-12 (Muhammed). Hub now: full test run, UAT 24 runbook (35), UAT 24 release. Still held: load-test rerun, speed round 2, onboarding 1a, next designer round, telemetry, 03-12 parity findings, SHELL-F-231. January: production go-live steps, dry run, backups, security review, handover.
35. Runbook for UAT 24 done 11-12 (4297c0e07, c4b4e9962). After the release, route to a worker: business-tests flow-16-initial-ofa.feature (adviser) still expects OFA Notification Form / Platform account / Send to the OFA Team (now Add an arrangement by hand / Platform / Submit); flow-13-15-initial-ofas.feature @skip 15.7 can be lifted.
36. Next designer round: O140 board shows 7 Action choices and an Action chip; the API gives only Changed (OFA-F-447)
38. Route to shell (after 16-12, with the parity checks): toolkit filter chip outlined + neutral Clear filters, per board (found in OFA-F-451 parity)
39. ps2 (11-12, Muhammed), go given: hide the PS Account lookup for UAT 24, same group as OFA-B-722; ID to be raised by ps2. Workers: targeted tests only.
40. SHELL-F-231 gaps are in UAT 25 (Muhammed 11-12): PS OFA-B-726 raised; advisor to mark B-258 not deliberate when next opened.
41. UAT 24 release: waiting on Muhammed push of main, then release_when_pushed runs it (stack down 11-12).

### On hold

1. Speed round 2: the slow reads left from the 03-12 UAT re-run (p95 5.0 s); target every query under 1 s at the peak; numbers in docs/hub/speed-log.md.
2. Telemetry collector (Muhammed, 02-12): plan in `docs/stash/telemetry/2026-12-02-telemetry-plan.md`; triage with Muhammed first.
3. Production pilot (Luke, 02-12) = the first go-live (REL-016, REL-017, REL-018, REL-035); needs OFA-F-297's adviser select modal (built, merges after the load test); Luke names the advisers.
4. Parity findings of 03-12 (all five components): each owning worker runs Findings Intake.

### Waiting on others

1. Lachlan: how to tell `OFACON` from `OFAREN` (Complii into DART group).

## Release plan

**UAT 23** (released 10-12 08:49; shell, Portfolio Services, Advisor Dashboard, Compliance Dashboard): see docs/releases.md.

**UAT 24**
0. On main: COMPLIANCE-DASHBOARD-B-209 Wording page: client wordings only (ccf67fcf8); OFA-B-700 Enter the answers: Salutation as a text field (eeea203ad); OFA-B-702 Review the answer: inline fields like Enter the answers (eeea203ad); SHELL-F-238 plan item 37: slow procedures and deadlocks tracked; SHELL-F-266 pilot gate takes a list of app-identity routes; SHELL-F-267 Logs viewer on the Developer page; SHELL-B-304 Layout measuring: Review no longer has the Change buttons (cdecbad20); ADVISOR-DASHBOARD-B-244 Adviser questionnaire table (b68680824); SHELL-B-306 Logs section: untyped LEVELCHIP index breaks the shell dev; SHELL-B-305 measuring.ts FRAME lacks a uat side (type error no gate (ea0bf0a1b); SHELL-B-307 Layout check: openPublishedMonth should prefer a published (ea0bf0a1b); SHELL-B-308 Layout check: drop the stale KNOWN entries (O17, B211 (d1f24457b); SHELL-B-309 Identity lookup: keep 30 min, refresh in the background (d1f24457b); OFA-F-443 OFA Audit log filter (733b8cdd9); OFA-B-703 OFA Audit log: test-data register entries are (733b8cdd9); OFA-B-705 Adviser emails greet the adviser by full name (733b8cdd9); COMPLIANCE-DASHBOARD-B-210 Identity lookup: keep 30 min, refresh in the background (2d405b845); SHELL-F-268 Table toolkit: multi-pick values filter with All/None and (9ca771aa3); OFA-F-444 Local test data carries the wordings as they are on UAT (0095ef57f); OFA-B-706 Remove the unused Change answer and Change signatory dialogs (0095ef57f); OFA-B-710 Business tests: fit the O130 inline answer-field steps to (0095ef57f); OFA-F-361 plan item 26: rerun the load tests on UAT 20 and publish; COMPLIANCE-DASHBOARD-B-211 closed-month Quarantine list overflows its card at 1440px (750b98073); SHELL-B-310 Layout check openers: skip when no month fits (97ed34aac); ADVISOR-DASHBOARD-B-240 Extend the hold for National (Muhammed 10-12: yes) (d2e4f9bf0); ADVISOR-DASHBOARD-B-245 Adviser screen: the four small reads stall together under (d2e4f9bf0); ADVISOR-DASHBOARD-B-246 Signatories: the Change how <name> signs comboboxes have a (d2e4f9bf0); ADVISOR-DASHBOARD-B-247 Questionnaire Tracking card ends 114px above the window (d2e4f9bf0); ADVISOR-DASHBOARD-B-248 POST /client-errors refused on the Adviser page (d2e4f9bf0); ADVISOR-DASHBOARD-B-249 (d2e4f9bf0); ADVISOR-DASHBOARD-B-250 Adviser screen: join the 4 small reads into one request (d2e4f9bf0); ADVISOR-DASHBOARD-B-252 Questionnaire width test measures the field only (8be818ba6); ADVISOR-DASHBOARD-B-253 Advisor chips in capitals, .06em spacing (8be818ba6); OFA-B-711 Identity lookup: fresh 6 h, served up to 12 h (d3a6d93fd); OFA-B-701 Issue refuses a month while the previous month end has not (d3a6d93fd); SHELL-F-269 Developer page Events timeline with filters (B221); SHELL-F-270 Developer page: health check matrix; SHELL-F-271 Shell chips in capitals, .06em spacing; SHELL-B-311 Layout check: clip fields to their scroll box before the; COMPLIANCE-DASHBOARD-B-212 All Compliance chips in capitals.06em spacing (4c93c033d); OFA-F-455 Reference Date more than 365 days or under 3 months ahead (fdea70126); ADVISOR-DASHBOARD-F-220 Start an OFA notification form = the by-hand window with (fc6bd5c0e); OFA-F-449 Logs record why an account is left out; OFA-F-445 OFA Dashboard Wording page; OFA-F-462 Adviser Start form side; OFA-F-454 By-hand window on Separate Initial OFAs with the 5 new; OFA-F-460 Material controls instead of underlined edits on both; OFA-F-458 Prepare and send preview like the renewals one; OFA-F-456 Download menu item beside Prepare and send electronically; ADVISOR-DASHBOARD-B-255 Questionnaire signatories (832b53c60); ADVISOR-DASHBOARD-B-256 Initial OFA start: platform account number takes free text (832b53c60); ADVISOR-DASHBOARD-B-257 Initial OFA start: more gap between Reference Date and (832b53c60); OFA-F-447 Audit log adopts the multi-pick filters (O140) (b886423be); OFA-F-308 the O70 Board Parity Check (1440px) and the @review-O70 (b886423be); OFA-B-718 Initial OFA tab: platform account number read-only with (b886423be); OFA-B-720 Initial OFA: Prepare and send electronically dialog holds (b886423be); OFA-B-715 PS load dialog lacks the board field list (12f50f1ae); OFA-B-717 All PS chips in capitals, .06em spacing (12f50f1ae); OFA-B-713 Enter the answers: multi-holder row (12f50f1ae); OFA-F-451 Account lookup: one S-Account (a11b859ea); OFA-F-453 Job run history read route for the shell Events timeline (a11b859ea); OFA-B-719 uspLeftOutAdd calls SYSUTCDATETIME directly (a11b859ea); SHELL-B-312 (9c0fcda68); OFA-B-721 fix the 0363 seed rows that sit outside a transaction (fac6990df); ADVISOR-DASHBOARD-F-221 Initial OFA start window (c0ff4dee0); SHELL-F-231 plan item 20: permission checks review (plan item 4); OFA-B-722 Initial OFAs Add by hand and Edit platform (1cea5f6be); OFA-B-724 (1cea5f6be).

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

## Shell (pointer: idle)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | SHELL-F-273 | UAT 25: shell audit log open only to the app identity and developers (Ambiguous) | Functional | 1 | shell / Raised 11-12 |
| | X | SHELL-F-274 | UAT 25: test ties each manifest permission to its API allowed groups | Functional | 1 | shell / Raised 11-12 |
| | X | SHELL-B-313 | UAT 25: permission review gap (see SHELL-F-231 review) | Functional | 1 | shell / Raised 11-12 |
| | X | SHELL-B-314 | UAT 25: permission review gap (see SHELL-F-231 review) | Functional | 1 | shell / Raised 11-12 |

## Portfolio Services (pointer: idle)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

## Portfolio Services 2 (pointer: group 1: OFA-B-728 go given (hub 11-12))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | OFA-B-728 | UAT 25: PS Audit log filters line up with the toolkit siblings and O140 | Functional | 1 | ps2 / go given (hub 11-12); tier: affected |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | OFA-B-726 | UAT 25: a DART Adviser move takes the open month across at once | Functional | 5 | ps2 / Raised 11-12 |

## Advisor (pointer: idle)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | ADVISOR-DASHBOARD-F-222 | UAT 25: test a DART Adviser move end to end (OFA part waits on PS) | Functional | 2 | advisor / Raised 11-12 |
| | X | ADVISOR-DASHBOARD-B-258 | UAT 25: Advisor API checks no group (waits on Muhammed: deliberate?) | Functional | 2 | advisor / Raised 11-12 |
| | X | ADVISOR-DASHBOARD-B-259 | UAT 25: dev role groups setting checked by environment where used | Functional | 1 | advisor / Raised 11-12 |

## Compliance (pointer: idle)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
