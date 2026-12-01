# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.

Updated: 2026-12-02 09:31

## Hub

1. Load test on UAT 11 (OFA-F-062): on Muhammed's "load test go"; the hub runs the cleanup after.
2. Next designer round: the rows in **Designer rows** below.
3. PS docs: correct any "held at Mimecast" line (test-site mail works; the Outbox hold explains the wait).

Waiting on Muhammed: Luke's login (pilot at the Production release); 5 PS live values (REL-013); the Initial vs renewal check; live checks of OFA-F-032, OFA-F-120, OFA-F-141; DART retest (OFA-F-209 part 2).
Waiting on others: Luke, Q2 joint-account signing (PRD Q17, OFA-F-023) and Q3 product correction (OFA-F-141); Agility and Lachlan for the Complii into DART group (below).

## Designer rows (piled up, not yet sent)

| Board | Row | What the designer does | For | Status |
|---|---|---|---|---|
| Adviser | B127 | Fold the Advisor-Portfolio page into ofa-advisor-dashboard | Board clean-up | Built in part 30-11; finish next round |
| Adviser | (sweep D) | Five board fixes from the Adviser end sweep | REL-012 | No row IDs yet |
| Adviser | T44 | One greeting for both parties of a joint account? | - | Waiting on Luke |
| Portfolio Services | O64 | Documents list shows Complii files not yet in DART, with a status chip | OFA-F-277 (PS group 1) | Written, not sent |
| Portfolio Services | O65 | Opening a Complii file files it into DART (three outcomes) | OFA-F-277 (PS group 1) | Written, not sent |
| Portfolio Services | (new) | A note per changed answer, if the board draws one note | OFA-F-244 (PS2 group 1) | ps2 checks the board first |
| Shell | (new) | A Shell-Pilots page in the design project | Pilot tool | No row ID yet |
| Shell | (new) | Pilots links outside shell/ by bare file name | Pilot tool | No row ID yet |

## Go-live (Maintenance and Fixes, hub-owned)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | REL-012 | End sweep: Adviser fixes tested and merged after the load test, then Compliance; PS sweep list first | Cosmetic | 3 | After the load test |
| | 2 | REL-013 | Live settings filled in | Functional | 2 | Waits on Muhammed's 5 PS values and Luke's login |
| | 3 | REL-030 | Approved test-site wordings replace the starters before the production build | Functional | 2 | Before REL-016; ps |
| | 3 | REL-016 | Live release with every safety switch thrown; the OFA pilot on with Luke only | Functional | 2 | After the load test; Muhammed deploys |
| | 3 | REL-022 | Check: live, the OFA tool reads the warehouse and PowerBI only through OFA procedures | Functional | 0 | At the live release |
| | 3 | REL-017 | Go-live load from the master spreadsheet | Functional | 2 | After the live release |
| | 3 | REL-018 | Live checks, the read-only checklist | Functional | 3 | After the load |
| | 3 | REL-019 | Go-live switch-on from the admin page | Functional | 1 | Last |
| | X | REL-024 | Handover: training, user documents, sign-off | Functional | ?? | Unsized |

## Shell (pointer: closed)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| ready | 1 | REL-031 | Adviser spelling in the product brief and state of play | Cosmetic | 1 | Scheduled; starts on Muhammed's go |
| | X | SHELL-F-176 | Move committed credentials to a secrets store | Functional | 3 | After go-live |
| | X | PM-059 | Rate limiting | Functional | - | Kept, not now |

## Portfolio Services (pointer: closed)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| ready | 1 | O64, O65 | Designer draws the Documents list with Complii files, and opening one | Design | - | Next designer round |
| ready | 1 | OFA-F-209 | Live DART filing (part 2) | Functional | 3 | Muhammed's DART retest |
| ready | 1 | OFA-F-281 | Data connector: DART Get document route | Functional | 5 | Waits on Agility (empty Data) |
| ready | 1 | OFA-F-277 | Complii files on the record's Documents: the screen | Functional | 3 | After O64, O65 |
| ready | 1 | OFA-F-271 | Complii documents fetched and filed into DART on open (closes with F-277) | Functional | 8 | After F-277 |
| | X | OFA-F-120 | Word converter for the notice PDF | Functional | 5 | Built; Muhammed's live check |
| | X | OFA-F-141 | Correct a product, logged in the trail | Functional | 5 | Built; waits on Luke's Q3 |

Group 1, "Complii into DART": before the code freeze (2026-12-11); ready, starts on Muhammed's go. Also waits on Agility (the OFAREN type) and Lachlan (telling OFACON from OFAREN).

## Advisor (pointer: closed)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| ready | 1 | ADVISOR-DASHBOARD-F-180 | Process manual for the network release: a draft, gaps marked where the production release is not done | Functional | 3 | Starts on Muhammed's go |

## Portfolio Services 2 (pointer: closed)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| ready | 1 | (design row) | Board: a note per changed answer when entering answers; the whole-record note in History | Design | - | Only if the board draws one note; ps2 checks first |
| ready | 1 | OFA-F-244 | Review the answer: a note per changed answer, the whole-record note in History | Functional | 8 | Packet written 30-11; starts on Muhammed's go |

## Compliance (pointer: closed)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| ready | 1 | REL-032 | UAT Runbook: one document per user (Compliance Officer, Adviser, OFA Team), every flow the tool offers, end to end | Functional | 8 | Starts on Muhammed's go |
