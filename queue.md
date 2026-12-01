# Worker queue

What each worker does next, in order. Forward view only: what is next, never what is behind. Ordered from `docs/leftovers.md` and the PMBooks' open rows; finished work is recorded only in its PMBook.
**>>** = being worked on now. Grp = group, lowest runs first; X = waiting, grouped once it is free.

Updated: 2026-12-01 22:15

## Hub

0. UAT 10 released 01-12 15:40 (portfolio-services, compliance-dashboard); test-site mail confirmed working. 02-12, when Muhammed is back: he releases the pilot work to UAT (every pilot item merged and green tonight), then the load test runs on it (Muhammed 01-12); the hub runs the cleanup. The UAT mail hold is off (Muhammed 01-12; all UAT mail goes to the test mailbox).
0b. Designer round 01-12 (2) synced 3fbd34394 (13 rows Done); demo pushed (v2 d0e92bd). Next round: B127 (fold Advisor-Portfolio), a Shell-Pilots page in the design project, Pilots links outside shell/ by bare file name, O64/O65.
1. Workers: all pilot work is on main (shell group 3a4f4e7d6, advisor wiring cdcd250d8, ps OFA-F-283 468b18e20); shell also merged SHELL-B-252 (67a01f982), SHELL-B-253 (8be6ca0d9), the REL-013 live-settings list (44dddc5e0, e41c18de7) and the Portfolio Services live switch on at Production release (5eb522460); ps load-test readiness and O64/O65 rows merged 79d654a07. Design sync done (3fbd34394); ps B162 test steps merged (6bb75061d); advisor compliance build fix merged (3891e3933); shell on standby; ps fixing B162 test data and the SMA wording; advisor fixing B155 and two column-sort findings; one stack at a time; ps2 closed by Muhammed (reopened only if work needs it). Hub: full test run and a full parity check (helper) on 3891e3933; then fixes; whatever is done by morning goes into Muhammed's UAT release 02-12, then the load test. Waiting on Muhammed: Luke's login (for the pilot at Production release); the Initial vs renewal check; the live checks of OFA-F-032, OFA-F-120 and OFA-F-141.
2. UAT 8: released 30-11 15:49, data loaded, changelog and status committed locally (v2 4f64a98, 5f9d78b). Blocked: the plugins' feature switches were never created on UAT (shell API started before the new manifests landed), so Portfolio and Book of business stay hidden and PS mail and timed jobs read off. No recycle (Muhammed 30-11): SHELL-B-222 done (a5d0d9485); ps2 full run merged (58e583caa, all green); UAT 9 released 30-11 17:04 from e89ba60e1 (resumed from step 3 after a dirty-tree stop, Muhammed OK); changelog and status published; its first switch read seeds the missing switches; then the per-user checks.
3. Go-live switches (Muhammed 30-11): Production ships with every risky feature off (Annature e-signing, outbound mail, timed jobs, DART, and anything else that could break unsupported over the closure), each turned on from an admin page only developers see. Audit done (docs/hub/analysis/2026-11-30-go-live-switches.md). One feature-switch table in the shell database and a developer-only admin page in the shell; every new feature ships with a switch there (Muhammed 30-11). Shell raises the table, page and contract; PS registers and reads its switches.
4. Acceptance testing (Luke): a timebox, no points, closes 2026-12-04. Feedback after that waits until after the office closure.
5. Luke, email "OFA tool: open questions before go-live": questions 2 and 3 wait on his reply; he agreed to come back. Q2 = PRD Q17, joint-account signing (OFA-F-023; the tool keeps each party signing their own way meanwhile). Q3 = OFA-F-141, product correction (a: OFA Team corrects it in the tool, logged; b: fix in the source system). This week: Muhammed's DART retest (OFA-F-209 part 2); the February-peak load test (OFA-F-062) is done.
6. Dates: code freeze 2026-12-11; production deployed, tested (load test included) and live before the office closure, 2026-12-17 to 2027-01-05. Work order: Luke's bugs, then go-live switches and production, then other functional items, then look and feel. No idle worker.
7. Go-live gate (before prod): only the OFA database reads DataWarehouse and PowerBI (REL-022, code done).
8. Designer round 30-11: synced by ps (17 rows Done), merged 052b0ecca, demo refreshed locally (v2 723d16f). Left: B127 (fold Advisor-Portfolio into ofa-advisor-dashboard) goes to the next round. L1: "an Ongoing Fee Arrangement" (Muhammed 30-11); advisor builds it so, board fixed next round. Going page files deleted from the design project by Muhammed. Was: prompt written (22 rows: page clean-up to the nine pages K8, K9, B127, Q26 plus every other page off the nine; K4-K7, page minimum, L1-L5, P89, P98, Q25, B126, B128, carries O63, M40, W47). Sent; designer done 30-11; synced and merged (above). Next: shell and advisor re-point board comments.
9. Each test-site release includes, as part of the release: the business changelog (page and PDF) in v2 `changelogs/`, a row in `uat-notes.json`, the status page update, and a v2 push right away, at any hour (Muhammed 30-11).
10. With a stack up: load the wording starters (`docs/stash/OFA Workflow/references/Wording/Starters/`) into Muhammed's local database.
11. End sweep, last: after the designer's work is synced, built and hand-tested; every parity check.
12. Complii PDFs into DART (Muhammed 30-11): OFA-F-271, rewritten as fetch and file on open (size 8, merged ba64662ce), after go-live; the PDFs no longer go to SharePoint (Neeraj, told 30-11), so they come from Complii; it files each PDF as OFAREN or OFACON under its S-Account and links it to its period at filing (S-001 question 8). To raise in the PS PMBook when PS is free.
    Type assumption: the account opening date rule (Initial OFA vs renewal). Depends on OFA-F-138 and OFA-S-001.
