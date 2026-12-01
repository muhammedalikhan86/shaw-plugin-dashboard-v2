# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.

Updated: 2026-12-02 13:00

## Hub

1. Load test on UAT 11 (OFA-F-062): on Muhammed's "load test go"; the hub runs the cleanup after.

### Waiting on others

1. Luke: joint-account signing (OFA-F-023) and the product correction (OFA-F-141).
2. Agility: create the DART type `OFAREN`; answer on the empty Data from DART's Get document (OFA-F-281).
3. Lachlan: how to tell `OFACON` from `OFAREN` (Complii into DART group).
4. No owner yet: DART's open-a-document address, and whether staff have DART logins.

## Designer rows (back 02-12, shell checking)

| Board | Row | What the designer does | For | Status |
|---|---|---|---|---|
| Adviser | B127 | Fold the Advisor-Portfolio page into ofa-advisor-dashboard (a round of its own) | Board clean-up | Back; shell checking |
| Adviser | T44 | One greeting for both parties of a joint account? | - | Waiting on Luke |
| Portfolio Services | O64 | Documents list shows Complii files not yet in DART, with a status chip | OFA-F-277 (PS group 1) | Back; shell checking |
| Portfolio Services | O65 | Opening a Complii file files it into DART (three outcomes) | OFA-F-277 (PS group 1) | Back; shell checking |
| Shell | B166 | Shell-Pilots becomes a page of the design project (Muhammed adds the file first) | Pilot tool | Back; shell checking |
| Shell | B167 | Pilots page names its plugins as the app does | Pilot tool | Back; shell checking |
| Portfolio Services | O66 | Drop "The termination email can now be sent." from the terminate snackbar | OFA-B-421 | Back; shell checking |
| Shell | B168 | Pilots page: pick members from the staff list | SHELL-F-218 | Back; shell checking |

## Go-live (Maintenance and Fixes, hub-owned)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | REL-012 | End sweep: Adviser fixes tested and merged after the load test, then Compliance; PS sweep list first | Cosmetic | 3 | After the load test |
| | 2 | REL-013 | Live settings filled in | Functional | 2 | ps puts the PS values in (group 1) |
| | 3 | REL-030 | Approved test-site wordings replace the starters before the production build | Functional | 2 | Before REL-016; ps |
| | 3 | REL-016 | Live release with every safety switch thrown; the OFA pilot on with Luke only | Functional | 2 | After the load test; Muhammed deploys |
| | 3 | REL-022 | Check: live, the OFA tool reads the warehouse and PowerBI only through OFA procedures | Functional | 0 | At the live release |
| | 3 | REL-017 | Go-live load from the master spreadsheet | Functional | 2 | After the live release |
| | 3 | REL-018 | Live checks, the read-only checklist | Functional | 3 | After the load |
| | 3 | REL-019 | Go-live switch-on from the admin page | Functional | 1 | Last |
| | X | REL-024 | Handover: training, user documents, sign-off | Functional | ?? | Unsized |
| | X | REL-034 | Remove the unused database attachment store (PS, Adviser, Compliance APIs; OFA-F-032 retired) | Functional | ?? | After go-live |

## Shell (pointer: designer sync)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | - | Sync the designer's round and check the 7 rows | Design | - | Checking |
| | 2 | REL-019 | Go-live steps: DART filing only after Agility confirms OFAREN (one line in leftovers) | Functional | 0 | After the sync |

## Portfolio Services (pointer: closed)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | O64, O65 | Designer draws the Documents list with Complii files, and opening one | Design | - | Back; shell checking |
| >> | 1 | REL-013 | Production settings: Adviser link, OFA inbox, DART relay, OFAREN, Complii address | Functional | 1 | Building |
| >> | 1 | OFA-F-281 | Data connector: DART Get document route | Functional | 5 | Waits on Agility (empty Data) |
| >> | 1 | OFA-F-277 | Complii files on the record's Documents: the screen | Functional | 3 | After O64, O65 |
| >> | 1 | OFA-F-285 | The signed Initial OFA is filed in DART as OFACON (part of OFA-F-271) | Functional | 5 | Building |
| >> | 1 | OFA-B-421 | Drop the 'termination email can now be sent' message (that email is retired) | Functional | 1 | Building |
| >> | 1 | OFA-F-271 | Complii documents fetched and filed into DART on open (closes with F-277) | Functional | 8 | After F-277 |
| | X | OFA-F-141 | Correct a product, logged in the trail | Functional | 5 | Built; waits on Luke's Q3 |

Group 1, "Complii into DART": before the code freeze (2026-12-11); started 2026-12-02. Also waits on Agility (the OFAREN type) and Lachlan (telling OFACON from OFAREN).

## Advisor (pointer: closed)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | ADVISOR-DASHBOARD-F-180 | Process manual for the network release: a draft, gaps marked where the production release is not done | Functional | 3 | Building |
| >> | 1 | (new ID) | Renewal tracker menu count (left out of F-061) | Functional | 2 | Building |

## Portfolio Services 2 (pointer: closed)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | OFA-F-244 | Review the answer: a note per changed answer, the whole-record note in History | Functional | 8 | Packet written 30-11 |

## Compliance (pointer: idle)

Nothing queued.
