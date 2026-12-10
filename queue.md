# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.


**Backlog** (Muhammed 07-12): each worker section ends with a `### Backlog (unscheduled)` table holding its Grp X rows (waiting, Later, Wishlist, unagreed). The table above it holds only scheduled work (>>, ready, numbered groups). When a backlog row is scheduled, move it up into the main table with a group number; when a new item is raised unscheduled, it goes straight into the backlog table. The checker reads both tables as the worker's queue.

**PERF** (Muhammed 07-12): every row about performance or speed (slow reads, locks, query plans, load tests, slow-procedure tracking) puts `PERF: ` straight after its `UAT <n>: `, `Later: ` or `Wishlist: ` tag, so the tag rule still holds. Add it when such a row is raised.
Updated: 2026-12-10 12:10

## Hub


1a. Now (UAT 23 is out): refresh test data, then the onboarding test in 4 goes with ps2's new file (10 rows, X91/X94/X99).
6. Sync fees on UAT is left as it is (SQL refuses the GridPay job there); test Sync fees on production once deployed (go-live check).
7. after compliance group B merges: docs/uat-runbook/compliance-officer.md 270-271 and 282 (12.6) to client-wordings-only; uat-20 copy untouched. After ps2 group 7 merges: uat-20/automation.md L105-108 wording (OFA-F-399)
8. Shell owes the live proof of Compliance 2.11, 11.1 and month-cycle 1.2/8.5 and OFA-B-639 are on main
15. Tonight: OFA-F-308 O70 parity check (ps2).
20. Workers: all five live (advisor opened 10-12 for B-244)
22. Stack windows after ps2: shell (group 1 tests), then compliance and advisor (affected tests), then ps (F-443 parity)
23. Stack windows: advisor next (B-244 scenario + layout), then shell (group 1 tests), then ps2 artboard business tests; ps after its group 1 review
24. Designer: 2026-12-10 (b) round back (Muhammed 10-12); a helper syncs both rounds, then checks O134, O139, O140, O141, B211, B202, B206. B218 is built; B219 next prompt
25. Stack window: advisor (B-244) from 10:40; then ps2 browser slot (C139 + runbook flow 4, ~2 min)
26. After advisor window: helper runs PortfolioServices, AdvisorDashboard, ComplianceDashboard and Plugin0 .NET tests on main (Shell.Hosting changed in shell G1)
27. Next designer prompt: B218 (Developer page Logs section, SHELL-F-267 built) and B219 (Adviser questionnaire blank line)
29. Stack windows: shell layout (now) > ps F-443 (~40 min) > ps2 at Integration > per-API .NET tests
30. Rerun the UAT load test once ADVISOR-DASHBOARD-B-245 is released to UAT (blocks go-live, Muhammed 10-12)
31. Stack window: advisor G2 layout + B-248 console (after ps2 and shell rerun)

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
0. On main: COMPLIANCE-DASHBOARD-B-209 Wording page: client wordings only (ccf67fcf8); OFA-B-700 Enter the answers: Salutation as a text field (eeea203ad); OFA-B-702 Review the answer: inline fields like Enter the answers (eeea203ad); SHELL-F-238 plan item 37: slow procedures and deadlocks tracked; SHELL-F-266 pilot gate takes a list of app-identity routes; SHELL-F-267 Logs viewer on the Developer page; SHELL-B-304 Layout measuring: Review no longer has the Change buttons (cdecbad20); ADVISOR-DASHBOARD-B-244 Adviser questionnaire table (b68680824); SHELL-B-306 Logs section: untyped LEVELCHIP index breaks the shell dev; SHELL-B-305 measuring.ts FRAME lacks a uat side (type error no gate (ea0bf0a1b); SHELL-B-307 Layout check: openPublishedMonth should prefer a published (ea0bf0a1b).

## Designer rows (out with the designer)

Rounds 2026-12-10 and (b) are synced (ceaf170bb, 3c667b06b): every row Done. The next prompt carries B218, B219 and O142.

| Row | Item | For | Status |
|---|---|---|---|
| O128 | Stage the master spreadsheet dialog: filter by category and search (OFA-F-434) | ps2 | Drawn and built; ps2 marks it Done (row on its branch) |
| B218 | Developer page: Logs section (SHELL-F-267), drawn after the build | shell | Open |
| B219 | Adviser questionnaire table: the board stacks a blank line under every Payment frequency and Next Reference Date cell, so those fields sit higher than the rest of the row; keep every field on one line | advisor | Open |
| O142 | Enter the answers: ask the OFA Team reason for Q1-Q6 and show each answer own OFA Team note (OFA-F-244) | ps2 | Open |
| O143 | Arrangement record table is 35-79px wider than its card | ps | Open |
| O144 | Back Office Requests: the S-Account column wraps | ps | Open |
| B220 | Compliance Audit log is 13px wider than its card | compliance | Open |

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

## Shell (pointer: group 4: SHELL-B-308, SHELL-B-309 Integration since 12:08 (affected))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 4 | SHELL-B-308 | Later: Layout check: drop the stale KNOWN entries (O17, B211, B210 x2) and match the Expired report control | Functional | ?? | shell / Integration since 12:08 (affected) |
| >> | 4 | SHELL-B-309 | Later: Identity lookup: keep 30 min, refresh in the background, share one lookup (load test) | Functional | ?? | shell / Integration since 12:08 (affected) |
| | 5 | SHELL-F-268 | Later: Table toolkit: multi-pick values filter with All/None and type-to-add (O140) | Functional | ?? | PMBook row with the code |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | SHELL-F-231 | Later: plan item 20: permission checks review (plan item 4) | Functional | ?? | Raised 07-12 |

## Portfolio Services (pointer: group 1: OFA-B-703, OFA-F-443, OFA-B-705 Integration since 11:40 (affected))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | OFA-B-703 | Later: OFA Audit log: test-data register entries are developer-only, never on the OFA page | Functional | 2 | ps / Integration since 11:40 (affected) |
| >> | 1 | OFA-F-443 | Later: OFA Audit log filter: Who, Action, When range, S-Account, with All / None | Functional | 3 | ps / Integration since 11:40 (affected) |
| >> | 1 | OFA-B-705 | Later: Adviser emails greet the adviser by full name, never the adviser code (quarantine follow-up first) | Functional | 1 | ps / Integration since 11:40 (affected) |
| | 2 | OFA-F-445 | Later: OFA Dashboard Wording page: add the field library, as on the Compliance Wording page | Functional | 3 | group 2, after group 1 merges; board first (O141); PMBook row with the code |
| | 2 | OFA-B-711 | Later: Identity lookup: keep 30 min, refresh in the background, share one lookup (load test) | Functional | ?? | PMBook row with the code |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | (UAT18 D2-04c) | Later: Luke (UAT 18 feedback): a Reference Date more than 365 days ahead, or within 3 months of today, should ask the person to confirm, wherever a Reference Date is entered (he marked it for further discussion). Proposed: one shared confirmation on every Reference Date entry (by hand, *Add to the master*, *Correct the Reference Date*), once Luke settles the two limits. Open question: are 365 days and 3 months the limits, and do they apply on the Adviser's side too; default: those limits, on the OFA Team's screens only | Functional | 3 |; rank MED |
| | 2 | OFA-B-701 | Later: Issue refuses a month while the previous month end has not run; month-end job reports a stranded month once, not hourly | Functional | 2 | group 2 with OFA-F-445, tier: affected; PMBook row with the code |
| | X | OFA-F-447 | Later: Audit log adopts the multi-pick filters (O140); waits on SHELL-F-268 | Functional | ?? | PMBook row with the code; waits on SHELL-F-268 |

## Portfolio Services 2 (pointer: group 2: OFA-B-706, OFA-B-708, OFA-B-710 go given (hub 10-12))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 2 | OFA-B-706 | Later: Remove the unused Change answer and Change signatory dialogs | Housekeeping | 1 | ps2 / go given (hub 10-12); tier: affected |
| >> | 2 | OFA-B-708 | Later: Role mapping: the National seat writes as the State Manager role so it may extend a hold (for ADVISOR-DASHBOARD-B-240) | Functional | 1 | ps2 / go given (hub 10-12); tier: affected |
| >> | 2 | OFA-B-710 | Later: Business tests: fit the O130 inline answer-field steps to the board, so the review and enter scenarios run on the board again | Functional | 1 | ps2 / go given (hub 10-12); tier: affected |
| >> | 2 | OFA-F-444 | Later: Local test data carries the wordings as they are on UAT | Functional | 3 | go given (hub 10-12), group 2 running, tier: affected; PMBook row with the code |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | OFA-F-361 | Later: PERF: plan item 26: rerun the load tests on UAT 20 and publish the results to the status page; a gap over OFA-F-062 | Functional | 2 | Raised 07-12 by ps for ps2 |
| held | X | OFA-F-308 | Later: the O70 Board Parity Check (1440px) and the @review-O70 scenario, then Done | Functional | 3 | ps2 / held (hub 10-12): tonight: the O70 parity check (Muhammed 10-12) |

## Advisor (pointer: group 2: ADVISOR-DASHBOARD-B-240, ADVISOR-DASHBOARD-B-245, ADVISOR-DASHBOARD-B-246, ADVISOR-DASHBOARD-B-247, ADVISOR-DASHBOARD-B-248 go given (hub 10-12))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 2 | ADVISOR-DASHBOARD-B-240 | Later: Extend the hold for National (Muhammed 10-12: yes) | Functional | 2 | advisor / go given (hub 10-12); tier: affected |
| >> | 2 | ADVISOR-DASHBOARD-B-245 | Later: Adviser screen: the four small reads stall together under load (UAT 23 load test, 10 s each, p50 0.2 s) | Functional | ?? | advisor / go given (hub 10-12); tier: affected |
| >> | 2 | ADVISOR-DASHBOARD-B-246 | Later: Signatories: the Change how <name> signs comboboxes have a tip but no info icon | Functional | ?? | advisor / go given (hub 10-12); tier: affected |
| >> | 2 | ADVISOR-DASHBOARD-B-247 | Later: Questionnaire Tracking card ends 114px above the window bottom | Functional | ?? | advisor / go given (hub 10-12); tier: affected |
| >> | 2 | ADVISOR-DASHBOARD-B-248 | Later: POST /client-errors refused on the Adviser page | Functional | ?? | advisor / go given (hub 10-12); tier: affected |
| | 2 | ADVISOR-DASHBOARD-B-250 | Later: Adviser screen: join the 4 small reads into one request | Functional | ?? | go given (hub 10-12); PMBook row with the code |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

## Compliance (pointer: group 1: COMPLIANCE-DASHBOARD-B-210 Integration since 12:10 (affected))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | COMPLIANCE-DASHBOARD-B-210 | Later: Identity lookup: keep 30 min, refresh in the background, share one lookup (load test) | Functional | 2 | compliance / Integration since 12:10 (affected) |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
