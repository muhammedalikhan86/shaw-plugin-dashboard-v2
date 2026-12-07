# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.


**Backlog** (Muhammed 07-12): each worker section ends with a `### Backlog (unscheduled)` table holding its Grp X rows (waiting, Later, Wishlist, unagreed). The table above it holds only scheduled work (>>, ready, numbered groups). When a backlog row is scheduled, move it up into the main table with a group number; when a new item is raised unscheduled, it goes straight into the backlog table. The checker reads both tables as the worker's queue.

**PERF** (Muhammed 07-12): every row about performance or speed (slow reads, locks, query plans, load tests, slow-procedure tracking) puts `PERF: ` straight after its `UAT <n>: `, `Later: ` or `Wishlist: ` tag, so the tag rule still holds. Add it when such a row is raised.
Updated: 2026-12-07 19:40

## Hub

**UAT 20 is on (2026-12-07 09:04, Muhammed):** the built work merges and the workers build UAT 20. Speed round 2, telemetry, the production pilot and the parity findings stay on hold. The UAT 18 feedback rows wait on Muhammed's read.

Stacks: hub checkout up for Muhammed (started 13:37); make down before tonight's 18:00 full run.

0. UAT 19 stabilisation: the handover to Luke; watch the test site; UAT 19 feedback goes to the shell worker's list first, ranked, then Muhammed decides.
1. UAT 18 feedback (OFA Tool UAT Feedback 04.12.26 and 06.12.26, Luke's copy 1 of 06.12 with screenshots): read by Muhammed 07-12. In UAT 20: D2-01, D2-02, D2-04a, D2-09, D1-01b, D2-06, D2-05, D2-03, D2-10b (D2-01, D2-02 ps2 group 3; D2-09, D2-10b ps group 4) and D1-02b (on main, 90e649fd3). Withdrawn by Luke: D2-08, D2-04b, D2-04d. The rest are Later rows in the Portfolio Services backlog.
2. UAT 20 merges (go 09:04): on main so far: ps2 group 1 (a121e3306), shell wave A (875aebe89), OFA-F-335 (d34bd8403), OFA-B-585 (0ca2d88cc), shell SHELL-B-272 to B-275 and OFA-B-563 part 1 (943c93a26, 30fad37cb), compliance's group (90e649fd3, migration 0318), advisor's SHELL-F-226 and T96 (c34c53fd6), ps group 1 (84ac66aca), advisor group 2 (8887d69ac), shell group 1 (3175baa0f), compliance group 1 (a43631ba7). Still to come: the full test run on main tonight (item 4).
3. UAT 20 plan, wave A only plus Luke's HIGH items (Muhammed 07-12); Monday check-first pages (items 17, 18, 35, 40) being written to docs/hub/2026-12-07-monday-check-first.md. Raising (Muhammed's "UAT 20 Consolidated Plan.docx" on his Desktop, items 1-41): being raised as PMBook rows, nothing built; then Muhammed prioritises. shell: 1, 3, 9, 10, 11+33, 18, 20, 22, 25, 30, 36, 37, 38, 40; ps: 2, 6, 7, 8, 12+13+34, 16, 17, 26, 35; advisor: 4, 5; compliance: 21+39, 23; hub (REL rows in docs/leftovers.md): 14, 15, 19, 24, 27, 28, 29, 31, 32; 41 (Kanban for the hub skill) goes to the Claude Improvements session.
4. Resumed on Muhammed's account 07-12 12:16; all five workers relaunched. Tonight after 18:00 (Muhammed 07-12): one full test run on main, `make down`, then `make test && npm run test:business` (manifests, 0318, 0322, seed data).
5. Sync fees on UAT (Muhammed 07-12): SQL refuses the test site's request to start the GridPay job, nothing changes; left as it is. Test Sync fees on production once it is deployed (go-live check).
6. UAT 20 scope frozen 2026-12-07; changelog and deploy notes drafted, release after ps group 2 and ps2 G4 merge and one full run on main
7. Full run on main for UAT 20 (make down, make test, npm run test:business), started 14:55
8. ADVISOR-DASHBOARD-F-201 merges only after Muhammed's review
12. advisor next group, before F-201: UAT 20 bugs ADVISOR-DASHBOARD-B-217 (2 pts, correction 'no such S-Account') and ADVISOR-DASHBOARD-B-218 (1 pt, Closures termination wording placeholder)
14. Waiting on Muhammed: may shell stop the app stack in the hub checkout? Blocks shell G1 wave 2 (PLUGIN0-F-019, SHELL-B-277) and Integration
15. Design row owed: page position of the new BackOfficeRequestReminder wording slot (OFA-F-385), after it merges

