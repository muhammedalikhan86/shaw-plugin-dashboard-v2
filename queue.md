# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.

Updated: 2026-12-15 09:54

## Hub

| # | Item | Owner | Status / depends on |
|---|---|---|---|
| 4 | Page Clear filters neutral: the rest, inside OFA-F-485 (chip SHELL-B-315 and OFA-F-457 are on main) | ps2 | With ps2 G3 (in Integration) |
| 5 | Two held test lines after merges: layout.spec.ts:258 (ps G2) and ofa-team.steps.ts:238 (after ps2 G3); the rest of the parity and runbook sweep is on main (e132accc7) | shell | After ps G2 and ps2 G3 merge |
| 7 | Impacted areas list for Muhammed's own parity (hub writes it); the complete test run and the detailed parity are deferred until token conservation ends (Muhammed 15-12) | hub | After ps G2 and ps2 G3 merge |
| 9 | Triage and switch-cut batch (Muhammed 15-12), raised by each worker at its next go: ps: OFA-B-733 record links keep sidebar and page on refresh (2), page search 'Import' wording plus clean-ups 5-7 (1), Exceptions report: drop the 'Charged after termination' and 'Charged after the Expiry Date' texts; Add or Update Master: Reference Date below Master status (as Termination date is) and the dialog's alignment as the board draws it (width 640, header, Note position, S-Account field; screenshot 2026-12-15-add-update.png) (2, with design row O172), drop the 11 emailsender children a job switch already guards (pairs checked in code), No OFA 'Send to the adviser' shows the real email (subject and body) from a new preview read in place of the fixed sentence (3, with a design row); ps2: Outbox tick box accessible name (1), Outbox 'Don't send selected' and 'Change To and CC' filled as the board draws them, not outlined (1, with the tick box), cancelled renewal not Expired on the Adviser tracker, database (2), Renewal tracker 'Correct an issue' gets O157's 'Add attachments (optional)' with the API storing the files (ruled out of OFA-F-477 15-12; size at raise), Audit log 'Filter · Audit log' dialog built exactly as the board draws it (O140, O146: Who, Action, From, To, S-Account drop-down with search, Select all and No S-Account; Muhammed's screenshot docs/design/screenshots/2026-12-15-ps-audit-filter.png), app still shows the old design (size at raise); advisor: OFA Notification Form as the board (B227): Platform accounts tab's Reference Date and Payment frequency line up with the fields above (screenshot 2026-12-15-adv-ini-ofa-1.png), Service questions and notes tab fits with no inner scrollbar (2026-12-15-adv-ini-ofa-2.png) (1 together); ADVISOR-DASHBOARD-F-228 SOA eye, disabled with tip when no SOA (2), tracker Cancelled label (1, after ps2's), corrected notice in record history (1, after ps2 G3), signer email pick-list read (2), signatory test S20114 re-run investigation (1), drop alwaysoneditors, remove the unreachable 'This view is on its way' card; compliance: History 'ExceptionsReport' wording (1, after ps G2), drop Wording:ClientWordingsOnly; shell: Later (backlog, not critical): every table's value filter becomes a multi-pick drop-down by default (Renewal tracker Status shows single select today; screenshot docs/design/screenshots/2026-12-15-ps-ren-filter.png), with a design row so the boards draw it; actas.testaccounts becomes a not-Production check, release runbook 5.1.4 gets the 9 missing switches, plus the stale comment (#11) with its two held lines; ps2 also fixes the stale PMBook note (#10) at its next finish and raises a Later clean-up for the unused old tracker routes (#19); flaky tests (#13, #21): re-run once and watch; leftover S20077 test data (#20): left as is | hub | ps and ps2 after G2/G3 merge; shell, advisor, compliance when reopened |
| 10 | Fresh start: once ps G2 and ps2 G3 merge, Muhammed closes ps and ps2; the hub then opens fresh ps, ps2, shell, advisor and compliance and gives each its next go with row 9's items | hub | After ps G2 and ps2 G3 merge |
| 11 | Stack in the hub checkout (main) for Muhammed's own checks; restart it after each merge so the merged screens show | hub | Up since 15-12 morning; down when Muhammed is done |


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
0. On main: SHELL-F-280 Refresh keeps the plugin page you were on (every plugin) (6919ac143); SHELL-F-279 status cards open expanded and keep each user's fold (6919ac143); SHELL-F-278 Events Board setting opens the Events tab (6919ac143); SHELL-F-277 Plugin health card with scrolling hover cards; SHELL-F-275 (8ab97e519); OFA-F-464 OFA notification form CAT questions (c54b38d3b); OFA-B-731 salutation changes show on both sides (Adviser greeting in (c54b38d3b); OFA-F-459 Settings as one card with four tabs (aacfe6a7e); OFA-F-481 a refresh keeps the counter list and Settings tab (with (aacfe6a7e); OFA-B-729 Outbox selects and counts only emails that will go (HEAD); OFA-F-461 delete the Account lookup page and its code (HEAD); OFA-F-457 Audit log rework with entry dialog and searchable filters (HEAD); OFA-B-730 PS Audit log filter dialog adopts the shell table-tools fix (HEAD); SHELL-F-284 Developer page tabs: Feature switches and Pilots (bed563c17); SHELL-B-315 Toolkit filter chip outlined, Clear filters neutral (bed563c17); SHELL-F-282 Developer page activity card with three tabs (bed563c17); SHELL-F-283 Developer page activity card with three tabs (bed563c17); SHELL-F-286 Plugin Context: optional navigateToShellPage (bed563c17); LANDING-PAGE-F-007 landing page for the development team (bed563c17); LANDING-PAGE-F-008 landing page for the development team (bed563c17); LANDING-PAGE-F-009 landing page for the development team (bed563c17); ADVISOR-DASHBOARD-F-223 OFA notification form asks the CAT 1 or CAT 2 questions by (HEAD); ADVISOR-DASHBOARD-B-261 Back Office Requests S-Account on one line (HEAD); SHELL-F-285 Toolkit multi-pick drop-down with search, Select all, Add (06fe2e3dd); ADVISOR-DASHBOARD-F-226 OFA Notification Form in the by-hand window layout with all (e2e0a5808); OFA-F-467 Exceptions report wording, Status column (960b217ba); OFA-F-469 Add or Update Master dialog (960b217ba); OFA-F-471 Terminated tab lists only accounts charged after termination (960b217ba); OFA-F-465 prior months exceptions test data in the day-one seed (960b217ba).
1. The last release before production (function complete); release when Muhammed says go.
5. ps (hub 14-12): OFA-B-723 arrangement record widths and folded Renewal
12. ps (hub 14-12): OFA-F-463 Overview cards open expanded and keep each user's
13. ps (hub 14-12): OFA-B-725 Renewal tracker cancelled request shows Cancelled
14. ps (hub 14-12): OFA-B-727 Expired report lists expired OFAs only
17. ps (hub 14-12): Status column
20. ps (hub 14-12): OFA-F-473 Outbox: edit an email subject and body before
21. ps (hub 14-12): OFA-F-475 Renewal tracker: preview signed and paper copies
22. ps (hub 14-12): OFA-F-477 Renewal tracker: one correction screen for every
25. ps (hub 14-12): (Adviser
26. shell (hub 14-12): (every
27. ps (hub 14-12): OFA-F-479 confirm a client closure fee off from the
30. shell (hub 14-12): SHELL-F-281 Home cards carry an optional min/max grid size
31. shell (hub 14-12): LANDING-PAGE-F-005 Personalise Home: add, remove and move cards
32. shell (hub 14-12): LANDING-PAGE-F-006 Personalise Home: resize a card within its min/max
34. ps (hub 14-12): OFA-F-483 Overview bar bands: expired fee not confirmed off
35. ps (hub 14-12): OFA-F-485 Applied filters as chips inside the table card
36. ps (hub 14-12): OFA-F-487 Settings: PS amends the insurance platform list
37. ps2 (hub 14-12): OFA-F-466 Send refuses incomplete service answers (after
38. ps2 (hub 14-12): OFA-F-489 Overview: add an OFA by hand with its master
39. ps2 (hub 14-12): OFA-F-491 Separate Initial OFAs
44. ps2 (hub 15-12): OFA-F-468 Audit log multi-pick drop-downs with search
45. ps2 (hub 15-12): OFA-F-470 Adviser form Save/Send with several platform accounts

## Designer rows (out with the designer)

Sync when the designer says done.

| Row | Item | For | Status |
|---|---|---|---|
| O166 | Settings, Import data: pilot load dialog has no body (board defect) | ps | Open |
| O167 | Settings, Reports and recipients: Reporting Configurations card clipped; Add a note below the card foot (board defect, against O79) | ps | Open |
| O168 | Download to print and sign: Signers, Salutation and per-signer format lost at the 14-12 sync, Download always greyed (board defect, against O147) | ps | Open |
| O169 | PS board: restore O106 Master rows that differ step (lost 14-12) | ps | Open |
| O170 | PS board: restore O72 document preview dialog (lost 14-12) | ps | Open |
| O171 | PS board: restore the preview dialog free text area (lost 14-12) | ps | Open |
| O172 | PS board: Exceptions report drops Charged after termination / after the Expiry Date texts; Add or Update Master puts Reference Date below Master status | ps | Open |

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

## Shell (pointer: ready: group 4 (SHELL-F-281, LANDING-PAGE-F-005, LANDING-PAGE-F-006))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| ready | 4 | SHELL-F-281 | UAT 26: Home cards carry an optional min/max grid size; each user Home layout is saved | Functional | 5 | shell / ready, group 4 (hub 14-12; B225 drawn 14-12); tier: component |
| ready | 4 | LANDING-PAGE-F-005 | UAT 26: Personalise Home: add, remove and move cards, saved per user | Functional | 5 | shell / ready, group 4 (hub 14-12; B225 drawn 14-12); tier: component |
| ready | 4 | LANDING-PAGE-F-006 | UAT 26: Personalise Home: resize a card within its min/max | Functional | 3 | shell / ready, group 4 (hub 14-12; B225 drawn 14-12); tier: component |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

## Portfolio Services (pointer: ready: group 3 (OFA-F-463, OFA-B-727, OFA-F-479, OFA-F-473, OFA-F-483, OFA-F-487))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| ready | 3 | OFA-F-463 | UAT 26: Overview cards open expanded and keep each user's fold | Functional | 2 | ps / ready, group 3 (hub 14-12); tier: affected |
| ready | 3 | OFA-B-727 | UAT 26: Expired report lists expired OFAs only | Functional | 2 | ps / ready, group 3 (hub 14-12); tier: affected |
| ready | 3 | OFA-F-479 | UAT 26: confirm a client closure fee off from the Overview closures and the arrangement record | Functional | 3 | ps / ready, group 3 (hub 14-12); tier: affected |
| ready | 3 | OFA-F-473 | UAT 26: Outbox: edit an email subject and body before sending | Functional | 5 | ps / ready, group 3 (hub 14-12); tier: affected |
| ready | 3 | OFA-F-483 | UAT 26: Overview bar bands: expired fee not confirmed off, Overdue closures | Functional | 3 | ps / ready, group 3 (hub 14-12); tier: affected |
| ready | 3 | OFA-F-487 | UAT 26: Settings: PS amends the insurance platform list | Functional | 3 | ps / ready, group 3 (hub 15-12); tier: affected |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | OFA-F-493 | Later: PERF: faster ArrangementEvent writes, p95 under 2 s | Functional | 5 | ps / Raised 15-12 |

## Portfolio Services 2 (pointer: group 3: OFA-B-725, OFA-F-475, OFA-F-477, OFA-B-723, OFA-F-485 Integration since 07:40 (affected); next: group 4)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 3 | OFA-B-725 | UAT 26: Renewal tracker cancelled request shows Cancelled, not Expired | Functional | 2 | ps2 / Integration since 07:40 (affected) |
| >> | 3 | OFA-F-475 | UAT 26: Renewal tracker: preview signed and paper copies; Acceptance date column | Functional | 5 | ps2 / Integration since 07:40 (affected) |
| >> | 3 | OFA-F-477 | UAT 26: Renewal tracker: one correction screen for every renewal form field | Functional | 8 | ps2 / Integration since 07:40 (affected) |
| >> | 3 | OFA-B-723 | UAT 26: arrangement record widths and folded Renewal tracker band | Functional | 1 | ps2 / Integration since 07:40 (affected) |
| >> | 3 | OFA-F-485 | UAT 26: Applied filters as chips inside the table card (Overview, Renewal tracker) | Functional | 3 | ps2 / Integration since 07:40 (affected) |
| ready | 4 | OFA-F-466 | UAT 26: Send refuses incomplete service answers (after the Adviser form ships) | Functional | 1 | ps2 / ready, group 4 (hub 14-12); tier: affected |
| ready | 4 | OFA-F-491 | UAT 26: Separate Initial OFAs: one by-hand window from the board, several platforms, signing and salutation | Functional | 5 | ps2 / ready, group 4 (hub 14-12); tier: affected |
| ready | 4 | OFA-F-489 | UAT 26: Overview: add an OFA by hand with its master status, no Adviser action | Functional | 5 | ps2 / ready, group 4 (hub 14-12); tier: affected |
| ready | 4 | OFA-F-468 | UAT 26: Audit log multi-pick drop-downs with search | Functional | 2 | ps2 / ready, group 4 (hub 15-12); tier: affected |
| ready | 4 | OFA-F-470 | UAT 26: Adviser form Save/Send with several platform accounts (row joins once ps2 G3 merges its PMBook row) | Functional | 5 | ps2 / ready, group 4 (hub 15-12); tier: affected |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

## Advisor (pointer: idle)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| held | X | ADVISOR-DASHBOARD-F-227 | Later: Initial OFAs: multi-account send on the Adviser side | Functional | 2 | advisor / held (hub 15-12): waits on OFA-F-470 (ps2 G4) |

## Compliance (pointer: idle)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
