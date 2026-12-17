# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.

Updated: 2026-12-18 03:57

## Hub

| # | Item | Owner | Status / depends on |
|---|---|---|---|
| 37 | Serial Category=Load run on main 9f47d30b1 | hub | Running since 02:48 |
| 11 | Stack in the hub checkout (main) for Muhammed's own checks | hub | Up 16-12 for his testing |
| 12 | Tranche closeout of every component deploy: archive, compact and rewrite superseded sections (plugin-idea-triage Closeout, steps 3-8a); Muhammed reviews the architecture rewrites | each worker | Ready: UAT 26 deployed 17-12 |
| 13 | Graph rebuild owed list: run once a day or when a worker's queue empties | hub | Owed: ps2 (after G16) |
| 31 | UAT 26 full test run (make test + business tests) in the advisor checkout on 8359c93cc, alongside the release (Lachlan 17-12); a new red becomes a UAT 27 (26.1) item | advisor | Running since 17:23, ~18:40 |
| 32 | UAT 26 parity sweep (disparity-checker, 17-12 boards, Lachlan 17-12): PS by ps, Compliance by ps2, Adviser by advisor after its full run, Shell and Landing Page by shell when a stack slot frees; findings come to the hub, nothing raised until reviewed | ps, ps2, advisor, shell | All 4 done: Compliance 5, Shell 11, PS 6 (2 test fixes merged), Adviser 10 (1 test fix merged); the rest waits on Lachlan's review |
| 28 | After every designer sync: a comparison page, board and app screenshots side by side per changed screen (1440 x 900), each pair marked Build this or Design needs correction with a comment; only Build this pairs go to the workers, corrections go into the next designer prompt (Muhammed 16-12) | hub | Standing: after each sync (last: compare-2026-12-17 + Delta, local) |


### Backlog (unscheduled)

| # | Item | Owner | Status / depends on |
|---|---|---|---|
| 1 | Speed round 2: the slow reads left from the 03-12 UAT re-run (p95 5.0 s); every query under 1 s at the peak (docs/hub/speed-log.md) | hub | On hold |
| 2 | Telemetry collector (`docs/stash/telemetry/2026-12-02-telemetry-plan.md`) | Muhammed | On hold; triage first |
| 3 | Production pilot: deploy to production at function complete (UAT 26), then onboard a few users and accounts (REL-016, REL-017, REL-018, REL-035) | Muhammed | Luke names the advisers |
| 5 | Onboarding 1a | hub | On hold |
| 7 | Load tests on UAT 25: the preliminary application load test, then the UAT load test (blocks go-live) | hub | Cancelled by Muhammed 14-12 (tokens); waits for his word |


## Release plan

**UAT 26** (released 2026-12-17 17:34; shell, landing-page, portfolio-services, advisor-dashboard, compliance-dashboard): see docs/releases.md.