### On hold

1. Speed round 2: the slow reads left from the 03-12 UAT re-run (p95 5.0 s); target every query under 1 s at the peak; numbers in docs/hub/speed-log.md.
2. Telemetry collector (Muhammed, 02-12): plan in `docs/stash/telemetry/2026-12-02-telemetry-plan.md`; triage with Muhammed first.
3. Production pilot (Luke, 02-12) = the first go-live (REL-016, REL-017, REL-018, REL-035); needs OFA-F-297's adviser select modal (built, merges after the load test); Luke names the advisers.
4. Parity findings of 03-12 (all five components): each owning worker runs Findings Intake.
5. Held: OFA-F-399 (ps2, test data for SHELL-F-248 runbook 11.4/6.8), SHELL-F-252 (shell, runbook harness clock + OpenNextMonthOnIssue, after G1), compliance sample-file item for runbook 12.14 (ID pending)

### Waiting on others

1. Lachlan: how to tell `OFACON` from `OFAREN` (Complii into DART group).

## Release plan

**UAT 20** (released 07-12 15:23; shell, Portfolio Services, Advisor Dashboard, Compliance Dashboard, web and API each): see docs/releases.md.

**UAT 21**
0. On main: OFA-F-379 Luke: Download to print and sign on Separate Initial OFAs (7bfab628a); OFA-F-381 Luke (UAT 18 feedback, 06.12.26 copy 1) (7bfab628a); OFA-F-355 (ba113f173); COMPLIANCE-DASHBOARD-B-192 (67c7a3fd2); ADVISOR-DASHBOARD-F-202 "My requests" renamed "Back Office Requests" as Portfolio (55a9fdd95); COMPLIANCE-DASHBOARD-F-065 Closed month "Renewal notice as sent" PDFs are seeded; ADVISOR-DASHBOARD-B-218 Closures: Termination wording dialog shows the placeholder (86b2de3d0); REL-044 plan item 29: new test runbooks from UAT 19 and UAT 20 (e5f15a8b3); SHELL-F-235 plan item 30: test runbooks run automatically in Playwright (e5f15a8b3); SHELL-F-245 runbook flow 1, the month cycle, in Playwright (e5f15a8b3); SHELL-F-248 runbook flow 4, Compliance flows + read-only tours (e5f15a8b3).
1. ps (hub 07-12): OFA-F-393 Raised by the hub 2026-12-07
2. ps (hub 07-12): OFA-F-383 OFA dashboard > Overview, folded view, OFA-F-387 OFA Dashboard > Wording
3. ps2 (hub 07-12): OFA-F-375 Luke: terminating an OFA leaves its signing, OFA-F-385 Back Office Requests
4. shell (hub 07-12): SHELL-F-233 plan items 25 + 36: one health check per API that, SHELL-F-236 plan item 36: developer landing page, SHELL-B-277 Raised by the hub 2026-12-07
6. compliance (hub 07-12): COMPLIANCE-DASHBOARD-F-064 Compliance wording page shows client wordings, OFA-B-603 seeded issued notices fall back to the "[Test,
7. advisor (hub 07-12): SHELL-F-247 runbook flow 3, Adviser flows
10. compliance (hub 07-12): the month cycle, in Playwright
11. compliance (hub 07-12): Compliance flows + read-only tours
12. compliance (hub 07-12): SHELL-F-246 runbook flow 2, OFA Team flows


## Designer rows (out with the designer)

