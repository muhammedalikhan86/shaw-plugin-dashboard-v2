# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.


**Backlog** (Muhammed 07-12): each worker section ends with a `### Backlog (unscheduled)` table holding its Grp X rows (waiting, Later, Wishlist, unagreed). The table above it holds only scheduled work (>>, ready, numbered groups). When a backlog row is scheduled, move it up into the main table with a group number; when a new item is raised unscheduled, it goes straight into the backlog table. The checker reads both tables as the worker's queue.

**PERF** (Muhammed 07-12): every row about performance or speed (slow reads, locks, query plans, load tests, slow-procedure tracking) puts `PERF: ` straight after its `UAT <n>: `, `Later: ` or `Wishlist: ` tag, so the tag rule still holds. Add it when such a row is raised.
Updated: 2026-12-09 15:08

## Hub

**UAT 23 (Muhammed 09-12):** everything goes in (U23a ps2 + advisor, U23b ps, U23c shell + compliance, U23d advisor F-217); release about 17:00-17:30 after Muhammed pushes main. The load test on UAT 22 runs first.

1. Load test on UAT 22 (helper, Muhammed ruled 09-12 15:02): full runbook incl. settings + API restart; then cleanup, refresh, report. Stay off UAT until it is clean. The UAT 23 release and the onboarding re-run wait for it.
2. Merge advisor U23a (ff1123046): blocked, CONFLICT in docs/advisor-dashboard/project-management.md after shell's v210 pointers (983463124); advisor merges main in and re-sends.
3. ps2: OFA-F-435 rework before U23a merges (the test master overlapped the accounts the UAT refresh seeds); then the hub re-runs the UAT onboarding in 4 goes.
4. compliance: designer sync (Muhammed 09-12: the designer is done): sync-artboards, check the open rows, demo refresh local only; then back to U23c.
5. After 5 PM: full run (covers the owed shell G1 and compliance C runs), parity, runbooks; fix unambiguous bugs, critical/high first.
6. Sync fees on UAT is left as it is (SQL refuses the GridPay job there); test Sync fees on production once deployed (go-live check).
7. after compliance group B merges: docs/uat-runbook/compliance-officer.md 270-271 and 282 (12.6) to client-wordings-only; uat-20 copy untouched. After ps2 group 7 merges: uat-20/automation.md L105-108 wording (OFA-F-399)
8. Shell owes the live proof of Compliance 2.11, 11.1 and month-cycle 1.2/8.5 and OFA-B-639 are on main

### On hold

1. Speed round 2: the slow reads left from the 03-12 UAT re-run (p95 5.0 s); target every query under 1 s at the peak; numbers in docs/hub/speed-log.md.
2. Telemetry collector (Muhammed, 02-12): plan in `docs/stash/telemetry/2026-12-02-telemetry-plan.md`; triage with Muhammed first.
3. Production pilot (Luke, 02-12) = the first go-live (REL-016, REL-017, REL-018, REL-035); needs OFA-F-297's adviser select modal (built, merges after the load test); Luke names the advisers.
4. Parity findings of 03-12 (all five components): each owning worker runs Findings Intake.

### Waiting on others

1. Lachlan: how to tell `OFACON` from `OFAREN` (Complii into DART group).

## Release plan


**UAT 22** (released 09-12 11:57; shell, Landing Page, Portfolio Services, Advisor Dashboard, Compliance Dashboard, web and API each): see docs/releases.md.

**UAT 23**
0. On main: OFA-B-663 Seed renewal notice versions dated before the go-live (fdc08f210).
1. ps (hub 09-12): OFA-F-431 Initial OFA Waiting to be let in
3. advisor (hub 09-12): ADVISOR-DASHBOARD-F-211 Account history shows only the adviser's own
4. advisor (hub 09-12): ADVISOR-DASHBOARD-F-213 Questionnaire tracking: Rows renamed Accounts
5. advisor (hub 09-12): ADVISOR-DASHBOARD-F-217 Adviser sees a Rejected Initial OFA with the OFA
6. ps2 (hub 09-12): OFA-F-435 Master spreadsheet for testing on UAT
7. ps2 (hub 09-12): OFA-F-434 Stage the master spreadsheet
8. advisor (hub 09-12): ADVISOR-DASHBOARD-B-226 a shared S-Account shows the adviser in your
9. shell (hub 09-12): SHELL-F-261 Audit log card on the Developer page
10. shell (hub 09-12): SHELL-F-262 Developer page cards 3 x 2, equal size
11. compliance (hub 09-12): COMPLIANCE-DASHBOARD-F-074 Audit log page leaves Compliance
12. compliance (hub 09-12): COMPLIANCE-DASHBOARD-F-075 Compliance change entries feed the Developer page
13. ps2 (hub 09-12): say what was written and what was not
14. ps2 (hub 09-12): OFA-B-665 after Load, say what was written and what was not


