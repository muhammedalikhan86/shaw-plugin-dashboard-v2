# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.

Updated: 2026-12-18 09:56

## Hub

| # | Item | Owner | Status / depends on |
|---|---|---|---|
| 11 | Stack in the hub checkout (main) for Muhammed's own checks | hub | Up 16-12 for his testing |
| 12 | Tranche closeout of every component deploy: archive, compact and rewrite superseded sections (plugin-idea-triage Closeout, steps 3-8a); Muhammed reviews the architecture rewrites | each worker | Ready: UAT 26 deployed 17-12 |
| 13 | Graph rebuild owed list: run once a day or when a worker's queue empties | hub | Owed: ps2 (after G16) |
| 28 | After every designer sync: a comparison page, board and app screenshots side by side per changed screen (1440 x 900), each pair marked Build this or Design needs correction with a comment; only Build this pairs go to the workers, corrections go into the next designer prompt (Muhammed 16-12) | hub | Standing: after each sync (last: compare-2026-12-17 + Delta, local) |
| 38 | Local Category=Load run on main 3b90ef926, behind the finished UAT load test; workers run no tests or stack until load done | hub | Running since 09:06, ~10:30 |
| 39 | Why GET answers stayed at p95 4.86 s on UAT 27 despite OFA-B-785 and OFA-B-791 (and GET cycle 1.99 to 2.49 s): read-only investigation, raise one sized OFA-B item | ps | OFA-B-801 go 09:22 (harness asks for compression, times a warm read too); queue row once its PMBook row lands |
| 42 | After load done: comparison page for the 18-12 round, then the validate pass that lifts the @skip on O206, O207 and B240 | hub | After load done |


### Backlog (unscheduled)

| # | Item | Owner | Status / depends on |
|---|---|---|---|
| 1 | Speed round 2: the slow reads left from the 03-12 UAT re-run (p95 5.0 s); every query under 1 s at the peak (docs/hub/speed-log.md) | hub | On hold |
| 2 | Telemetry collector (`docs/stash/telemetry/2026-12-02-telemetry-plan.md`) | Muhammed | On hold; triage first |
| 3 | Production pilot: deploy to production at function complete (UAT 26), then onboard a few users and accounts (REL-016, REL-017, REL-018, REL-035) | Muhammed | Luke names the advisers |
| 5 | Onboarding 1a | hub | On hold |
| 7 | Load tests on UAT 25: the preliminary application load test, then the UAT load test (blocks go-live) | hub | Cancelled by Muhammed 14-12 (tokens); waits for his word |


## Release plan

**UAT 27** (released 2026-12-18 08:40; shell, landing-page, portfolio-services, advisor-dashboard, compliance-dashboard): see docs/releases.md.

**UAT 28**
1. ps (hub 18-12): OFA-B-801 load test asks for compression and times a warm
2. advisor (hub 18-12): ADVISOR-DASHBOARD-B-284 questionnaire controls drawn on load
3. advisor (hub 18-12): ADVISOR-DASHBOARD-B-285 no-email line becomes the Email field tooltip
4. ps (hub 18-12): OFA-B-803 Add by hand windows, Note to buttons back to the
5. ps (hub 18-12): OFA-B-805 Edit the platform account drops the As the
6. shell (hub 18-12): SHELL-B-342 opt-in tight-foot dialog class for the PS Add by

## Designer rows (out with the designer)

Sync when the designer says done.

