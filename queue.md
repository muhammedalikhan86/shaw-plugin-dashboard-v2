# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.


**Backlog** (Muhammed 07-12): each worker section ends with a `### Backlog (unscheduled)` table holding its Grp X rows (waiting, Later, Wishlist, unagreed). The table above it holds only scheduled work (>>, ready, numbered groups). When a backlog row is scheduled, move it up into the main table with a group number; when a new item is raised unscheduled, it goes straight into the backlog table. The checker reads both tables as the worker's queue.

**PERF** (Muhammed 07-12): every row about performance or speed (slow reads, locks, query plans, load tests, slow-procedure tracking) puts `PERF: ` straight after its `UAT <n>: `, `Later: ` or `Wishlist: ` tag, so the tag rule still holds. Add it when such a row is raised.
Updated: 2026-12-08 14:23

## Hub

**UAT 20 is on (2026-12-07 09:04, Muhammed):** the built work merges and the workers build UAT 20. Speed round 2, telemetry, the production pilot and the parity findings stay on hold. The UAT 18 feedback rows wait on Muhammed's read.

Stacks: hub checkout up for Muhammed (started 13:37); make down before tonight's 18:00 full run.

0. UAT 19 stabilisation: the handover to Luke; watch the test site; UAT 19 feedback goes to the shell worker's list first, ranked, then Muhammed decides.
1. UAT 18 feedback (OFA Tool UAT Feedback 04.12.26 and 06.12.26, Luke's copy 1 of 06.12 with screenshots): read by Muhammed 07-12. In UAT 20: D2-01, D2-02, D2-04a, D2-09, D1-01b, D2-06, D2-05, D2-03, D2-10b (D2-01, D2-02 ps2 group 3; D2-09, D2-10b ps group 4) and D1-02b (on main, 90e649fd3). Withdrawn by Luke: D2-08, D2-04b, D2-04d. The rest are Later rows in the Portfolio Services backlog.
3. UAT 20 plan, wave A only plus Luke's HIGH items (Muhammed 07-12); Monday check-first pages (items 17, 18, 35, 40) being written to docs/hub/2026-12-07-monday-check-first.md. Raising (Muhammed's "UAT 20 Consolidated Plan.docx" on his Desktop, items 1-41): being raised as PMBook rows, nothing built; then Muhammed prioritises. shell: 1, 3, 9, 10, 11+33, 18, 20, 22, 25, 30, 36, 37, 38, 40; ps: 2, 6, 7, 8, 12+13+34, 16, 17, 26, 35; advisor: 4, 5; compliance: 21+39, 23; hub (REL rows in docs/leftovers.md): 14, 15, 19, 24, 27, 28, 29, 31, 32; 41 (Kanban for the hub skill) goes to the Claude Improvements session.
5. Sync fees on UAT (Muhammed 07-12): SQL refuses the test site's request to start the GridPay job, nothing changes; left as it is. Test Sync fees on production once it is deployed (go-live check).
8. ADVISOR-DASHBOARD-F-201 merges only after Muhammed's review
12. advisor next group, before F-201: UAT 20 bugs ADVISOR-DASHBOARD-B-217 (2 pts, correction 'no such S-Account') and ADVISOR-DASHBOARD-B-218 (1 pt, Closures termination wording placeholder)
15. Full test run owed after compliance group C (c7dd2d080) once Muhammed allows full runs
16. Full test run owed after shell G1 (689b9e3b5): Shell.Hosting and Shell.TestKit are shared
18. after compliance group B merges: docs/uat-runbook/compliance-officer.md 270-271 and 282 (12.6) to client-wordings-only; uat-20 copy untouched. After ps2 group 7 merges: uat-20/automation.md L105-108 wording (OFA-F-399)
26. Designer round 08-12 (4) sent 2026-12-08 (O113-O119, B190, B191, PAGES: Shell-* pages into one 'shell'); sync when the designer is done
28. F-201 review: advisor brings up offset 20 (F-201 branch, switch on) for Muhammed to click through at localhost:4220 once shell's G5 stack is down; stays up until he is done
29. Migrations: 0345 used by OFA-B-619 (ps2); 0346 reserved for OFA-B-627 (ps); 0343 retired unused; next free 0347
31. Round 08-12 (4) also asks the designer to combine every Shell-* page into one page 'shell' (Launcher, LandingPagePlugin stay); at the sync, update the sync mapping and hub.json design.changeLogs
32. Stack slots: compliance group B re-check (offset 30, ~15 min); advisor 4220 held for Muhammed's F-201 recheck
33. Shell owes the live proof of Compliance 2.11, 11.1 and month-cycle 1.2/8.5 once COMPLIANCE-DASHBOARD-B-196 and OFA-B-639 are on main
34. Later, ask Muhammed: should Compliance's audit search (COMPLIANCE-DASHBOARD-F-063) also read the shell's dbo.ShellAuditEntry (SHELL-F-243)?