13. DART: filing works and is in the warehouse (DataWarehouse.dbo.Documents, ImportId 24249187 = DART's ID). The test doc stays in DART. Open: the OFAREN type (Agility creates it; Muhammed mailed them 01-12) and how to tell OFACON from OFAREN (Lachlan built the endpoint; Muhammed asks him); the download route (spike OFA-S-009, ps). Until then Open goes to DART's account page.
14. Later (Muhammed 30-11, "can wait"): cost-benefit, the software engineer's hours given back a year should be the hours a traditional build would have taken.
16. Complii documents on UAT: list-only (Muhammed 01-12). ps2 OFA-B-417 adds S20185 and S19630 with real Complii files; shows after a UAT refresh. Opening is tested later with a real account on Production.
17. Data connector deploy (OFA-F-281, Muhammed 01-12): keep Windows sign-in on the Agility Get; the Production IIS app SIC2IWS1/Default/API/DataConnectors already has Windows Authentication and Anonymous both on (Muhammed's screenshot 01-12), so no IIS change. When the Portfolio API calls the Get, its client sends its Windows identity (UseDefaultCredentials = true).
15. Test-site mail works (01-12): never Mimecast and never a bug. The approval Outbox hold (dbo.MailHold, on since 24-11, Nick) keeps every email until the OFA Team approves it; Muhammed approved, and the mail arrived. Muhammed removed the hold on UAT (01-12): safe, all UAT mail goes to the test mailbox; no hold step in the load test. To do: correct the PS docs' "held at Mimecast" lines (PMBook, handoff). Load test paused until Muhammed says go.

## Go-live (Maintenance and Fixes, hub-owned)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | 2 | REL-013 | Live settings filled in | Functional | 2 | List written (docs/hub/analysis/2026-12-01-live-settings.md); Muhammed supplies 5 PS values and Luke's login |
| | 3 | REL-022 | Check the database pathway: live, the OFA tool reads the warehouse and PowerBI only through OFA procedures | Functional | 0 | A check at the live release |
| | 3 | REL-016 | Live release, labelled and recorded, with every safety switch thrown (Muhammed 01-12): mail off, advisor-dashboard.version2pages off, DART filing off, reminder emails off, Annature off, the OFA pilot on with Luke its only member (no Adviser or Compliance access) | Functional | 2 | After the load test and the pilot tool; Muhammed deploys (DEP-3) |
| | 3 | REL-017 | Go-live load from the master spreadsheet | Functional | 2 | After the live release |
| | 3 | REL-018 | Live checks, the read-only checklist | Functional | 3 | After the load |
| | 3 | REL-019 | Go-live switch-on from the admin page | Functional | 1 | Last, in the agreed order |
| >> | 1 | REL-012 | End sweep: fresh disparity checks, list first, then designer prompt / small fixes / big ones to Muhammed | Cosmetic | 3 | shell's Shell and Landing fixes on main (7d8259b9d); advisor Adviser fixes to test and merge after the load test, then Compliance; ps2 PS sweep on standby, list first; designer round 01-12 (2) synced 3fbd34394 |
| | X | REL-025 | Adviser spelling in the product brief and state of play (~230 tracked changes) | Cosmetic | 1 | Held until Muhammed takes it in |
| | X | REL-024 | Handover: training, user documents, sign-off | Functional | ?? | Unsized |

## Shell (pointer: standby)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | SHELL-F-176 | Move committed credentials to a secrets store | Functional | 3 | Held until after go-live (Muhammed 2026-11-25) |
| | X | PM-059 | No rate limiting | Functional | - | Kept, not now (Muhammed) |

## Portfolio Services (pointer: B162 against the build)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | B162 | Test data so the "PAPER COPY UPLOADED" status shows on the Renewal tracker; plus the "SMA" wording finding (findings 2026-12-01-all-2) | Cosmetic | 1 | Red in the full run; one stack, then "stack down" |
| | X | OFA-F-277 | "In Complii" mark on the record's Documents, with Open: the screen | Functional | 3 | API Done; screen after design rows O64, O65 |
| | X | OFA-F-141 | Correct a product, logged in the trail (plus migration 0222) | Functional | 5 | Blocked: Luke, Q3 of the 30-11 email (in the tool, or in the source system); he will come back |
| | X | OFA-F-281 | Data connector (WebApis): Add errors passed back and logged (2 pts), then the DART Get document route (3 pts) | Functional | 5 | Checked in by Muhammed (01-12); waits on Agility's answer to the empty-Data question |

## Portfolio Services 2 (pointer: closed by Muhammed; reopened only if work needs it)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

## Advisor (pointer: B155 and two sort findings)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | B155 | Compliance starter wordings show today's loaded date, not the board's 01-09-2026; fix the test data | Cosmetic | 1 | Red in the full run |
| >> | 1 | (finding) | Compliance Closed months: Notice and Answers columns sort; Adviser Questionnaire: Selection, Salutation, Email columns sort | Functional | 2 | Findings 2026-12-01-all-2; no stack until ps's is down |
| | X | (sweep D) | Five board fixes for the designer prompt | Cosmetic | - | Designer prompt |
| | X | ADVISOR-DASHBOARD-F-180 | Process manual for the network release | Functional | ?? | Held until January 2027 |

## Compliance (pointer: stand by)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