## Designer rows (out with the designer)

The designer's 09-12 round is back (Muhammed, 09-12 15:00). compliance is syncing it and checking every row below; each row leaves once its check says Done.

Waiting on Muhammed, from the 2026-12-07 round: T99 chips (board colours or the build's grey); Sync fees done/failed buttons (board's Close or the build's).

| Row | Item | For | Status |
|---|---|---|---|
| B197 | shell.dc.html Preferences content scrolls 36px sideways at 1440 (B194 move regression) | shell | Back 09-12, being checked |
| B198 | Adviser board: Portfolio and Book of business still draw the scope line as text; info icon after breadcrumb like the other pages (B195 gap) | advisor | Back 09-12, being checked |
| O123 | OFA Settings > Wording board: Service questions CAT 1/CAT 2 say Expects 6/5 paragraphs, one per question (not takes no fields) | ps2 | Back 09-12, being checked |
| O124 | Compliance review board draws a dash for Product on a No Record finding not in Complii | ps | Back 09-12, being checked |
| O125 | Reject button + confirm with note on an adviser submission (OFA-F-431) | ps | Back 09-12, being checked |
| O126 | Anniversary list bulk quarantine/cull dialog: n of N, cancel all, single or separate notes (OFA-F-433); point 4 (bulk quarantine on the Anniversary list) dropped by add-on 09-12 | ps2 | Back 09-12, being checked |
| B199 | Adviser account history: own notes only with visibility (ADVISOR-DASHBOARD-F-211) | advisor | Back 09-12, being checked |
| B200 | Adviser questionnaire: Rows to Accounts, bulk quarantine (F-213, F-215) | advisor | Back 09-12, being checked |
| B201 | Adviser Initial OFAs: Rejected state with note, who, when (ADVISOR-DASHBOARD-F-217) | advisor | Back 09-12, being checked |
| O127 | Compliance board W46: v3 takes effect 02-09-2026 | ps | Back 09-12, being checked |
| O128 | Stage the master spreadsheet dialog: filter by category and search (OFA-F-434) | ps2 | Back 09-12, being checked |
| B202 | Developer page: Audit log table card + 3x2 equal-card grid with inner scroll | shell | Not in this round: shell draws it itself for UAT 23; the add-on goes in the next prompt |
| B203 | Adviser Initial OFAs: the Rejected row drawn 52px like every form row (46px now, no row menu; B201 follow-up) | advisor | Open |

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
| | X | REL-042 | Later: plan item 27: how closely UAT matches production | Functional | ?? | Raised 07-12 |
| | X | REL-043 | Later: plan item 28: a UAT2 environment closer to production, no test tools, safeguards kept. Ambiguous: how it fits the path to production (Monday review) | Functional | ?? | Raised 07-12 |
| | X | REL-045 | Later: plan item 31: bug capture from the testers' Teams chat through a read-only Microsoft 365 connector. Ambiguous: adopt it or not (Monday review) | Functional | ?? | Raised 07-12 |
| | X | REL-046 | Later: plan item 32: UAT exit criteria: all UAT 20 test cases pass, no open critical or high bugs, a sign-off period with Nick's and Luke's sign-off. Ambiguous: the period's length | Functional | 0 | Raised 07-12 |
| | X | REL-047 | Later: Pathway to Production section on the hub status page: every open critical, high and medium item blocking the production release, plus the go-live activities, each with owner and status (replaces SHELL-F-240). Ambiguous: how each PMBook marks critical, high and medium | Functional | ?? | Raised 07-12; hub-owned; severity source first |
| | X | REL-048 | Later: go-live check: Sync fees tested on production once deployed (UAT refuses the job, OFA-F-323) | Functional | 1 | Raised 07-12; after REL-016; Muhammed |
| | X | REL-024 | HK: Handover: training, user documents, sign-off | Functional | ?? | Unsized |
| | X | REL-034 | HK: Remove the unused database attachment store (PS, Adviser, Compliance APIs; OFA-F-032 retired) | Functional | ?? | After go-live |

## Shell (pointer: idle)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | U23c | SHELL-F-261 | UAT 23: Audit log card on the Developer page, with search and export | Functional | 5 | go given (hub 09-12); tier: affected |
| | U23c | SHELL-F-262 | UAT 23: Developer page cards 3 x 2, equal size, scroll inside | Functional | 2 | go given (hub 09-12) |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | SHELL-F-231 | Later: plan item 20: permission checks review (plan item 4) | Functional | ?? | Raised 07-12 |
| held | X | SHELL-F-238 | Later: PERF: plan item 37: slow procedures and deadlocks tracked, a log viewer; waits on SHELL-F-232 | Functional | ?? | shell / held (hub 09-12): |

## Portfolio Services (pointer: group U23b: OFA-F-431 go given (hub 09-12))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | U23b | OFA-F-431 | UAT 23: Initial OFA Waiting to be let in: reject an adviser submission (confirm + note) | Functional | 8 | ps / go given (hub 09-12); tier: affected |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | (UAT18 D2-04c) | Later: Luke (UAT 18 feedback): a Reference Date more than 365 days ahead, or within 3 months of today, should ask the person to confirm, wherever a Reference Date is entered (he marked it for further discussion). Proposed: one shared confirmation on every Reference Date entry (by hand, *Add to the master*, *Correct the Reference Date*), once Luke settles the two limits. Open question: are 365 days and 3 months the limits, and do they apply on the Adviser's side too; default: those limits, on the OFA Team's screens only | Functional | 3 |; rank MED |
| | X | OFA-F-436 | Later: OFA uploads and admin changes feed the Developer page Audit log | Functional | 3 | after OFA-F-431; waits on SHELL-F-261 contract on main; PMBook row with the code |

## Portfolio Services 2 (pointer: group U23a: OFA-F-433 Integration since 14:33 (affected))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | U23a | OFA-F-433 | Later: screen half (API half on main) of Anniversary list bulk quarantine/cull: n of N, cancel all, one note for all or one each | Functional | 5 | ps2 / Integration since 14:33 (affected) |
| | U23a | OFA-F-435 | UAT 23: Master spreadsheet for testing on UAT: accounts that link to UAT test data | Functional | ?? | go given (hub 09-12); PMBook row with the code |
| | U23a | OFA-F-434 | UAT 23: Stage the master spreadsheet: filter and search the unlinked accounts by category | Functional | ?? | go given (hub 09-12); PMBook row with the code |
| | U23a | OFA-B-665 | UAT 23: after Load, say what was written and what was not | Functional | 2 | go given (hub 09-12); after F-435 rework; PMBook row with the code |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | OFA-F-361 | Later: PERF: plan item 26: rerun the load tests on UAT 20 and publish the results to the status page; a gap over OFA-F-062 | Functional | 2 | Raised 07-12 by ps for ps2 |
| | X | OFA-F-308 | Later: the O70 Board Parity Check (1440px) and the @review-O70 scenario, then Done | Functional | 3 | Waits on Muhammed's O70 parity go |
| | X | OFA-F-429 | Later: Renewal read returns replaced-notice facts: full O121 tip and export marker | Functional | 2 | |

## Advisor (pointer: group U23a: ADVISOR-DASHBOARD-F-211, ADVISOR-DASHBOARD-F-213 Integration since 14:17 (affected); next: group U23d)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | U23a | ADVISOR-DASHBOARD-F-211 | UAT 23: Account history shows only the adviser's own personal notes (with visibility); OFA History stays | Functional | ?? | advisor / Integration since 14:17 (affected) |
| >> | U23a | ADVISOR-DASHBOARD-F-213 | UAT 23: Questionnaire tracking: Rows renamed Accounts | Functional | 1 | advisor / Integration since 14:17 (affected) |
| | U23a | ADVISOR-DASHBOARD-B-226 | UAT 23: a shared S-Account shows the adviser in your scope, not a random one | Functional | 2 | go given (hub 09-12); after F-211 |
| ready | U23d | ADVISOR-DASHBOARD-F-217 | UAT 23: Adviser sees a Rejected Initial OFA with the OFA Team's note, who and when (after OFA-F-431) | Functional | 3 | advisor / ready, group U23d (hub 09-12); tier: affected |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | ADVISOR-DASHBOARD-F-218 | Later: retire the unused account-trail route | Functional | 2 | advisor / Raised 09-12 |

## Compliance (pointer: idle)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | U23c | COMPLIANCE-DASHBOARD-F-074 | UAT 23: Audit log page leaves Compliance | Functional | 2 | go given (hub 09-12); tier: affected; merges with SHELL-F-261 |
| | U23c | COMPLIANCE-DASHBOARD-F-075 | UAT 23: Compliance change entries feed the Developer page Audit log | Functional | 2 | go given (hub 09-12); with F-074 |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | REL-032 (time-travel flows) | Later: UAT runbook: end-to-end critical-path journeys run on a local stack with the test clock, one per branch; flow list to the hub first, then written | Docs | 5 | On hold; waits on Muhammed's A/B |