| Row | Item | For | Status |
|---|---|---|---|
| B237 | Developer > Health and logs > Traces: timeline and Slowest steps (SHELL-F-307) | shell | Open |
| B238 | Adviser Renewal tracker Add a note: the failed notes-read line (ADVISOR-DASHBOARD-F-240) | advisor | Open |
| O206 | PS: the dialog paperclip accessible name carries its tooltip words (O203) | ps2 | Open |
| O207 | PS: the B233 PDF link accessible name is Download the PDF (L5) | ps2 | Open |
| B240 | Paperclip right of its field, vertically centred, every board | shell | Open |
| B241 | Clickable chip inverted, fills on hover and focus | shell | Open |
| B242 | Adviser email dropdown: the line under it becomes its tooltip (B231) | advisor | Open |
| O208 | O164/O165 by-hand windows: draw the shell standard dialog footer gap (48px) between the Note row and the actions | ps2 | Open |
| B243 | Shell Pilots Edit plugins list: Plugin0 to Component Library (SHELL-B-327) | shell | Open |
| B244 | Adviser status card folded on a first visit | advisor | Open |
| O209 | Review the answer: Salutation row | ps | Open |
| O210 | Remove the separate Expired report page | ps | Open |
| O211 | Initial OFAs: fields in cells, account number with edit icon | ps | Open |
| B245 | Plugin health times in the app format | shell | Open |
| B246 | New pilot and Add member dialog spacing | shell | Open |
| B247 | Your plugins table striped | shell | Open |
| B248 | Component Library clickable chip | shell | Open |
| B249 | Back Office Requests picker in Failed and No requests | advisor | Open |
| B250 | Back Office Requests Reading card full height | advisor | Open |
| B251 | Questionnaire cells are real controls on load | advisor | Open |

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
| | X | REL-046 | Later: plan item 32: UAT exit criteria: all UAT 20 test cases pass, no open critical or high bugs, a sign-off period with Nick's and Luke's sign-off. Ambiguous: the period's length | Functional | 0 | Raised 07-12 |
| | X | REL-048 | Later: go-live check: Sync fees tested on production once deployed (UAT refuses the job, OFA-F-323) | Functional | 1 | Raised 07-12; after REL-016; Muhammed |
| | X | REL-024 | HK: Handover: training, user documents, sign-off | Functional | ?? | Unsized |
| | X | REL-052 | Later: Function complete: UAT 26 released | Functional | 0 | Raised 14-12 |
| | X | REL-050 | Later: UAT 25 load test results accepted | Functional | 0 | Raised 14-12 |
| | X | REL-051 | Later: Remaining risks accepted and signed off | Functional | 0 | Raised 14-12 |
| | X | REL-053 | Later: HK: Run the full code review | Functional | ?? | Raised 14-12 |

## Shell (pointer: group 2: SHELL-B-342 go given (hub 18-12))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 2 | SHELL-B-342 | UAT 28: opt-in tight-foot dialog class for the PS Add by hand windows | Functional | 2 | shell / go given (hub 18-12); tier: affected |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

## Portfolio Services (pointer: group 2: OFA-B-801, OFA-B-805 go given (hub 18-12))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 2 | OFA-B-801 | UAT 28: load test asks for compression and times a warm Review the answers read | Functional | 2 | ps / go given (hub 18-12); tier: affected |
| held | 2 | OFA-B-803 | UAT 28: Add by hand windows, Note to buttons back to the board 9px | Functional | 2 | ps / held (hub 18-12): waits on SHELL-B-342 |
| >> | 2 | OFA-B-805 | UAT 28: Edit the platform account drops the As the platform holds it note | Functional | 1 | ps / go given (hub 18-12); tier: affected |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

## Portfolio Services 2 (pointer: idle)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | OFA-F-493 | Later: PERF: faster ArrangementEvent writes, p95 under 2 s | Functional | 5 | ps2 / owed to the next load test with OFA-B-748 (nothing to build; PMBook done-when 1 and 4) |

## Advisor (pointer: group 3: ADVISOR-DASHBOARD-B-284, ADVISOR-DASHBOARD-B-285 go given (hub 18-12))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 3 | ADVISOR-DASHBOARD-B-284 | UAT 28: questionnaire controls drawn on load, no underlined values (F-201 always-on restored, no switch) | Functional | 5 | advisor / go given (hub 18-12); tier: affected |
| >> | 3 | ADVISOR-DASHBOARD-B-285 | UAT 28: no-email line becomes the Email field tooltip (board B242) | Functional | 1 | advisor / go given (hub 18-12); tier: affected |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

## Compliance (pointer: idle)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
