# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.


**Backlog** (Muhammed 07-12): each worker section ends with a `### Backlog (unscheduled)` table holding its Grp X rows (waiting, Later, Wishlist, unagreed). The table above it holds only scheduled work (>>, ready, numbered groups). When a backlog row is scheduled, move it up into the main table with a group number; when a new item is raised unscheduled, it goes straight into the backlog table. The checker reads both tables as the worker's queue.

**PERF** (Muhammed 07-12): every row about performance or speed (slow reads, locks, query plans, load tests, slow-procedure tracking) puts `PERF: ` straight after its `UAT <n>: `, `Later: ` or `Wishlist: ` tag, so the tag rule still holds. Add it when such a row is raised.
Updated: 2026-12-10 10:21

## Hub


1a. Now (UAT 23 is out): refresh test data, then the onboarding test in 4 goes with ps2's new file (10 rows, X91/X94/X99).
6. Sync fees on UAT is left as it is (SQL refuses the GridPay job there); test Sync fees on production once deployed (go-live check).
7. after compliance group B merges: docs/uat-runbook/compliance-officer.md 270-271 and 282 (12.6) to client-wordings-only; uat-20 copy untouched. After ps2 group 7 merges: uat-20/automation.md L105-108 wording (OFA-F-399)
8. Shell owes the live proof of Compliance 2.11, 11.1 and month-cycle 1.2/8.5 and OFA-B-639 are on main
13. UAT load test OFA-F-361 on UAT 23 running (hub helper, from 09:10); then refresh test data and the onboarding test (1a).
15. Tonight: OFA-F-308 O70 parity check (ps2).
20. Workers: all five live (advisor opened 10-12 for B-244)
22. Stack windows after ps2: shell (group 1 tests), then compliance and advisor (affected tests), then ps (F-443 parity)
23. Stack windows: advisor next (B-244 scenario + layout), then shell (group 1 tests), then ps2 artboard business tests; ps after its group 1 review
24. Designer: 2026-12-10 (b) round back (Muhammed 10-12); a helper syncs both rounds, then checks O134, O139, O140, O141, B211, B202, B206. B218 after SHELL-F-267 is built; B219 next prompt

### On hold

1. Speed round 2: the slow reads left from the 03-12 UAT re-run (p95 5.0 s); target every query under 1 s at the peak; numbers in docs/hub/speed-log.md.
2. Telemetry collector (Muhammed, 02-12): plan in `docs/stash/telemetry/2026-12-02-telemetry-plan.md`; triage with Muhammed first.
3. Production pilot (Luke, 02-12) = the first go-live (REL-016, REL-017, REL-018, REL-035); needs OFA-F-297's adviser select modal (built, merges after the load test); Luke names the advisers.
4. Parity findings of 03-12 (all five components): each owning worker runs Findings Intake.

### Waiting on others

1. Lachlan: how to tell `OFACON` from `OFAREN` (Complii into DART group).

## Release plan

**UAT 23** (released 10-12 08:49; shell, Portfolio Services, Advisor Dashboard, Compliance Dashboard): see docs/releases.md.

## Designer rows (out with the designer)

The 09-12 round is synced and merged (54364863d, 09-12): B198, B199, B200, B201, O123, O124, O125, O126, O127 checked Done and gone. The next prompt carries B202, B203 and O129, plus shell's B202 fixes (sample Plugin value "Shaw Portal", toolkit labels and order "Filter the list", "Export" before Columns), plus two add-ons: remove the Audit log from the designer's Compliance page (COMPLIANCE-DASHBOARD-F-074, else every sync brings it back), and O125's answer: yes, S20349 "Separate Initial OFA" is the right row (Accept + Reject); add one "Consent in the SOA" row beside it with Accept alone (ps 09-12).