Waiting on Muhammed, from the 2026-12-07 round (synced, fff2b9ab1): T99 chips (board colours or the build's grey); Sync fees done/failed buttons (board's Close or the build's).

Later rounds: B186 (SHELL-F-236 developer landing page), a new screen, drawn only when that item is planned.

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

## Shell (pointer: group G1: SHELL-F-233, SHELL-F-236, SHELL-B-277 go given (hub 07-12))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | G1 | SHELL-F-233 | UAT 21: plan items 25 + 36: one health check per API that PRTG polls and the developer page reads | Functional | 3 | shell / go given (hub 07-12); tier: affected |
| >> | G1 | SHELL-F-236 | UAT 21: plan item 36: developer landing page; design row B186 first | Functional | ?? | shell / go given (hub 07-12); tier: affected |
| >> | G1 | SHELL-B-277 | UAT 21: Raised by the hub 2026-12-07; PMBook row with the code | Functional | 1 | shell / go given (hub 07-12); tier: affected |
| | G1 | PLUGIN0-F-019 | Later: Plugin0 API answers the platform health check | Functional | ?? | PMBook row with the code |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | SHELL-F-231 | Later: plan item 20: permission checks review; waits on ADVISOR-DASHBOARD-F-196 (plan item 4) | Functional | ?? | Raised 07-12 |
| | X | SHELL-F-234 | Later: plan item 25: business alerts, a daily summary email and a support guide | Functional | 5 | Raised 07-12 |
| | X | SHELL-F-237 | Later: plan item 37: one ID per user action carried everywhere; browser errors captured | Functional | 5 | Raised 07-12 |
| | X | SHELL-F-238 | Later: PERF: plan item 37: slow procedures and deadlocks tracked, a log viewer; waits on SHELL-F-232 | Functional | ?? | Raised 07-12 |
| | X | SHELL-F-239 | Later: plan item 38: change alerts: feature switch, pilot group, email wall, Send all | Functional | 3 | Raised 07-12 |
| | X | SHELL-F-243 | Later: the shell's own audit writes (switches, pilot group and role changes) into the audit store OFA-F-365 | Functional | 3 | Held for intake; OFA-F-365 on main (a43631ba7) |
| | X | SHELL-F-252 | Later: runbook harness: test clock after 8 Oct, OpenNextMonthOnIssue for runbook runs; after G1 | Functional | 2 | shell / Raised 07-12 |

## Portfolio Services (pointer: group 6/7: OFA-F-383, OFA-F-393, OFA-F-387, OFA-B-605, OFA-B-607, OFA-F-389, OFA-F-367 go given (hub 07-12); next: group 3)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 6 | OFA-F-383 | UAT 21: OFA dashboard > Overview, folded view: bars only, no numbers (Muhammed 07-12) | Functional | ?? | ps / go given (hub 07-12); tier: affected |
| >> | 6 | OFA-F-393 | UAT 21: Raised by the hub 2026-12-07; PMBook row with the code | Functional | 2 | ps / go given (hub 07-12); tier: affected |
| >> | 6 | OFA-F-387 | UAT 21: OFA Dashboard > Wording: a wording page for every non-client email (adviser, OFA Team, back office, reminders); Compliance keeps only client wordings (Muhammed 07-12) | Functional | ?? | ps / go given (hub 07-12); tier: affected |
| >> | 7 | OFA-B-605 | Later: No OFA obligations blocks Accept; ticked empties the other answers and allows Accept, unticked requires them | Functional | 2 | ps / go given (hub 07-12); tier: affected |
| >> | 7 | OFA-B-607 | Later: correction on a not-yet-accepted Initial OFA refused (51041); accept dbo.InitialOfa too | Functional | 3 | ps / go given (hub 07-12); tier: affected |
| >> | 7 | OFA-F-389 | Later: a test-only way for business scenarios to skip the send countdown | Functional | 1 | ps / go given (hub 07-12); tier: affected |
| >> | 7 | OFA-F-367 | Later: PS writes its own reads and changes into the audit store, naming the real person | Functional | 3 | ps / go given (hub 07-12); tier: affected |
| held | 3 | OFA-F-347 | Later: plan item 6: a fake, redacted UAT master spreadsheet made by script from the UAT accounts, in 4 versions (baseline, same, changed, bad rows) | Functional | 3 | Group 3, one run: F-347 files first, then F-349, then F-345 (Muhammed 07-12: linked); held until his go; all ambiguities settled 07-12 (rulings), ready on his go; tier: affected, no stack (.NET tests on LocalDB) |
| held | 3 | OFA-F-345 | Later: master spreadsheet upload, as at go-live: day 1 the master; in the pilot only the selected accounts; later uploads add accounts new to the master; when the pilot is cleared the master again, and for every account already in the tool a choice: override the tool's data with the master, or keep the tool's data (new UI, design row O106). Tests: database tests, no stack | Functional | 8 | Group 3, one run: F-347 files first, then F-349, then F-345 (Muhammed 07-12: linked); held until his go; reworked by Muhammed 07-12 (rulings): ps rewrites the PMBook row and resizes; O106 to the designer; ready on his go |
| held | 3 | OFA-F-349 | Later: plan item 7: reset modes on UAT only: reset to empty then load a snapshot spreadsheet, and reset to December; a gap over OFA-F-326. Ambiguous: which snapshots; does Reset to December replace OFA-F-326's seed | Functional | 8 | Group 3, one run: F-347 files first, then F-349, then F-345 (Muhammed 07-12: linked); held until his go; all ambiguities settled 07-12 (rulings), ready on his go |
| held | 4 | OFA-F-357 | Later: plan item 16: safe database scripts: versioned, safe to run twice, checked in review; on UAT run twice, run pending in order against a production schema copy, backup and transaction for data changes, compare schemas before go-live | Functional | 3 | ps / held (hub 07-12): parked by Muhammed, not UAT 20 |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | (UAT18 D2-04c) | Later: Luke (UAT 18 feedback): a Reference Date more than 365 days ahead, or within 3 months of today, should ask the person to confirm, wherever a Reference Date is entered (he marked it for further discussion). Proposed: one shared confirmation on every Reference Date entry (by hand, *Add to the master*, *Correct the Reference Date*), once Luke settles the two limits. Open question: are 365 days and 3 months the limits, and do they apply on the Adviser's side too; default: those limits, on the OFA Team's screens only | Functional | 3 |; rank MED |
| | X | OFA-F-319 | Later: Go-live load brings in each arrangement's pre-go-live Complii OFA periods (with REL-017 and REL-036); ambiguous: the source and how far back | Functional | 3 | On hold |
| | X | OFA-F-321 | Later: The tool records an OFA period for each of its own renewals (new Source value, migration); ambiguous: which event, the span, who 'accepted by' is, No OFA and terminations | Functional | 3 | On hold; after F-319; the ambiguities go to Muhammed at build |

## Portfolio Services 2 (pointer: group 5/6: OFA-F-375, OFA-F-385, OFA-F-397, OFA-F-369, OFA-F-391 Integration since 19:45 (affected); next: group 3)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 5 | OFA-F-375 | UAT 21: Luke: terminating an OFA leaves its signing request open, so the Adviser and client keep getting follow-ups, and the account stays on the Renewal tracker and the Pending and Expired lists. Proposed: a termination voids the open signing request and records it in History; a terminated arrangement drops off the Renewal tracker (Adviser Dashboard) and Signing and expiry's Pending (Compliance Dashboard). Checked: today a request is cancelled only at its close date, on a resend or on a paper copy; the tracker and Pending half is unchecked. The void half can't be tested on the test site while e-signing is off there | Functional | 5 | ps2 / Integration since 19:45 (affected) |
| >> | 5 | OFA-F-385 | UAT 21: Back Office Requests: Send reminder option beside Close by hand; the email is a fixed template in a new wording slot, on the OFA Dashboard Wording page (OFA-F-387); first wording drafted by us (Muhammed 07-12) | Functional | ?? | ps2 / Integration since 19:45 (affected) |
| >> | 6 | OFA-F-397 | Later: Terminated renewals send no notice or reminder | Functional | 2 | ps2 / go given (hub 07-12); tier: affected |
| >> | 6 | OFA-F-369 | Later: The test date reaches the email and send procedures too | Functional | 3 | ps2 / go given (hub 07-12); tier: affected |
| >> | 6 | OFA-F-391 | Later: Raised by the hub 2026-12-07; PMBook row with the code | Functional | 2 | ps2 / go given (hub 07-12); tier: affected |
| held | 3 | OFA-F-377 | Later: Luke: the OFA Team can't cancel a signing request, or send it again with corrected details (say a different fee), without terminating the OFA. Proposed: *Cancel the request* (voids it, recorded in History) and *Correct and send again* (re-made with the corrected details, replacing the old one). Today only a resend to another email address exists. Open question: which documents does it cover; default: renewal notices and Initial OFAs both. Can't be tested on the test site while e-signing is off | Functional | 8 | ps2 / held (hub 07-12): parked by Muhammed, cannot be tested on UAT |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | OFA-F-361 | Later: PERF: plan item 26: rerun the load tests on UAT 20 and publish the results to the status page; a gap over OFA-F-062 | Functional | 2 | Raised 07-12 by ps for ps2 |
| | X | OFA-B-497 | Later: PERF: the month-wide lock held through the issue; the 0315 fix was dropped (slower, more reads, untested lock order; ruling 05-12 05:29) | Functional | 1 | On hold, with speed round 2 |
| | X | OFA-B-525 | Later: PERF: Questionnaire_Read (highest definition, 0295): OPTION (RECOMPILE) on the statement that reuses a 13-code plan for one code; keep only if the one-code and 13-code reads both improve or hold | Functional | 2 | Parked for a cached-plan measurement; on hold, with speed round 2 |
| | X | OFA-F-308 | Later: the O70 Board Parity Check (1440px) and the @review-O70 scenario, then Done | Functional | 3 | Waits on Muhammed's O70 parity go |
| | X | OFA-F-395 | Later: PS health check; waits on SHELL-F-233 | Functional | 2 | PMBook row with the code |

## Advisor (pointer: group 5: ADVISOR-DASHBOARD-F-203 go given (hub 07-12); next: group B2)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 5 | ADVISOR-DASHBOARD-F-203 | Later: Raised by the hub 2026-12-07; waits on SHELL-F-233; PMBook row with the code | Functional | 1 | advisor / go given (hub 07-12); tier: affected |
| held | B2 | ADVISOR-DASHBOARD-F-201 | Later: questionnaire table: always-on editors for Forecast ASF, Email (not the OFA inbox case), Payment Frequency and Next Reference Date, behind a feature switch, on in Development only; trial: Muhammed decides after seeing it; no design row until scheduled | Functional | ?? | advisor / held (hub 07-12): built 5e44c3c59, awaiting Muhammed's review; switch advisor-dashboard.alwaysoneditors |
| held | 4 | SHELL-F-247 | UAT 21: runbook flow 3, Adviser flows | Functional | 8 | advisor / held (hub 07-12): paused by Muhammed |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | ADVISOR-DASHBOARD-F-196 | Later: plan item 4: Adviser transfers: what the new Adviser sees of an account moved to them. Ambiguous, for Karl or Nick: all history or from the transfer; does the old Adviser lose access at once; the old Adviser's notes, documents and messages; who reports and totals stay with; is the transfer recorded. Plan item 20 depends on it | Functional | ?? | Raised 07-12; waits on Karl or Nick, then Muhammed's priority |
| held | X | ADVISOR-DASHBOARD-F-198 | Later: plan item 5: a Show all page size on every paged Adviser table, capped near 200 rows, "200 of N" at the cap; tested at 200, 400 and 1,000 rows. Ambiguous for Muhammed: label "All" or "200". Replaces the wishlist ask | Functional | 5 | advisor / held (hub 07-12): held by Muhammed 07-12; label leaning 200 |
| | X | ADVISOR-DASHBOARD-B-217 | Later: Initial OFAs: Request a correction (Adviser code) refused with no such S-Account (UAT 20) | Functional | 2 | open, routed to OFA-B-607 (ps) |

## Compliance (pointer: group B2/C/D: COMPLIANCE-DASHBOARD-F-064, OFA-B-603, SHELL-F-241, SHELL-F-249, SHELL-F-251, COMPLIANCE-DASHBOARD-F-066 built, waiting merge 05b61c727; next: group B)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | B2 | COMPLIANCE-DASHBOARD-F-064 | UAT 21: Compliance wording page shows client wordings only (11 slots); the rest moves to OFA-F-387 | Functional | 3 | compliance / built, waiting merge 05b61c727; tier: affected; on main, switched off; PMBook row reads Built |
| >> | B2 | OFA-B-603 | UAT 21: seeded issued notices fall back to the "[Test data] Renewal notice" stub when Chrome or the letterhead is missing; seed through the real renderer or fail loudly (Muhammed 07-12) | Functional | ?? | compliance / built, waiting merge d49122fcc; tier: affected; on main; ps fixes its PMBook row's column shift in group 7 |
| >> | C | SHELL-F-241 | Later: table-tools: save column choices per user between visits | Functional | ?? | compliance / go given (hub 07-12); tier: affected |
| >> | C | SHELL-F-249 | Later: every table with the coloured chip (filter) bar shows it compact to begin with (Muhammed 07-12) | Functional | ?? | compliance / go given (hub 07-12); tier: affected |
| >> | C | SHELL-F-251 | Later: Shaw Portal browser-tab icon from the Shaw and Partners site logo, rounded corners | Functional | ?? | compliance / go given (hub 07-12); tier: affected |
| >> | D | COMPLIANCE-DASHBOARD-F-066 | Later: Raised by the hub 2026-12-07; waits on SHELL-F-233; PMBook row with the code | Functional | 2 | compliance / go given (hub 07-12); tier: affected |
| held | B | SHELL-F-246 | UAT 21: runbook flow 2, OFA Team flows | Functional | 8 | queued (hub 07-12), compliance group B after group A; HELD (usage short) |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | COMPLIANCE-DASHBOARD-F-063 | Later: the audit review screen: search and export the audit log | Functional | 3 | Held until design row C166 is Done |
| | X | REL-032 (time-travel flows) | Later: UAT runbook: end-to-end critical-path journeys run on a local stack with the test clock, one per branch; flow list to the hub first, then written | Docs | 5 | On hold; waits on Muhammed's A/B |
| | X | COMPLIANCE-DASHBOARD-F-067 | Later: sample Renewal notice v5 docx for runbook step 12.14; held | Functional | 1 | compliance / Raised 07-12 |