### On hold

1. Speed round 2: the slow reads left from the 03-12 UAT re-run (p95 5.0 s); target every query under 1 s at the peak; numbers in docs/hub/speed-log.md.
2. Telemetry collector (Muhammed, 02-12): plan in `docs/stash/telemetry/2026-12-02-telemetry-plan.md`; triage with Muhammed first.
3. Production pilot (Luke, 02-12) = the first go-live (REL-016, REL-017, REL-018, REL-035); needs OFA-F-297's adviser select modal (built, merges after the load test); Luke names the advisers.
4. Parity findings of 03-12 (all five components): each owning worker runs Findings Intake.

### Waiting on others

1. Lachlan: how to tell `OFACON` from `OFAREN` (Complii into DART group).

## Release plan

**UAT 20** (released 07-12 15:23; shell, Portfolio Services, Advisor Dashboard, Compliance Dashboard, web and API each): see docs/releases.md.

**UAT 21**
0. On main: OFA-F-379 Luke: Download to print and sign on Separate Initial OFAs (7bfab628a); OFA-F-381 Luke (UAT 18 feedback, 06.12.26 copy 1) (7bfab628a); OFA-F-355 (ba113f173); COMPLIANCE-DASHBOARD-B-192 (67c7a3fd2); ADVISOR-DASHBOARD-F-202 "My requests" renamed "Back Office Requests" as Portfolio (55a9fdd95); COMPLIANCE-DASHBOARD-F-065 Closed month "Renewal notice as sent" PDFs are seeded; ADVISOR-DASHBOARD-B-218 Closures: Termination wording dialog shows the placeholder (86b2de3d0); REL-044 plan item 29: new test runbooks from UAT 19 and UAT 20 (e5f15a8b3); SHELL-F-235 plan item 30: test runbooks run automatically in Playwright (e5f15a8b3); SHELL-F-245 runbook flow 1, the month cycle, in Playwright (e5f15a8b3); SHELL-F-248 runbook flow 4, Compliance flows + read-only tours (e5f15a8b3); OFA-F-383 OFA dashboard > Overview, folded view (f7fb2058b); OFA-F-393 Raised by the hub 2026-12-07; PMBook row with the code (f7fb2058b); OFA-F-387 OFA Dashboard > Wording (f7fb2058b); OFA-B-603 seeded issued notices fall back to the "[Test data] Renewal (d49122fcc); OFA-F-375 Luke: terminating an OFA leaves its signing request open (e285cd942); OFA-F-385 Back Office Requests (e285cd942); SHELL-F-249 every table with the coloured chip (filter) bar shows it; SHELL-F-241 table-tools: save column choices per user between visits (c7dd2d080); SHELL-F-251 Shaw Portal browser-tab icon from the Shaw and Partners (c7dd2d080); COMPLIANCE-DASHBOARD-F-064 Compliance wording page shows client wordings only (11; OFA-B-605 No OFA obligations blocks Accept (23d450ee8); OFA-B-607 correction on a not-yet-accepted Initial OFA refused (23d450ee8); OFA-B-609 Accept tip names a signatory waiting on the Back Office (23d450ee8); OFA-F-367 PS writes its own reads and changes into the audit store (23d450ee8); OFA-F-389 a test-only way for business scenarios to skip the send (23d450ee8); OFA-F-401 Monthly cycle: cull and closed-cull tables share a (23d450ee8); SHELL-F-233 plan items 25 + 36: one health check per API that PRTG (689b9e3b5); SHELL-F-236 plan item 36: developer landing page; design row B186 first (689b9e3b5); SHELL-B-277 Raised by the hub 2026-12-07; PMBook row with the code (689b9e3b5); PLUGIN0-F-019 Plugin0 API answers the platform health check (689b9e3b5); SHELL-B-278 /health checkedAt shows an API's pinned test clock (03b9da67a); OFA-F-347 plan item 6: a fake, redacted UAT master spreadsheet made (eaf6c98e4); OFA-F-349 plan item 7: reset modes on UAT only (eaf6c98e4); OFA-F-345 master spreadsheet upload, as at go-live: day 1 the master (eaf6c98e4); OFA-F-357 plan item 16: safe database scripts (eaf6c98e4); SHELL-F-255 make install sets git core.longpaths true (long PS (582264b96); OFA-F-369 The test date reaches the email and send procedures too (e2a23cc4b); OFA-F-397 Terminated renewals send no notice or reminder (e2a23cc4b); OFA-F-391 Raised by the hub 2026-12-07; PMBook row with the code (e2a23cc4b); OFA-B-611 Queued renewal notice with envelope or send started not (e2a23cc4b); OFA-F-395 PS health check (e2a23cc4b); SHELL-F-254 make up warns when the OFA register holds the day-one seed (7e42e1174); SHELL-B-279 BTTAGS runbook runs reuse stale generated specs (bddgen (7e42e1174); SHELL-F-252 runbook harness: test clock after 8 Oct (9ad61be42); SHELL-B-280 Month-cycle runbook settle steps leave one row To settle (9ad61be42); SHELL-B-281 stage 6 step 6.7 opens the wrong Issuance tab (9ad61be42); SHELL-B-282 saved table choices leak between business-test runs (9ad61be42); SHELL-F-247 runbook flow 3, Adviser flows (982426972); ADVISOR-DASHBOARD-F-203 Raised by the hub 2026-12-07; PMBook row with the code (982426972); ADVISOR-DASHBOARD-B-217 Initial OFAs: Request a correction (Adviser code) refused (982426972); OFA-F-399 Test data for SHELL-F-248 runbook steps 11.4 and 6.8 (f7aa386ea); OFA-F-377 Luke: the OFA Team can't cancel a signing request (d9df1a12c); OFA-F-403 RegisterSeed.SeedAttachmentFolder finds the repo without (d9df1a12c); OFA-B-613 In-place tests 0105/0144/0153/0159 red on main (d9df1a12c); ADVISOR-DASHBOARD-B-220 acted-as Adviser's Portfolio layout is never saved (691aabdd3); SHELL-F-234 plan item 25: business alerts; SHELL-F-239 plan item 38: change alerts; SHELL-B-283 stale business-test support steps found by the F-247 run; ADVISOR-DASHBOARD-B-221 No OFA obligations dialog opens without focus on Reason (18053551f); ADVISOR-DASHBOARD-B-222 Runbook flow-01-04 expects Signing as at on Portfolio (18053551f); ADVISOR-DASHBOARD-B-223 Runbook flow-05-09: no Nothing was sent dialog after Submit (18053551f); OFA-F-405 October Reference Dates in the September story so November (29f95826f); REL-049 UAT 21 runbooks: cover what changed since UAT 20 (0cec62145); SHELL-F-256 automate Compliance Officer runbook steps 2.11 (0cec62145); SHELL-B-284 find.ts matches a drop-down name with or without a trailing (0cec62145); SHELL-F-257 make uat-data: copy the test site's Misc data into this (80ad57c51); PLUGIN0-F-020 Sidebar: Plugin0 is named Component Library (80ad57c51); SHELL-B-285 scripts/ofa-migration-checksums.ps1 cannot update the line (80ad57c51); SHELL-F-243 the shell's own audit writes (switches (80ad57c51); OFA-F-411 Send now beside Cancel in the email-wall grace period (ef090e6c9); OFA-B-619 Approve and Approve selected disabled while a send (ef090e6c9); OFA-F-413 Attachments on the OFA Team's Back Office change request (ef090e6c9).
7. advisor (hub 07-12): Adviser flows
12. compliance (hub 07-12): SHELL-F-246 runbook flow 2, OFA Team flows


