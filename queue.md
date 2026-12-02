# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.

Updated: 2026-12-02 13:50

## Hub

1. Load test on UAT 11 (OFA-F-062): next, once PS2's fold + OFA-B-424 group is merged (PS group 2 merged 02-12; Muhammed, 02-12); the hub runs the cleanup after.
2. UAT 12: ready on main (PS group 1 and PS2 OFA-F-244 merged 02-12; OFA-F-281 misses it); needs main pushed first.
3. Account switch to Muhammed: after the load test (Muhammed, 02-12), park every worker, then tell Muhammed to switch; the design round follows.

### Waiting on others

1. Luke: the product correction (OFA-F-141).
2. Agility: create the DART type `OFAREN`; answer on the empty Data from DART's Get document (OFA-F-281).
3. Lachlan: how to tell `OFACON` from `OFAREN` (Complii into DART group).
4. No owner yet: DART's open-a-document address, and whether staff have DART logins.

### When Muhammed logs in (John's account cannot add design files)

1. Design project: add the handed-back Shell-Pilots copy (or `docs/design/artboards/shell/Shell-Pilots.dc.html`) as `project/Shell-Pilots.dc.html`, then the B166 prompt, so B166-B168 come back.
2. Design project: remove `Advisor-Portfolio.dc.html` (B127 is done).
3. Send the designer prompt 2026-12-02 (3): O66, O68, O69 and O70 (`review-portfolio-services.md`), T44 and T95 (`review-advisor-dashboard.md`); one design session closes them with B166-B168.

## Designer rows (not yet back)

| Board | Row | What the designer does | For | Status |
|---|---|---|---|---|
| Adviser | T44 | Questionnaire Salutation column: one greeting naming every party by first name | ADVISOR-DASHBOARD-F-183 | Written; goes when Muhammed logs in |
| Portfolio Services | O68 | Prepare dialog: the greeting built from the ticked signers' first names | OFA-F-289 | Written; goes when Muhammed logs in |
| Shell | B166 | Shell-Pilots becomes a page of the design project (Muhammed adds the file first) | Pilot tool | Built outside the project; waits on Muhammed adding the file |
| Shell | B167 | Pilots page names its plugins as the app does | Pilot tool | Built outside the project; waits on Muhammed adding the file |
| Portfolio Services | O66 | Drop "The termination email can now be sent." from the terminate snackbar | OFA-B-421 | Written; goes when Muhammed logs in |
| Shell | B168 | Pilots page: pick members from the staff list | SHELL-F-218 | Built outside the project; waits on Muhammed adding the file |
| Portfolio Services | O69 | Review the answer: note boxes drawn at the app's 72/54px dialog rows, not 110px | OFA-F-244 | Written on ps2's branch (lands with the F-244 merge); goes when Muhammed logs in |
| Portfolio Services | O70 | Initial OFA prepare: each holder consents their own way (online or wet signature) on one account, if the board forces one format | OFA-F-023 answer | Written by ps2 (Initial OFA forces one format today); goes when Muhammed logs in |
| Adviser | T95 | OFA Notification Form: consent format chosen per holder, signatories shown for paper | OFA-F-290 (Adviser share) | Written (review-advisor-dashboard.md); goes when Muhammed logs in |

## Go-live (Maintenance and Fixes, hub-owned)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | REL-012 | UAT: End sweep on main before go-live | Cosmetic | 3 | Every component's sweep fixes on main; D-04 (PS sweep list picks) waits on Muhammed |
| | 2 | REL-013 | PROD: Live settings filled in | Functional | 2 | PS values in (merged 02-12); the rest at the live release |
| | 3 | REL-030 | PROD: Approved test-site wordings replace the starters before the production build | Functional | 2 | Before REL-016; ps |
| | 3 | REL-016 | PROD: Live release with every safety switch thrown; the OFA pilot on with Luke only | Functional | 2 | After the load test; Muhammed deploys |
| | 3 | REL-022 | PROD: Check: live, the OFA tool reads the warehouse and PowerBI only through OFA procedures | Functional | 0 | At the live release |
| | 3 | REL-017 | PROD: Go-live load from the master spreadsheet | Functional | 2 | After the live release |
| | 3 | REL-018 | PROD: Live checks, the read-only checklist | Functional | 3 | After the load |
| | 3 | REL-019 | PROD: Go-live switch-on from the admin page | Functional | 1 | Last |
| | X | REL-024 | HK: Handover: training, user documents, sign-off | Functional | ?? | Unsized |
| | X | REL-034 | HK: Remove the unused database attachment store (PS, Adviser, Compliance APIs; OFA-F-032 retired) | Functional | ?? | After go-live |

## Shell (pointer: raising make test-targeted)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | - | Raise and size a shell item: `make test-targeted C=<c> ITEMS=<ids>` (Jest --findRelatedTests on files changed vs origin/main, dotnet test --filter on the classes covering touched files, business tests by @<item-id>); hub 0.19.0 test tiers | Functional | ?? | Raising (hub, 02-12); build after UAT 12; tier: component |
| | X | - | REL-019 line in leftovers: DART filing only after Agility confirms OFAREN and the DataConnectors relay is live on the live site | Docs | - | Folded into shell's next group (REL-019 itself is sized under Go-live) |
| | X | - | B166-B168 check and B168 parity | Design | - | When Muhammed logs in: Shell-Pilots added to the design project |

## Portfolio Services (pointer: idle)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | OFA-F-281 | Data connector: DART Get document route | Functional | 5 | Waits on Agility (empty Data); not in group 1 |
| | X | OFA-F-141 | Correct a product, logged in the trail | Functional | 5 | Built; waits on Luke's Q3 |
| | X | OFA-F-289 | Initial OFA: greeting built from the ticked signers' first names | Functional | 2 | Waits on design row O68 |

Groups 1 and 2 ("Complii into DART") merged 2026-12-02. OFA-F-281 still waits on Agility (the OFAREN type); Lachlan to tell OFACON from OFAREN.

## Advisor (pointer: idle)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | ADVISOR-DASHBOARD-F-183 | Questionnaire Salutation column follows the joint greeting | Functional | 2 | Waits on design row T44 |
| | X | ADVISOR-DASHBOARD-F-184 | Adviser share of OFA-F-290: the OFA Notification Form chooses consent format per holder; Show signatories on paper forms | Functional | 3 | Taken in: before go-live, after the load test and UAT 12 (Muhammed, 02-12); waits on T95 and OFA-F-290's API |

## Portfolio Services 2 (pointer: joint-consent fold + B-424)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | - | Fold Compliance's joint-account answer (OFA-F-023, PRD Q17): written consent from each holder, formats may differ; check board and build allow a mixed account; if not, design row O70 (for the round after Muhammed switches) and a build item | Docs | - | Fold done (PRD v54); O70 written |
| >> | 1 | OFA-B-424 | History: "Save the answers" on a quarantined row logs "Answers saved by the OFA Team" with the note, as the board draws | Functional | 1 | Building, with the fold |
| | X | OFA-F-290 | Initial OFA: each holder chooses their own consent format (online or wet signature) on one account; DB, PS API, PS screen | Functional | 8 | Taken in: before go-live, after the load test and UAT 12 (Muhammed, 02-12); PS2's next group; waits on O70 and T95 |

## Compliance (pointer: idle)

Nothing queued.
