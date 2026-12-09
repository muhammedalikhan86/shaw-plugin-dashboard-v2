# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.


**Backlog** (Muhammed 07-12): each worker section ends with a `### Backlog (unscheduled)` table holding its Grp X rows (waiting, Later, Wishlist, unagreed). The table above it holds only scheduled work (>>, ready, numbered groups). When a backlog row is scheduled, move it up into the main table with a group number; when a new item is raised unscheduled, it goes straight into the backlog table. The checker reads both tables as the worker's queue.

**PERF** (Muhammed 07-12): every row about performance or speed (slow reads, locks, query plans, load tests, slow-procedure tracking) puts `PERF: ` straight after its `UAT <n>: `, `Later: ` or `Wishlist: ` tag, so the tag rule still holds. Add it when such a row is raised.
Updated: 2026-12-10 05:53

## Hub

**UAT 23 (Muhammed 09-12):** everything goes in (U23a ps2 + advisor, U23b ps, U23c shell + compliance, U23d advisor F-217); release waits for advisor U23d (Muhammed 09-12 19:0x), ready ~19:35; then Muhammed pushes main and the hub releases ~19:45. The load test on UAT 22 runs first.

1. Load test on UAT 22 done 15:33 (FAIL: p95 2.35 s, slowest screen 5.41 s, 0 errors; send tail not timed: the hold's 10-min grace after switch-off). UAT restored and refreshed. Results on the status page (v2 8d37f72). Send-tail re-time skipped for now (Muhammed 09-12).
1a. After the UAT 23 release: Refresh test data, then the onboarding test in 4 goes with ps2's new file (10 rows, X91/X94/X99).
3. ps2: OFA-F-435 rework before U23a merges (the test master overlapped the accounts the UAT refresh seeds); then the hub re-runs the UAT onboarding in 4 goes.
5. After 5 PM: full run (covers the owed shell G1 and compliance C runs), parity, runbooks; fix unambiguous bugs, critical/high first.
6. Sync fees on UAT is left as it is (SQL refuses the GridPay job there); test Sync fees on production once deployed (go-live check).
7. after compliance group B merges: docs/uat-runbook/compliance-officer.md 270-271 and 282 (12.6) to client-wordings-only; uat-20 copy untouched. After ps2 group 7 merges: uat-20/automation.md L105-108 wording (OFA-F-399)
8. Shell owes the live proof of Compliance 2.11, 11.1 and month-cycle 1.2/8.5 and OFA-B-639 are on main
9. UAT 23 held for Muhammed feedback 09-12 (12 points, routed to every worker; IDs to come). Then: full run, runbook update, runbook run, full parity, new issues list worked overnight. Release on Muhammed push in the morning.
11. OFA-B-687 dig: advisor (questionnaire save and Submit) and ps2 (PS review read) in parallel; owner fixes.
16. parity: advisor + compliance + ps (portfolio-services) board-only now; shell (shell + landing-page) after S2; built-app slots in stack order
18. shell parity (shell + landing-page): board-only now, stack after ps
20. shell S3: + dev-environment.md note: nx format:write reformats the whole repo in a worker checkout; run prettier on touched files (from compliance)
22. ask Muhammed (morning): may the National seat extend the hold? Board offers it; OFA DB lets only State Managers. SM-only until he rules; advisor raises a held item
23. shell S3: + seats.ts National comment (F-174 names the person)
24. ps2 P7 (URGENT, blocks UAT 23): Outbox regression, 4 reds, suspect P4; ID to come
26. stack order: shell S3 (now, short), ps2 P7, advisor U23g part 2, compliance C2, ps P8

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
0. On main: OFA-B-663 Seed renewal notice versions dated before the go-live (fdc08f210); ADVISOR-DASHBOARD-F-211 Account history shows only the adviser's own personal notes (98432c6e8); ADVISOR-DASHBOARD-F-213 Questionnaire tracking: Rows renamed Accounts (98432c6e8); ADVISOR-DASHBOARD-B-226 a shared S-Account shows the adviser in your scope (98432c6e8); COMPLIANCE-DASHBOARD-F-074 Audit log page leaves Compliance (54364863d); SHELL-F-261 Audit log card on the Developer page, with search and export (19d43b3d3); SHELL-F-262 Developer page cards 3 x 2, equal size, scroll inside (19d43b3d3); SHELL-B-145 Built /profile page overflows sideways at 1440; COMPLIANCE-DASHBOARD-F-075 Compliance change entries feed the Developer page Audit log (bc50a551e); OFA-F-433 screen half (API half on main) of Anniversary list bulk (ffead4ebc); OFA-F-434 Stage the master spreadsheet (ffead4ebc); OFA-F-435 Master spreadsheet for testing on UAT (ffead4ebc); OFA-B-665 after Load, say what was written and what was not (ffead4ebc); OFA-F-431 Initial OFA Waiting to be let in (4d10395b0); ADVISOR-DASHBOARD-F-217 Adviser sees a Rejected Initial OFA with the OFA Team's (eb34c11a1); ADVISOR-DASHBOARD-B-227 Account History shows note visibility as the board Only me (eb34c11a1); COMPLIANCE-DASHBOARD-F-077 Compliance API logs reach Shaw Central (connection string); ADVISOR-DASHBOARD-B-228 display name, never the LAN name (dd446e0cd); ADVISOR-DASHBOARD-F-218 retire the unused account-trail route (dd446e0cd); ADVISOR-DASHBOARD-F-219 Advisor API logs reach Shaw Central (connection string) (dd446e0cd); SHELL-F-263 API logs go to Shaw Central, the Shaw way (06ecd9b79); SHELL-F-264 traces and spans logged with the logs (06ecd9b79); SHELL-F-265 display name, never the LAN name, everywhere in the shell (06ecd9b79); OFA-F-442 Portfolio Services serves a notice PDF to Compliance (sent (f8a5cad2a); OFA-F-441 month moves to Issuance when quarantine answered and With (f8a5cad2a); OFA-F-440 issuance modal shows a counts table (publish, cull (f8a5cad2a); OFA-B-675 adviser review Excel export carries the changed values (f8a5cad2a); OFA-B-677 Enter the answers uses Material fields (text, date picker) (f8a5cad2a); OFA-B-679 display name, never the LAN name, in Portfolio Services (f8a5cad2a); OFA-B-685 fix the 3 PS .NET reds left by OFA-F-431 (0358 in-place (f8a5cad2a); SHELL-B-296 Developer health card contents match the B186 board (39516fbfe); SHELL-B-297 Developer Audit log person filter misses older matches (39516fbfe); SHELL-B-298 Developer health cards Release value and Unreachable / No (39516fbfe); COMPLIANCE-DASHBOARD-F-076 closed month shows the sent notice PDF (aae9514a9); COMPLIANCE-DASHBOARD-B-205 display names everywhere in Compliance (Quarantine export (aae9514a9); OFA-B-687 runbook flow-1 scenario 2 (75a620e55); OFA-F-436 OFA uploads and admin changes feed the Developer page Audit (d7de99807); OFA-F-437 OFA Audit log page in Portfolio Services, OFA events only (d7de99807); OFA-B-667 Local seed: S20349 through the OFA Notification Form (d7de99807); OFA-B-669 on the test site the Outbox says signing requests are not (d7de99807); OFA-B-671 Outbox Status filter has All, first and default (d7de99807); OFA-B-673 dates in emails and generated documents read 9 December 2028 (d7de99807); OFA-F-438 real client salutation through a new wording field (d7de99807); OFA-B-681 Back Office emails name the requester, not the login (e4326674a); OFA-B-683 Outbox, mail hold and the Audit log show names, not logins (e4326674a); OFA-B-688 runbook month-cycle step reads the old S-Account textbox (b7df8ae8b); OFA-B-689 runbook flow-03-08 reads the cull-list choice dialog (stale (fd21c1992); OFA-B-691 runbook flow-09-11 reads the lasting cancel outcome (fd21c1992); SHELL-B-299 table-tools heading hold, dropOf() 0 while no box (ef2384736); SHELL-B-300 e2e expectations still read shaw\jdoe after SHELL-F-265 (ef2384736); SHELL-B-301 layout views check skips a view link whose click leaves the (ef2384736).
10. shell (hub 09-12): equal size
13. ps2 (hub 09-12): say what was written and what was not
14. ps2 (hub 09-12): say what was written and what was not
16. advisor (hub 09-12): never the LAN name,
17. shell (hub 09-12): the Shaw way, never the LAN name
19. ps2 (hub 09-12): (text (publish, never the LAN name
21. advisor (hub 09-12): (connection
22. ps2 (hub 09-12): (0358
23. ps2 (hub 09-12): mail hold and the Audit log show names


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

## Shell (pointer: group S3: SHELL-B-302 go given (hub 10-12))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | S3 | SHELL-B-302 | Later: table-tools status card: 4px taller, legend 16px, info 8px, chevron colour | Functional | 2 | shell / go given (hub 10-12); tier: affected |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | SHELL-F-231 | Later: plan item 20: permission checks review (plan item 4) | Functional | ?? | Raised 07-12 |
| held | X | SHELL-F-238 | Later: PERF: plan item 37: slow procedures and deadlocks tracked, a log viewer; waits on SHELL-F-232 | Functional | ?? | shell / held (hub 09-12): |
| | X | SHELL-F-266 | Later: pilot gate takes a list of app-identity routes (server-to-server calls) | Functional | 2 | Later; from OFA-F-442 |

## Portfolio Services (pointer: idle)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | P8 | OFA-B-693 | Later: Exceptions add-to-master: Master status click blocked by an option overlay | Functional | ?? | go given (hub 10-12); PMBook row with the code |
| | P8 | OFA-B-695 | Later: header row: drop -4px on page-info, as the board | Functional | ?? | go given (hub 10-12); PMBook row with the code |
| | P8 | OFA-B-697 | Later: lift the stale overview Collapsed skip | Functional | ?? | go given (hub 10-12); PMBook row with the code |
| | P8 | OFA-B-699 | Later: test cases for 6 drawn states | Functional | ?? | go given (hub 10-12); PMBook row with the code |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | (UAT18 D2-04c) | Later: Luke (UAT 18 feedback): a Reference Date more than 365 days ahead, or within 3 months of today, should ask the person to confirm, wherever a Reference Date is entered (he marked it for further discussion). Proposed: one shared confirmation on every Reference Date entry (by hand, *Add to the master*, *Correct the Reference Date*), once Luke settles the two limits. Open question: are 365 days and 3 months the limits, and do they apply on the Adviser's side too; default: those limits, on the OFA Team's screens only | Functional | 3 |; rank MED |

## Portfolio Services 2 (pointer: group P7: OFA-B-690 go given (hub 10-12))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | P7 | OFA-B-690 | Later: Outbox 4 reds, prove on fresh test data | Functional | 2 | ps2 / go given (hub 10-12); tier: affected |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | OFA-F-361 | Later: PERF: plan item 26: rerun the load tests on UAT 20 and publish the results to the status page; a gap over OFA-F-062 | Functional | 2 | Raised 07-12 by ps for ps2 |
| | X | OFA-F-308 | Later: the O70 Board Parity Check (1440px) and the @review-O70 scenario, then Done | Functional | 3 | Waits on Muhammed's O70 parity go |
| | X | OFA-F-429 | Later: Renewal read returns replaced-notice facts: full O121 tip and export marker | Functional | 2 | |

## Advisor (pointer: group U23g: ADVISOR-DASHBOARD-B-229, ADVISOR-DASHBOARD-B-230, ADVISOR-DASHBOARD-B-232, ADVISOR-DASHBOARD-B-233, ADVISOR-DASHBOARD-B-234, ADVISOR-DASHBOARD-B-235, ADVISOR-DASHBOARD-B-236, ADVISOR-DASHBOARD-B-237, ADVISOR-DASHBOARD-B-238 Integration since 05:22 (affected); next: group next)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | U23g | ADVISOR-DASHBOARD-B-229 | Later: parity test gaps: T101, B200, O108 scenarios; lift T102, T100 @skip | Functional | 2 | advisor / Integration since 05:22 (affected) |
| >> | U23g | ADVISOR-DASHBOARD-B-230 | Later: DA tip adviser codes | Functional | 1 | advisor / Integration since 05:22 (affected) |
| held | U23g | ADVISOR-DASHBOARD-B-231 | Later: Arrangements banner while reading or failed | Functional | 2 | advisor / held (hub 10-12): out of U23g: needs a scope-matched pending-terminations count endpoint; next advisor group, size 2 |
| >> | U23g | ADVISOR-DASHBOARD-B-232 | Later: empty Expand all | Functional | 1 | advisor / Integration since 05:22 (affected) |
| >> | U23g | ADVISOR-DASHBOARD-B-233 | Later: DA Reporting date 12px | Functional | 1 | advisor / Integration since 05:22 (affected) |
| >> | U23g | ADVISOR-DASHBOARD-B-234 | Later: RT expand column | Functional | 1 | advisor / Integration since 05:22 (affected) |
| >> | U23g | ADVISOR-DASHBOARD-B-235 | Later: by-adviser 6px | Functional | 1 | advisor / Integration since 05:22 (affected) |
| >> | U23g | ADVISOR-DASHBOARD-B-236 | Later: Back Office Requests as T99 | Functional | 3 | advisor / Integration since 05:22 (affected) |
| >> | U23g | ADVISOR-DASHBOARD-B-237 | Later: 4px below the breadcrumb | Functional | 1 | advisor / Integration since 05:22 (affected) |
| >> | U23g | ADVISOR-DASHBOARD-B-238 | Later: National seat OFA views draw an Adviser page, not the SM controls | Functional | 2 | advisor / Integration since 05:22 (affected) |
| held | next | ADVISOR-DASHBOARD-B-239 | Later: National page line on the OFA views as the board | Functional | 1 | advisor / held (hub 10-12): next advisor group |
| held | next | ADVISOR-DASHBOARD-B-240 | Later: Extend the hold for National (waits on Muhammed) | Functional | 2 | advisor / held (hub 10-12): waits on Muhammed: may National extend the hold? |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

## Compliance (pointer: group C2: COMPLIANCE-DASHBOARD-B-206, COMPLIANCE-DASHBOARD-B-207 go given (hub 10-12))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | C2 | COMPLIANCE-DASHBOARD-B-206 | Later: Field library cells back to the secondary token | Functional | 2 | compliance / go given (hub 10-12); tier: affected |
| >> | C2 | COMPLIANCE-DASHBOARD-B-207 | Later: header row as the board (breadcrumb y77, card y108) | Functional | 2 | compliance / go given (hub 10-12); tier: affected |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | REL-032 (time-travel flows) | Later: UAT runbook: end-to-end critical-path journeys run on a local stack with the test clock, one per branch; flow list to the hub first, then written | Docs | 5 | On hold; waits on Muhammed's A/B |
