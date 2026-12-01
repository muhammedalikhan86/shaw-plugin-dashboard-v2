# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now. Grp = group, lowest runs first; X = waiting, grouped once it is free.

Updated: 2026-12-02 09:07

## Hub

1. Load test on UAT 11 (OFA-F-062): on Muhammed's "load test go"; the hub runs the cleanup after.
2. Next designer round: B127 (fold Advisor-Portfolio), a Shell-Pilots page, Pilots links outside shell/ by bare file name, O64/O65, advisor's five board fixes (sweep D).
3. With a stack up: load the wording starters (`docs/stash/OFA Workflow/references/Wording/Starters/`) into Muhammed's local database.
4. PS docs: correct any "held at Mimecast" line (test-site mail works; the Outbox hold explains the wait).
5. Later ("can wait"): cost-benefit, hours given back = hours a traditional build would take.

Waiting on Muhammed: Luke's login (pilot at the Production release); 5 PS live values (REL-013); the Initial vs renewal check; live checks of OFA-F-032, OFA-F-120, OFA-F-141; DART retest (OFA-F-209 part 2).
Waiting on others: Luke, Q2 joint-account signing (PRD Q17, OFA-F-023) and Q3 product correction (OFA-F-141); Agility, empty connectDocs Data (OFA-F-281) and the OFAREN type; Lachlan, telling OFACON from OFAREN.

Dates: Luke's acceptance testing closes 2026-12-04; code freeze 2026-12-11; production live before the office closure (2026-12-17 to 2027-01-05).

## Go-live (Maintenance and Fixes, hub-owned)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | REL-012 | End sweep: Adviser fixes tested and merged after the load test, then Compliance; PS sweep list first | Cosmetic | 3 | After the load test |
| | 2 | REL-013 | Live settings filled in | Functional | 2 | Waits on Muhammed's 5 PS values and Luke's login |
| | 3 | REL-016 | Live release with every safety switch thrown; the OFA pilot on with Luke only | Functional | 2 | After the load test; Muhammed deploys |
| | 3 | REL-022 | Check: live, the OFA tool reads the warehouse and PowerBI only through OFA procedures | Functional | 0 | At the live release |
| | 3 | REL-017 | Go-live load from the master spreadsheet | Functional | 2 | After the live release |
| | 3 | REL-018 | Live checks, the read-only checklist | Functional | 3 | After the load |
| | 3 | REL-019 | Go-live switch-on from the admin page | Functional | 1 | Last |
| | X | REL-025 | Adviser spelling in the product brief and state of play | Cosmetic | 1 | Held until Muhammed takes it in |
| | X | REL-024 | Handover: training, user documents, sign-off | Functional | ?? | Unsized |

## Shell (pointer: closed)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | SHELL-F-176 | Move committed credentials to a secrets store | Functional | 3 | After go-live |
| | X | PM-059 | Rate limiting | Functional | - | Kept, not now |

## Portfolio Services (pointer: closed)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | OFA-F-120 | Word converter for the notice PDF | Functional | 5 | Built; Muhammed's live check |
| | X | OFA-F-209 | Live DART filing (part 2) | Functional | 3 | Muhammed's DART retest |
| | X | OFA-F-277 | "In Complii" mark on the record's Documents: the screen | Functional | 3 | After design rows O64, O65 |
| | X | OFA-F-141 | Correct a product, logged in the trail | Functional | 5 | Built; waits on Luke's Q3 |
| | X | OFA-F-281 | Data connector: DART Get document route | Functional | 5 | Waits on Agility |
| | X | OFA-F-244 | Review the answer: a note per changed answer | Functional | 8 | Open, not yet scheduled |
| | X | OFA-F-271 | Complii documents fetched and filed into DART on open | Functional | 8 | After go-live |

## Advisor (pointer: closed)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | ADVISOR-DASHBOARD-F-180 | Process manual for the network release | Functional | ?? | Held until January 2027 |

## Compliance, Portfolio Services 2

Nothing queued.