**UAT 27**
0. On main: OFA-B-762 by-hand windows Note row ~55px high vs board (O164, O165) (f11441d03); OFA-B-764 Overview too-many-files words name the OFA added by hand (f11441d03); SHELL-B-327 Pilots Edit plugins scenario reads Component Library (5c27d828c); OFA-B-787 Showing changes only shows a dash, not Salutation (bc6d3ef70); OFA-B-789 Outbox e-signing-off scenario (bc6d3ef70); ADVISOR-DASHBOARD-B-278 Initial OFAs count scenario reads the board count of 3 (4bac4b5bb); OFA-B-785 Review the answers is slow at load size (GET answers p95 (3b1de1a97); OFA-B-793 PS load tests fail 6 of 37 on the first full local run (cedd9189e); OFA-B-795 People-in-scope counts read 2.7x more after migration 0373 (cedd9189e); OFA-B-791 Review the answers whole-response cache and payload trim (5f63a690c); OFA-B-797 finish the people-in-scope speed-up (plan pass on the third (9f47d30b1).
1. ps (hub 17-12): not Salutation
2. ps (hub 17-12): (GET
6. ps2 (hub 17-12): (plan pass on
7. ps2 (hub 18-12): COMPLIANCE-DASHBOARD-B-219 Arrangement record header and cards sit lower
8. advisor (hub 18-12): ADVISOR-DASHBOARD-B-279 Back Office Requests as-at line
9. advisor (hub 18-12): ADVISOR-DASHBOARD-B-280 Back Office Requests adviser picker for SM and
10. advisor (hub 18-12): ADVISOR-DASHBOARD-B-281 Back Office Requests filter order
11. advisor (hub 18-12): ADVISOR-DASHBOARD-B-282 Back Office Requests empty cards end under their
12. ps (hub 18-12): OFA-B-799 Exceptions report breadcrumb and first card 8px
13. shell (hub 18-12): SHELL-B-328 plugin health chips cut off
14. shell (hub 18-12): SHELL-B-329 test clock panel layout
15. shell (hub 18-12): SHELL-B-330 Add member placeholder reads Name
16. shell (hub 18-12): SHELL-B-331 admin tab strip white bar
17. shell (hub 18-12): SHELL-B-332 plugin health headings black
18. shell (hub 18-12): SHELL-B-333 plugin health chip weight and info icon size
19. shell (hub 18-12): SHELL-B-334 Act As close icon and chip words black
20. shell (hub 18-12): SHELL-B-335 table filter dialog row gap
21. shell (hub 18-12): SHELL-B-336 table value picker search and tick layout
22. shell (hub 18-12): SHELL-B-337 table value picker words grey
23. shell (hub 18-12): SHELL-B-338 optional currency prefix on table amount ranges
24. advisor (hub 18-12): ADVISOR-DASHBOARD-B-283 Questionnaire Forecast ASF range shows the dollar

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

## Shell (pointer: group 1: SHELL-B-328, SHELL-B-329, SHELL-B-330, SHELL-B-331, SHELL-B-332, SHELL-B-333, SHELL-B-334, SHELL-B-335, SHELL-B-336, SHELL-B-337, SHELL-B-338 go given (hub 18-12))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | SHELL-B-328 | UAT 27: plugin health chips cut off | Functional | 2 | shell / go given (hub 18-12); tier: affected |
| >> | 1 | SHELL-B-329 | UAT 27: test clock panel layout | Functional | 3 | shell / go given (hub 18-12); tier: affected |
| >> | 1 | SHELL-B-330 | UAT 27: Add member placeholder reads Name | Functional | 1 | shell / go given (hub 18-12); tier: affected |
| >> | 1 | SHELL-B-331 | UAT 27: admin tab strip white bar | Functional | 2 | shell / go given (hub 18-12); tier: affected |
| >> | 1 | SHELL-B-332 | UAT 27: plugin health headings black | Functional | 1 | shell / go given (hub 18-12); tier: affected |
| >> | 1 | SHELL-B-333 | UAT 27: plugin health chip weight and info icon size | Functional | 1 | shell / go given (hub 18-12); tier: affected |
| >> | 1 | SHELL-B-334 | UAT 27: Act As close icon and chip words black | Functional | 1 | shell / go given (hub 18-12); tier: affected |
| >> | 1 | SHELL-B-335 | UAT 27: table filter dialog row gap | Functional | 1 | shell / go given (hub 18-12); tier: affected |
| >> | 1 | SHELL-B-336 | UAT 27: table value picker search and tick layout | Functional | 2 | shell / go given (hub 18-12); tier: affected |
| >> | 1 | SHELL-B-337 | UAT 27: table value picker words grey | Functional | 1 | shell / go given (hub 18-12); tier: affected |
| >> | 1 | SHELL-B-338 | UAT 27: optional currency prefix on table amount ranges (plus the Component Library Buttons gallery fix in the same group) | Functional | 2 | shell / go given (hub 18-12); tier: affected |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

## Portfolio Services (pointer: group 1: OFA-B-799 go given (hub 18-12))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | OFA-B-799 | UAT 27: Exceptions report breadcrumb and first card 8px low | Functional | 1 | ps / go given (hub 18-12); tier: affected |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

## Portfolio Services 2 (pointer: group 1: COMPLIANCE-DASHBOARD-B-219 go given (hub 18-12))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | COMPLIANCE-DASHBOARD-B-219 | UAT 27: Arrangement record header and cards sit lower than drawn | Functional | 2 | ps2 / go given (hub 18-12); tier: affected |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | OFA-F-493 | Later: PERF: faster ArrangementEvent writes, p95 under 2 s | Functional | 5 | ps2 / owed to the next load test with OFA-B-748 (nothing to build; PMBook done-when 1 and 4) |

## Advisor (pointer: group 1: ADVISOR-DASHBOARD-B-279, ADVISOR-DASHBOARD-B-280, ADVISOR-DASHBOARD-B-281, ADVISOR-DASHBOARD-B-282 go given (hub 18-12); next: group 2)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | ADVISOR-DASHBOARD-B-279 | UAT 27: Back Office Requests as-at line | Functional | 1 | advisor / go given (hub 18-12); tier: affected |
| >> | 1 | ADVISOR-DASHBOARD-B-280 | UAT 27: Back Office Requests adviser picker for SM and National | Functional | 2 | advisor / go given (hub 18-12); tier: affected |
| >> | 1 | ADVISOR-DASHBOARD-B-281 | UAT 27: Back Office Requests filter order, Status before Raised on | Functional | 1 | advisor / go given (hub 18-12); tier: affected |
| >> | 1 | ADVISOR-DASHBOARD-B-282 | UAT 27: Back Office Requests empty cards end under their message | Functional | 1 | advisor / go given (hub 18-12); tier: affected |
| ready | 2 | ADVISOR-DASHBOARD-B-283 | UAT 27: Questionnaire Forecast ASF range shows the dollar prefix (after SHELL-B-338) | Functional | 1 | advisor / ready, group 2 (hub 18-12); tier: affected |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

## Compliance (pointer: idle)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