## Designer rows (out with the designer)

Waiting on Muhammed, from the 2026-12-07 round (synced, fff2b9ab1): T99 chips (board colours or the build's grey); Sync fees done/failed buttons (board's Close or the build's).

Later rounds: B186 (SHELL-F-236 developer landing page), a new screen, drawn only when that item is planned.

| Row | Item | For | Status |
|---|---|---|---|
| O113 | Outbox email preview card a fixed 40% of the content area, scrolls inside (OFA-B-617) | ps | Open |
| O114 | Send now beside Cancel in the email-wall grace period (OFA-F-411) | ps2 | Open |
| O115 | Attachments on the OFA Team's Back Office change request, same control as the Adviser's (OFA-F-413) | ps2 | Open |
| O116 | Disabled Accept tip reads 'Waiting on: a; b.' as built (OFA-B-609); board follows build | ps | Open |
| O117 | Exceptions > Add to the master: Product suggestion list closes on blur | ps2 | Open |
| B190 | No OFA obligations and Next Reference Date reason dialogs open with the reason focused (ADVISOR-DASHBOARD-B-221) | advisor | Open |
| O118 | OFA Dashboard Overview Needs attention: labels Pending Renewals and Open requests, one line each (OFA-B-629; with O111) | ps2 | Open |
| O119 | Review the answers: Add an account to this month icon is a plus in a circle, like its neighbours (OFA-B-633) | ps2 | Open |
| B191 | Sidebar: Plugin0 reads Component Library (PLUGIN0-F-020) | shell | Open |
| O120 | OFA-F-415 | ps2 | Open |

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

## Shell (pointer: group G7: SHELL-F-237 Integration since 14:23 (affected))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | G7 | SHELL-F-237 | Later: plan item 37: one ID per user action carried everywhere; browser errors captured | Functional | 5 | shell / Integration since 14:23 (affected); Integration since 14:33: component for Shell.WebAPI and Shell.Hosting, affected elsewhere (~5 min); PMBook row with the code |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | SHELL-F-231 | Later: plan item 20: permission checks review; waits on ADVISOR-DASHBOARD-F-196 (plan item 4) | Functional | ?? | Raised 07-12 |
| | X | SHELL-F-238 | Later: PERF: plan item 37: slow procedures and deadlocks tracked, a log viewer; waits on SHELL-F-232 | Functional | ?? | Raised 07-12 |
| >> | X | PLUGIN0-F-021 | Later: Plugin0 API adopts the action ID (UseShellActionId and the shaw.action_id session key); after SHELL-F-237 | Functional | 1 | shell / Integration since 14:23 (affected); Integration since 14:33: component for Shell.WebAPI and Shell.Hosting, affected elsewhere (~5 min); PMBook row with the code |
| >> | X | SHELL-F-258 | Later: portfolio-services manifest lists the portfolio-services.jobs.alertsender switch (OFA-F-407) | Functional | 1 | shell / Integration since 14:23 (affected); Integration since 14:33: component for Shell.WebAPI and Shell.Hosting, affected elsewhere (~5 min); PMBook row with the code |

## Portfolio Services (pointer: group 6: OFA-B-615, OFA-B-617, OFA-F-409, OFA-F-407, OFA-B-627 building since 13:29)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 6 | OFA-B-615 | Later: record history shows raw event names for F-377's four signing trail rows | Functional | 1 | ps / building since 13:29; tier: affected; resumed 13:29 (hub) |
| >> | 6 | OFA-B-617 | Later: Outbox email preview card: fixed 40% of the content area, scrolls inside | Functional | 1 | ps / building since 13:29; tier: affected; resumed 13:29 (hub) |
| >> | 6 | OFA-F-409 | Later: re-issue a renewal notice with a corrected fee | Functional | ?? | ps / building since 13:29; tier: affected; resumed 13:29 (hub) |
| >> | 6 | OFA-F-407 | Later: Portfolio Services reports its alert signals (outbox waiting, failed uploads) on /health | Functional | 5 | ps / building since 13:29; tier: affected; resumed 13:29 (hub) |
| >> | 6 | OFA-B-627 | Later: Signature on a replaced (re-issued) notice is recorded silently; tell the OFA Team | Functional | 3 | ps / building since 13:29; tier: affected; resumed 13:29 (hub) |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | (UAT18 D2-04c) | Later: Luke (UAT 18 feedback): a Reference Date more than 365 days ahead, or within 3 months of today, should ask the person to confirm, wherever a Reference Date is entered (he marked it for further discussion). Proposed: one shared confirmation on every Reference Date entry (by hand, *Add to the master*, *Correct the Reference Date*), once Luke settles the two limits. Open question: are 365 days and 3 months the limits, and do they apply on the Adviser's side too; default: those limits, on the OFA Team's screens only | Functional | 3 |; rank MED |
| | X | OFA-F-319 | Later: Go-live load brings in each arrangement's pre-go-live Complii OFA periods (with REL-017 and REL-036); ambiguous: the source and how far back | Functional | 3 | On hold |
| | X | OFA-F-321 | Later: The tool records an OFA period for each of its own renewals (new Source value, migration); ambiguous: which event, the span, who 'accepted by' is, No OFA and terminations | Functional | 3 | On hold; after F-319; the ambiguities go to Muhammed at build |

## Portfolio Services 2 (pointer: group 10: OFA-B-621, OFA-B-623, OFA-B-625, OFA-F-415, OFA-B-629, OFA-B-631, OFA-B-633, OFA-B-635, OFA-B-637, OFA-B-639 building since 14:11)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 10 | OFA-B-621 | Later: Add to the master and Add by hand follow the O105 board (no Payment frequency for ACTIVE; Master status first) | Functional | 2 | ps2 / building since 14:11; group 10 build since 14:52, 2 waves; PMBook row with the code |
| >> | 10 | OFA-B-623 | Later: Compare dialog words Tool / Master / Confirm as the O106 board (after O112) | Functional | 1 | ps2 / building since 14:11; group 10 build since 14:52, 2 waves; PMBook row with the code |
| >> | 10 | OFA-B-625 | Later: test-register reset fails on FK_NoteAttachment_Note | Functional | 1 | ps2 / building since 14:11; group 10 build since 14:52, 2 waves; PMBook row with the code |
| >> | 10 | OFA-F-415 | Later: Weekly reports: State Managers in To, Compliance in Cc | Functional | 2 | ps2 / building since 14:11; group 10 build since 14:52, 2 waves; PMBook row with the code |
| >> | 10 | OFA-B-629 | Later: Overview Needs attention labels: Pending Renewals, Open requests (one line each) | Functional | 1 | ps2 / building since 14:11; group 10 build since 14:52, 2 waves; PMBook row with the code |
| >> | 10 | OFA-B-631 | Later: Test data: accepted October rows S20185, S20278 get full answers, forecast and signatories | Functional | 1 | ps2 / building since 14:11; group 10 build since 14:52, 2 waves; PMBook row with the code |
| >> | 10 | OFA-B-633 | Later: Add an account to this month icon: plus in a circle (add_circle_outline) | Functional | 1 | ps2 / building since 14:11; group 10 build since 14:52, 2 waves; PMBook row with the code |
| >> | 10 | OFA-B-635 | Later: OFA Team Renewal tracker still shows a terminated notice (OFA-F-375 gap) | Functional | 1 | ps2 / building since 14:11; group 10 build since 14:52, 2 waves; PMBook row with the code |
| >> | 10 | OFA-B-637 | Later: Test-register put-back after runbook flow 12 leaves a ClientClosure, History events and a queued email | Functional | 1 | ps2 / building since 14:11; group 10 build since 14:52, 2 waves; PMBook row with the code |
| >> | 10 | OFA-B-639 | Later: Month-cycle runbook: S9973003 no longer in the Adviser review's With us list (quarantine step fails) | Functional | 1 | ps2 / building since 14:11; group 10 build since 14:52, 2 waves; PMBook row with the code |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | OFA-F-361 | Later: PERF: plan item 26: rerun the load tests on UAT 20 and publish the results to the status page; a gap over OFA-F-062 | Functional | 2 | Raised 07-12 by ps for ps2 |
| | X | OFA-B-497 | Later: PERF: the month-wide lock held through the issue; the 0315 fix was dropped (slower, more reads, untested lock order; ruling 05-12 05:29) | Functional | 1 | On hold, with speed round 2 |
| | X | OFA-B-525 | Later: PERF: Questionnaire_Read (highest definition, 0295): OPTION (RECOMPILE) on the statement that reuses a 13-code plan for one code; keep only if the one-code and 13-code reads both improve or hold | Functional | 2 | Parked for a cached-plan measurement; on hold, with speed round 2 |
| | X | OFA-F-308 | Later: the O70 Board Parity Check (1440px) and the @review-O70 scenario, then Done | Functional | 3 | Waits on Muhammed's O70 parity go |
| | X | OFA-F-417 | Later: Portfolio Services API adopts the action ID (UseShellActionId and the shaw.action_id session key beside the OFA-ADR-004 keys); after SHELL-F-237 | Functional | 1 | waits on SHELL-F-237; PMBook row with the code |

## Advisor (pointer: group B2: SHELL-B-286, SHELL-B-287 built, waiting merge ea445ddd2; next: group B3)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| held | B2 | ADVISOR-DASHBOARD-F-201 | Later: questionnaire table: always-on editors for Forecast ASF, Email (not the OFA inbox case), Payment Frequency and Next Reference Date, behind a feature switch, on in Development only; trial: Muhammed decides after seeing it; no design row until scheduled | Functional | ?? | advisor / in review since 13:52; Muhammed's recheck (freeze and date height fixed, 4c173e443); off main until he signs off |
| >> | B2 | SHELL-B-286 | Later: table-tools: opening a date picker or select in a fitted table triggers a full refit (800 ms freeze); overlay-moved nodes are passing chrome | Functional | 1 | advisor / built, waiting merge ea445ddd2; own commit on advisor's branch; waits on Muhammed's F-201 recheck |
| >> | B2 | SHELL-B-287 | Later: table-tools: heading measure forces a full layout per column (~1 s per refit); batch it | Functional | 1 | advisor / built, waiting merge 9d88be5bf; own commit after ea445ddd2; waits on Muhammed's F-201 recheck |
| ready | B3 | ADVISOR-DASHBOARD-F-198 | Later: plan item 5: a Show all page size on every paged Adviser table, capped near 200 rows, "200 of N" at the cap; tested at 200, 400 and 1,000 rows. Ambiguous for Muhammed: label "All" or "200". Replaces the wishlist ask | Functional | 5 | advisor / ready, group B3 (hub 08-12); tier: affected |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | ADVISOR-DASHBOARD-F-196 | Later: plan item 4: Adviser transfers: what the new Adviser sees of an account moved to them. Ambiguous, for Karl or Nick: all history or from the transfer; does the old Adviser lose access at once; the old Adviser's notes, documents and messages; who reports and totals stay with; is the transfer recorded. Plan item 20 depends on it | Functional | ?? | Raised 07-12; waits on Karl or Nick, then Muhammed's priority |
| | X | ADVISOR-DASHBOARD-F-205 | Later: Advisor API adopts the action ID (UseShellActionId and the shaw.action_id session key); after SHELL-F-237 | Functional | 1 | waits on SHELL-F-237; PMBook row with the code |

## Compliance (pointer: group B/D: SHELL-F-246, COMPLIANCE-DASHBOARD-F-067, SHELL-F-253, COMPLIANCE-DASHBOARD-F-066, COMPLIANCE-DASHBOARD-F-063 Integration since 14:19 (affected))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | B | SHELL-F-246 | UAT 21: runbook flow 2, OFA Team flows | Functional | 8 | compliance / Integration since 14:19 (affected); main merged in (1229dbee1); live re-check on the stack slot since 15:46 (~15 min), then re-send |
| >> | B | COMPLIANCE-DASHBOARD-F-067 | Later: sample Renewal notice v5 docx for runbook step 12.14; held | Functional | 1 | compliance / Integration since 14:19 (affected); main merged in (1229dbee1); live re-check on the stack slot since 15:46 (~15 min), then re-send |
| >> | B | SHELL-F-253 | Later: table-tools: a choice made in the last second before reload or tab close is saved (flush on page hide); follow-up to SHELL-F-241 | Functional | 1 | compliance / Integration since 14:19 (affected); main merged in (1229dbee1); live re-check on the stack slot since 15:46 (~15 min), then re-send |
| >> | D | COMPLIANCE-DASHBOARD-F-066 | Later: Raised by the hub 2026-12-07; PMBook row with the code | Functional | 2 | compliance / go given (hub 08-12); tier: affected |
| >> | D | COMPLIANCE-DASHBOARD-F-063 | Later: the audit review screen: search and export the audit log | Functional | 3 | compliance / go given (hub 08-12); tier: affected |
| | 4 | ADVISOR-DASHBOARD-B-219 | Later: ofa-questionnaire.feature: 29 scenarios fail on the shell target because a fresh stack opens the December 2026 cycle and they expect October's rows (date-bound); pin them to the test clock or their cycle | Functional | 2 | compliance / group 4 (hub 07-12); PMBook row with the code |
| | B | COMPLIANCE-DASHBOARD-B-194 | Later: Business-test Renewal notice v5.docx fails the real field check (8 fields outside a table row); rebuild from the business's Renewal notice | Functional | 1 | raised; PMBook row with the code |
| | B | COMPLIANCE-DASHBOARD-B-195 | Later: Pending test expectation lacks the Terminated filter added by 0327 (red on main) | Functional | 1 | PMBook row with the code |
| | D | COMPLIANCE-DASHBOARD-B-196 | Later: Act As refuses TESTDATA seats locally (no directory copy fallback) | Functional | 1 | compliance / PMBook row with the code |
| | D | COMPLIANCE-DASHBOARD-B-197 | Later: Sidebar tour: a table cell reads Could not be read | Functional | 1 | compliance / PMBook row with the code |
| | E | COMPLIANCE-DASHBOARD-B-198 | Later: Show a re-issued renewal's replaced notice as Replaced, not a second Closed notice (after OFA-B-627) | Functional | 1 | PMBook row with the code |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | REL-032 (time-travel flows) | Later: UAT runbook: end-to-end critical-path journeys run on a local stack with the test clock, one per branch; flow list to the hub first, then written | Docs | 5 | On hold; waits on Muhammed's A/B |
| | X | COMPLIANCE-DASHBOARD-F-069 | Later: Compliance API adopts the action ID (UseShellActionId and the shaw.action_id session key); after SHELL-F-237 | Functional | 1 | waits on SHELL-F-237; PMBook row with the code |