Waiting on Muhammed, from the 2026-12-07 round: T99 chips (board colours or the build's grey); Sync fees done/failed buttons (board's Close or the build's).

| Row | Item | For | Status |
|---|---|---|---|
| O128 | Stage the master spreadsheet dialog: filter by category and search (OFA-F-434) | ps2 | Drawn and built; ps2 marks it Done (row on its branch) |
| B202 | Developer page: Audit log table card + 3x2 equal-card grid with inner scroll | shell | Drawn in the repo board by shell (6e70a4829); next prompt asks the designer to take it into their copy |
| B203 | Adviser Initial OFAs: the Rejected row drawn 52px like every form row (46px now, no row menu; B201 follow-up) | advisor | Next prompt (end of review-advisor-dashboard.md) |
| O129 | Stage the master spreadsheet: the post-Load snackbar drawn as the server summary plus Not written: why (n rows) (OFA-B-665) | ps2 | Open |
| B204 | Developer board (B202): sample Plugin value Shaw Portal, not Shell | shell | Open |
| B205 | Developer board (B202): toolkit bar uses the toolkit labels and order (Filter the list, Export before Show or hide columns) | shell | Open |
| O130 | Enter the answers: inline Material fields (select, input, date picker) and a required reason per changed answer; built words: Fill in or change each answer in AFTER. / Why the OFA Team changed it · required / Type the forecast in dollars. / Not before today and not after the filled-in date. | ps2 | Open |
| O131 | Issue the month: counts table (headers What happens / S-Accounts; rows To publish / To the cull list / Still in quarantine); held S-Account list removed | ps2 | Open |
| B206 | Shell-Pilots: no Login column, no login in the add-member picker, history text shows the name only | shell | Open |
| B207 | Shell-ActAs: display names on the chip, Currently acting as, Recent list and test-account row titles | shell | Open |
| B208 | Shell-Developer Loaded: Acting as column shows display names, not logins (3 rows) | shell | Open |
| B209 | Compliance closed month: notice PDF not-sent state (new Demo choice under Open as sent / PDF as sent, line: Not sent yet. This is the notice as it will be sent.) | compliance | Open |
| O132 | OFA-F-437 | ps | Open |
| O133 | OFA-B-669 | ps | Open |
| B210 | COMPLIANCE-board-widths | compliance | Open |
| O134 | OFA-board-widths | ps | Open |
| B211 | ADVISOR-board-widths | advisor | Open |
| O135 | OFA-F-377 | ps | Open |
| O136 | OFA-F-377 | ps | Open |
| O137 | OFA-F-409 | ps | Open |
| O138 | OFA-B-386 | ps | Open |
| B212 | SHELL-no-access-page | shell | Open |
| B213 | SHELL-profile-states | shell | Open |
| B214 | SHELL-photo-and-search | shell | Open |
| B215 | ADVISOR-status-card-open | advisor | Open |
| B216 | ADVISOR-tracking-filter-accounts | advisor | Open |
| B217 | COMPLIANCE-field-library-today-format | compliance | Open |
| B218 | Developer page: Logs section (SHELL-F-267), drawn after the build | shell | Open |
| O139 | Review the answer dialog: inline fields as Enter the answers (OFA-B-702); Salutation a text field, required fields red (OFA-B-700) | ps2 | Open |
| O140 | OFA Audit log filter: Who, Action, When from/to, S-Account, with All/None (OFA-F-443) | ps | Open |
| O141 | OFA Dashboard > Settings > Wording: the field library beside the editor, as Compliance Wording draws it | ps | Open |
| B219 | Adviser questionnaire table: the board stacks a blank line under every Payment frequency and Next Reference Date cell, so those fields sit higher than the rest of the row; keep every field on one line | advisor | Open |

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

## Shell (pointer: group 1: SHELL-F-238, SHELL-F-266 Integration since 10:18 (affected); next: group 2)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | SHELL-F-238 | Later: PERF: plan item 37: slow procedures and deadlocks tracked, a log viewer; waits on SHELL-F-232 | Functional | ?? | shell / Integration since 10:18 (affected) |
| >> | 1 | SHELL-F-266 | Later: pilot gate takes a list of app-identity routes (server-to-server calls) | Functional | 2 | shell / Integration since 10:18 (affected) |
| | 1 | SHELL-F-267 | Later: Logs viewer on the Developer page: filter by action ID, trace ID, person, plugin, time, level | Functional | 5 | PMBook row with the code |
| ready | 2 | SHELL-B-304 | Later: Layout measuring: Review no longer has the Change buttons; measure the inline fields | Functional | 1 | shell / ready, group 2 (hub 10-12); tier: affected |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | SHELL-F-231 | Later: plan item 20: permission checks review (plan item 4) | Functional | ?? | Raised 07-12 |

## Portfolio Services (pointer: idle)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | 1 | OFA-B-703 | Later: OFA Audit log: test-data register entries are developer-only, never on the OFA page | Functional | 2 | go given (hub 10-12), tier: affected; PMBook row with the code |
| | 1 | OFA-F-443 | Later: OFA Audit log filter: Who, Action, When range, S-Account, with All / None | Functional | 3 | go given (hub 10-12); PMBook row with the code |
| | 1 | OFA-B-705 | Later: Adviser emails greet the adviser by full name, never the adviser code (quarantine follow-up first) | Functional | 1 | go given (hub 10-12); PMBook row with the code |
| | 2 | OFA-F-445 | Later: OFA Dashboard Wording page: add the field library, as on the Compliance Wording page | Functional | 3 | group 2, after group 1 merges; board first (O141); PMBook row with the code |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | (UAT18 D2-04c) | Later: Luke (UAT 18 feedback): a Reference Date more than 365 days ahead, or within 3 months of today, should ask the person to confirm, wherever a Reference Date is entered (he marked it for further discussion). Proposed: one shared confirmation on every Reference Date entry (by hand, *Add to the master*, *Correct the Reference Date*), once Luke settles the two limits. Open question: are 365 days and 3 months the limits, and do they apply on the Adviser's side too; default: those limits, on the OFA Team's screens only | Functional | 3 |; rank MED |
| | 2 | OFA-B-701 | Later: Issue refuses a month while the previous month end has not run; month-end job reports a stranded month once, not hourly | Functional | 2 | group 2 with OFA-F-445, tier: affected; PMBook row with the code |

## Portfolio Services 2 (pointer: ready: group 2 (OFA-B-706))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | 1 | OFA-B-700 | Later: Enter the answers: Salutation as a text field; empty required fields outlined in red | Functional | 2 | go given (hub 10-12), tier: affected; PMBook row with the code |
| | 1 | OFA-B-702 | Later: Review the answer: inline fields like Enter the answers, no underlined buttons | Functional | 3 | go given (hub 10-12); PMBook row with the code |
| | 2 | OFA-F-444 | Later: Local test data carries the wordings as they are on UAT | Functional | 3 | go given (hub 10-12), after group 1; PMBook row with the code |
| ready | 2 | OFA-B-706 | Later: Remove the unused Change answer and Change signatory dialogs | Housekeeping | 1 | ps2 / ready, group 2 (hub 10-12); tier: affected |
| | 2 | OFA-B-708 | Later: Role mapping: the National seat writes as the State Manager role so it may extend a hold (for ADVISOR-DASHBOARD-B-240) | Functional | 1 | group 2 with F-444 and B-706; blocks ADVISOR-DASHBOARD-B-240; PMBook row with the code |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | OFA-F-361 | Later: PERF: plan item 26: rerun the load tests on UAT 20 and publish the results to the status page; a gap over OFA-F-062 | Functional | 2 | Raised 07-12 by ps for ps2 |
| held | X | OFA-F-308 | Later: the O70 Board Parity Check (1440px) and the @review-O70 scenario, then Done | Functional | 3 | ps2 / held (hub 10-12): tonight: the O70 parity check (Muhammed 10-12) |

## Advisor (pointer: ready: group next (ADVISOR-DASHBOARD-B-240))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| ready | next | ADVISOR-DASHBOARD-B-240 | Later: Extend the hold for National (waits on Muhammed) | Functional | 2 | advisor / released from hold (hub 10-12): Muhammed 10-12: National may extend |
| | 1 | ADVISOR-DASHBOARD-B-244 | Later: Adviser questionnaire table: an edited cell shows its old value under the field and the field jumps up; keep every field on one line | Functional | 2 | building (advisor, since 10:01), tier: affected; PMBook row with the code |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

## Compliance (pointer: group 1: COMPLIANCE-DASHBOARD-B-209 Integration since 09:45 (affected))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | COMPLIANCE-DASHBOARD-B-209 | Later: Wording page: client wordings only; the Pending and Expired report emails leave it | Functional | 1 | compliance / Integration since 09:45 (affected) |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | REL-032 (time-travel flows) | Later: UAT runbook: end-to-end critical-path journeys run on a local stack with the test clock, one per branch; flow list to the hub first, then written | Docs | 5 | On hold; waits on Muhammed's A/B |
