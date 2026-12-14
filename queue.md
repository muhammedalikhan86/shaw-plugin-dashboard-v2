# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.

Updated: 2026-12-15 02:11

## Hub

| # | Item | Owner | Status / depends on |
|---|---|---|---|
| 1 | Resume at 02:05 on 15-12 (weekly reset): open the workers, wait a few minutes, brief them, run the queued groups | hub | Timer set |
| 2 | Sync ALL boards (O161 and its change-request follow-up, and Muhammed's later board changes), fold the changes into worker queues, unhold OFA-F-487 into ps G3 | hub | After the 02:00 reset |
| 3 | Adviser business tests adjusted to the 14-12 changes: flow-16 new screen words; lift @skip 15.7 in flow-13-15 | advisor | With advisor G1 |
| 4 | Toolkit filter chip outlined, Clear filters neutral, per board | shell | With shell G3 |
| 5 | Board parity tests adjusted to the 14-12 changes (OFA-F-447 O140, OFA-F-308 O70, OFA-F-445 O141, SHELL-F-270, SHELL-F-269); runbooks updated for the 14-12 changes (with compliance-officer.md 12.6 and uat-20/automation.md OFA-F-399 wording) | hub | Before the complete run |
| 7 | Complete test run and parity checks, with REL-012's automatic checks (authorised by Muhammed 14-12); the parity report lists every place app and board go sideways, first what was built ahead of the board in the function-first window from 10-12 (e.g. ADVISOR-DASHBOARD-F-220), for Muhammed to rule which side is right, delivered as the parity resolver page (built vs board pair and breadcrumb per finding; pick Keep the app or Keep the board; comment; rank to build or fix first; copy all; template: artifact "Parity findings") | hub | After every UAT 26 group is merged and 3-6 are done |
| 8 | Live proof of Compliance 2.11, 11.1 and month cycle 1.2 and 8.5 | shell | Owed |
| 9 | Self-triage, once every bug and issue from the run is piled up: triage them together, queue one only with concrete evidence it is a bug and not intended behaviour (else leave it for Muhammed's morning triage), then group the taken ones into the best groups per worker with the hub setting Developer/Reviewer, test tier, Integration and Review | hub | After 7, when the run has finished |


### Backlog (unscheduled)

| # | Item | Owner | Status / depends on |
|---|---|---|---|
| 1 | Speed round 2: the slow reads left from the 03-12 UAT re-run (p95 5.0 s); every query under 1 s at the peak (docs/hub/speed-log.md) | hub | On hold |
| 2 | Telemetry collector (`docs/stash/telemetry/2026-12-02-telemetry-plan.md`) | Muhammed | On hold; triage first |
| 3 | Production pilot: deploy to production at function complete (UAT 26), then onboard a few users and accounts (REL-016, REL-017, REL-018, REL-035) | Muhammed | Luke names the advisers |
| 4 | Parity findings of 03-12, all five components: Findings Intake by each owner | workers | On hold |
| 5 | Onboarding 1a | hub | On hold |
| 6 | How to tell `OFACON` from `OFAREN` (Complii into DART group) | Lachlan | Waiting on Lachlan |
| 7 | Load tests on UAT 25: the preliminary application load test, then the UAT load test (blocks go-live) | hub | Cancelled by Muhammed 14-12 (tokens); waits for his word |


## Release plan

**UAT 26**
0. On main: SHELL-F-280 Refresh keeps the plugin page you were on (every plugin) (6919ac143); SHELL-F-279 status cards open expanded and keep each user's fold (6919ac143); SHELL-F-278 Events Board setting opens the Events tab (6919ac143); SHELL-F-277 Plugin health card with scrolling hover cards; SHELL-F-275 (8ab97e519); OFA-F-464 OFA notification form CAT questions (c54b38d3b); OFA-B-731 salutation changes show on both sides (Adviser greeting in (c54b38d3b).
1. The last release before production (function complete); release when Muhammed says go.
2. ps (hub 14-12): OFA-F-457 Audit log rework with entry dialog and searchable
3. ps (hub 14-12): OFA-F-459 Settings as one card with four tabs
4. ps (hub 14-12): OFA-F-461 delete the Account lookup page and its code
5. ps (hub 14-12): OFA-B-723 arrangement record widths and folded Renewal
6. shell (hub 14-12): SHELL-F-282, SHELL-F-283 Developer page activity card with three tabs
8. shell (hub 14-12): LANDING-PAGE-F-007, LANDING-PAGE-F-008, LANDING-PAGE-F-009 landing page for the development team
10. advisor (hub 14-12): ADVISOR-DASHBOARD-B-261 Back Office Requests S-Account on one line
12. ps (hub 14-12): OFA-F-463 Overview cards open expanded and keep each user's
13. ps (hub 14-12): OFA-B-725 Renewal tracker cancelled request shows Cancelled
14. ps (hub 14-12): OFA-B-727 Expired report lists expired OFAs only
15. ps (hub 14-12): OFA-B-729 Outbox selects and counts only emails that will go
16. ps (hub 14-12): OFA-F-465 prior months exceptions test data in the day-one
17. ps (hub 14-12): OFA-F-467 Exceptions report wording, Status column
18. ps (hub 14-12): OFA-F-469 Add or Update Master dialog
19. ps (hub 14-12): OFA-F-471 Terminated tab lists only accounts charged after
20. ps (hub 14-12): OFA-F-473 Outbox: edit an email subject and body before
21. ps (hub 14-12): OFA-F-475 Renewal tracker: preview signed and paper copies
22. ps (hub 14-12): OFA-F-477 Renewal tracker: one correction screen for every
23. advisor (hub 14-12): ADVISOR-DASHBOARD-F-223 OFA notification form asks the CAT 1 or CAT 2
25. ps (hub 14-12): (Adviser
26. shell (hub 14-12): (every
27. ps (hub 14-12): OFA-F-479 confirm a client closure fee off from the
28. ps (hub 14-12): OFA-F-481 a refresh keeps the counter list and Settings tab
29. ps2 (hub 14-12): OFA-B-730 PS Audit log filter dialog adopts the shell
30. shell (hub 14-12): SHELL-F-281 Home cards carry an optional min/max grid size
31. shell (hub 14-12): LANDING-PAGE-F-005 Personalise Home: add, remove and move cards
32. shell (hub 14-12): LANDING-PAGE-F-006 Personalise Home: resize a card within its min/max
33. shell (hub 14-12): SHELL-F-284 Developer page tabs: Feature switches and Pilots
34. ps (hub 14-12): OFA-F-483 Overview bar bands: expired fee not confirmed off
35. ps (hub 14-12): OFA-F-485 Applied filters as chips inside the table card
36. ps (hub 14-12): OFA-F-487 Settings: PS amends the insurance platform list
37. ps2 (hub 14-12): OFA-F-466 Send refuses incomplete service answers (after
38. ps2 (hub 14-12): OFA-F-489 Overview: add an OFA by hand with its master
39. ps2 (hub 14-12): OFA-F-491 Separate Initial OFAs
40. advisor (hub 14-12): ADVISOR-DASHBOARD-F-226 OFA Notification Form in the by-hand window
41. shell (hub 15-12): SHELL-B-315 Toolkit filter chip outlined
42. shell (hub 15-12): SHELL-F-285 Toolkit multi-pick drop-down with search

## Designer rows (out with the designer)

Sync when the designer says done.

| Row | Item | For | Status |
|---|---|---|---|
| B225 | Home: Personalise (add, remove, move, resize cards within min/max grid; saved per user) | shell | Open |
| O161 | Settings: Platforms counted as insurance editable by PS (add/remove); change-request link removed | ps | Open |
| O162 | Initial OFAs: category and service answers display (OFA-F-464) | ps2 | Open |
| O163 | Review: the account Salutation row (OFA-B-731) | ps2 | Open |
| O164 | Overview +: same window plus Master status and its required follow-on fields, no Adviser flow | ps2 | Open |
| O165 | Separate Initial OFAs: one by-hand window from the board (several platforms, signing, salutation; no status, no commencement date) | ps2 | Open |
| B227 | Adviser OFA Notification Form: by-hand window layout + all its fields + service questions | advisor | Open |

## Go-live (Maintenance and Fixes, hub-owned)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | 1 | REL-012 | UAT: End sweep on main before go-live | Cosmetic | 3 | On hold; D-04 (PS sweep list picks) waits on Muhammed |
| | 2 | REL-013 | PROD: Live settings filled in | Functional | 2 | The rest at the live release |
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
| | X | REL-039 | Later: plan item 15: during the dry run, portal figures checked against the source system for 3 to 5 production accounts | Functional | ?? | Raised 07-12 |
| | X | REL-040 | Later: plan item 19: backups: one restore test; the SQL Agent jobs scripted for DB2 | Functional | ?? | Raised 07-12 |
| | X | REL-041 | Later: plan item 24: security review and secrets, starting with database credentials. Ambiguous: after go-live or sooner | Functional | ?? | Raised 07-12 |
| | X | REL-046 | Later: plan item 32: UAT exit criteria: all UAT 20 test cases pass, no open critical or high bugs, a sign-off period with Nick's and Luke's sign-off. Ambiguous: the period's length | Functional | 0 | Raised 07-12 |
| | X | REL-047 | Later: Pathway to Production section on the hub status page: every open critical, high and medium item blocking the production release, plus the go-live activities, each with owner and status (replaces SHELL-F-240). Ambiguous: how each PMBook marks critical, high and medium | Functional | ?? | Raised 07-12; hub-owned; severity source first |
| | X | REL-048 | Later: go-live check: Sync fees tested on production once deployed (UAT refuses the job, OFA-F-323) | Functional | 1 | Raised 07-12; after REL-016; Muhammed |
| | X | REL-024 | HK: Handover: training, user documents, sign-off | Functional | ?? | Unsized |
| | X | REL-034 | HK: Remove the unused database attachment store (PS, Adviser, Compliance APIs; OFA-F-032 retired) | Functional | ?? | After go-live |
| | X | REL-052 | Later: Function complete: UAT 26 released | Functional | 0 | Raised 14-12 |
| | X | REL-050 | Later: UAT 25 load test results accepted | Functional | 0 | Raised 14-12 |
| | X | REL-051 | Later: Remaining risks accepted and signed off | Functional | 0 | Raised 14-12 |
| | X | REL-053 | Later: HK: Run the full code review | Functional | ?? | Raised 14-12 |

## Shell (pointer: group 3: SHELL-F-282, SHELL-F-283, LANDING-PAGE-F-007, LANDING-PAGE-F-008, LANDING-PAGE-F-009, SHELL-F-284, SHELL-B-315 go given (hub 15-12); next: group 4)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 3 | SHELL-F-282 | UAT 26: Developer page activity card with three tabs | Functional | 5 | shell / go given (hub 15-12); tier: affected |
| >> | 3 | SHELL-F-283 | UAT 26: Developer page activity card with three tabs | Functional | 3 | shell / go given (hub 15-12); tier: affected |
| >> | 3 | LANDING-PAGE-F-007 | UAT 26: landing page for the development team | Functional | 2 | shell / go given (hub 15-12); tier: affected |
| >> | 3 | LANDING-PAGE-F-008 | UAT 26: landing page for the development team | Functional | 3 | shell / go given (hub 15-12); tier: affected |
| >> | 3 | LANDING-PAGE-F-009 | UAT 26: landing page for the development team | Functional | 5 | shell / go given (hub 15-12); tier: affected |
| >> | 3 | SHELL-F-284 | UAT 26: Developer page tabs: Feature switches and Pilots; account menu Developer only | Functional | 3 | shell / go given (hub 15-12); tier: affected |
| >> | 3 | SHELL-B-315 | UAT 26: Toolkit filter chip outlined, Clear filters neutral, per board | Functional | 1 | shell / go given (hub 15-12); tier: affected |
| ready | 4 | SHELL-F-281 | UAT 26: Home cards carry an optional min/max grid size; each user Home layout is saved | Functional | 5 | shell / ready, group 4 (hub 14-12); tier: component |
| ready | 4 | LANDING-PAGE-F-005 | UAT 26: Personalise Home: add, remove and move cards, saved per user | Functional | 5 | shell / ready, group 4 (hub 14-12); tier: component |
| ready | 4 | LANDING-PAGE-F-006 | UAT 26: Personalise Home: resize a card within its min/max | Functional | 3 | shell / ready, group 4 (hub 14-12); tier: component |
| ready | 4 | SHELL-F-285 | UAT 26: Toolkit multi-pick drop-down with search, Select all, Add; optional fixed chip (opt-in) | Functional | 3 | shell / ready, group 4 (hub 15-12); tier: affected |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

## Portfolio Services (pointer: ready: group 2/1/3 (OFA-F-467, OFA-F-469, OFA-F-471, OFA-F-465, OFA-F-459, OFA-F-481, OFA-F-463, OFA-B-727, OFA-F-479, OFA-F-473, OFA-F-483))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| ready | 2 | OFA-F-467 | UAT 26: Exceptions report wording, Status column, no Notes/Open record, no Since column | Functional | 5 | ps / ready, group 2 (hub 14-12); tier: affected |
| ready | 2 | OFA-F-469 | UAT 26: Add or Update Master dialog: reference date, product, payment frequency, Terminated can go Active | Functional | 5 | ps / ready, group 2 (hub 14-12); tier: affected |
| ready | 2 | OFA-F-471 | UAT 26: Terminated tab lists only accounts charged after termination | Functional | 3 | ps / ready, group 2 (hub 14-12); tier: affected |
| ready | 2 | OFA-F-465 | UAT 26: prior months exceptions test data in the day-one seed | Functional | 3 | ps / released from hold (hub 14-12): grouped with OFA-F-467, OFA-F-469, OFA-F-471 (ps group 2) |
| ready | 1 | OFA-F-459 | UAT 26: Settings as one card with four tabs | Functional | 8 | ps / ready, group 1 (hub 14-12); tier: affected |
| ready | 1 | OFA-F-481 | UAT 26: a refresh keeps the counter list and Settings tab (with SHELL-F-280) | Functional | 1 | ps / ready, group 1 (hub 14-12); tier: affected |
| ready | 3 | OFA-F-463 | UAT 26: Overview cards open expanded and keep each user's fold | Functional | 2 | ps / ready, group 3 (hub 14-12); tier: affected |
| ready | 3 | OFA-B-727 | UAT 26: Expired report lists expired OFAs only | Functional | 2 | ps / ready, group 3 (hub 14-12); tier: affected |
| ready | 3 | OFA-F-479 | UAT 26: confirm a client closure fee off from the Overview closures and the arrangement record | Functional | 3 | ps / ready, group 3 (hub 14-12); tier: affected |
| ready | 3 | OFA-F-473 | UAT 26: Outbox: edit an email subject and body before sending | Functional | 5 | ps / ready, group 3 (hub 14-12); tier: affected |
| ready | 3 | OFA-F-483 | UAT 26: Overview bar bands: expired fee not confirmed off, Overdue closures | Functional | 3 | ps / ready, group 3 (hub 14-12); tier: affected |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| held | X | OFA-F-487 | UAT 26: Settings: PS amends the insurance platform list | Functional | 3 | ps / held (hub 14-12): waits on design row O161 |
| | X | OFA-F-493 | Later: PERF: faster ArrangementEvent writes, p95 under 2 s | Functional | 5 | ps / Raised 15-12 |

## Portfolio Services 2 (pointer: group 2: OFA-F-457, OFA-B-729, OFA-F-461, OFA-B-730 go given (hub 15-12); next: group 3)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 2 | OFA-F-457 | UAT 26: Audit log rework with entry dialog and searchable filters | Functional | 5 | ps2 / go given (hub 15-12); tier: affected |
| >> | 2 | OFA-B-729 | UAT 26: Outbox selects and counts only emails that will go | Functional | 2 | ps2 / go given (hub 15-12); tier: affected |
| >> | 2 | OFA-F-461 | UAT 26: delete the Account lookup page and its code | Functional | 2 | ps2 / go given (hub 15-12); tier: affected |
| >> | 2 | OFA-B-730 | UAT 26: PS Audit log filter dialog adopts the shell table-tools fix | Functional | 1 | ps2 / go given (hub 15-12); tier: affected |
| ready | 3 | OFA-B-725 | UAT 26: Renewal tracker cancelled request shows Cancelled, not Expired | Functional | 2 | ps2 / ready, group 3 (hub 14-12); tier: affected |
| ready | 3 | OFA-F-475 | UAT 26: Renewal tracker: preview signed and paper copies; Acceptance date column | Functional | 5 | ps2 / ready, group 3 (hub 14-12); tier: affected |
| ready | 3 | OFA-F-477 | UAT 26: Renewal tracker: one correction screen for every renewal form field | Functional | 8 | ps2 / ready, group 3 (hub 14-12); tier: affected |
| ready | 3 | OFA-B-723 | UAT 26: arrangement record widths and folded Renewal tracker band | Functional | 1 | ps2 / ready, group 3 (hub 14-12); tier: affected |
| ready | 3 | OFA-F-485 | UAT 26: Applied filters as chips inside the table card (Overview, Renewal tracker) | Functional | 3 | ps2 / ready, group 3 (hub 14-12); tier: affected |
| ready | 4 | OFA-F-466 | UAT 26: Send refuses incomplete service answers (after the Adviser form ships) | Functional | 1 | ps2 / ready, group 4 (hub 14-12); tier: affected |
| ready | 4 | OFA-F-491 | UAT 26: Separate Initial OFAs: one by-hand window from the board, several platforms, signing and salutation | Functional | 5 | ps2 / ready, group 4 (hub 14-12); tier: affected |
| ready | 4 | OFA-F-489 | UAT 26: Overview: add an OFA by hand with its master status, no Adviser action | Functional | 5 | ps2 / ready, group 4 (hub 14-12); tier: affected |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

## Advisor (pointer: ready: group 1/2 (ADVISOR-DASHBOARD-F-223, ADVISOR-DASHBOARD-B-261, ADVISOR-DASHBOARD-F-226))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| ready | 1 | ADVISOR-DASHBOARD-F-223 | UAT 26: OFA notification form asks the CAT 1 or CAT 2 questions by the Adviser category | Functional | 5 | advisor / ready, group 1 (hub 14-12); tier: affected |
| ready | 1 | ADVISOR-DASHBOARD-B-261 | UAT 26: Back Office Requests S-Account on one line; waits on the designer B222 fix | Functional | 1 | advisor / ready, group 1 (hub 14-12); tier: affected |
| ready | 2 | ADVISOR-DASHBOARD-F-226 | UAT 26: OFA Notification Form in the by-hand window layout with all its fields and the questions | Functional | 5 | advisor / ready, group 2 (hub 14-12); tier: affected |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

## Compliance (pointer: idle)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
