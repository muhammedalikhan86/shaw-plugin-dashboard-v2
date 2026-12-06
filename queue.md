# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.


**Backlog** (Muhammed 07-12): each worker section ends with a `### Backlog (unscheduled)` table holding its Grp X rows (waiting, Later, Wishlist, unagreed). The table above it holds only scheduled work (>>, ready, numbered groups). When a backlog row is scheduled, move it up into the main table with a group number; when a new item is raised unscheduled, it goes straight into the backlog table. The checker reads both tables as the worker's queue.
Updated: 2026-12-07 10:49

## Hub

**UAT 20 is on (2026-12-07 09:04, Muhammed):** the built work merges and the workers build UAT 20. Speed round 2, telemetry, the production pilot and the parity findings stay on hold. The UAT 18 feedback rows wait on Muhammed's read.

Stacks: none running. Workers start their own, at most 3 at once, once the hold lifts.

0. UAT 19 stabilisation: the handover to Luke; watch the test site; UAT 19 feedback goes to the shell worker's list first, ranked, then Muhammed decides.
1. UAT 18 feedback (OFA Tool UAT Feedback 04.12.26 and 06.12.26): 26 points; 16 already covered (fixed in UAT 18 or 19, or an existing item); the other 15 are rows tagged (UAT18 ...) in the Portfolio Services (14) and Compliance (1) tables, each with what Luke pointed out and the proposed fix or open question; waiting on Muhammed's read. Full analysis: C:/Users/MUHAMM~1.KHA/AppData/Local/Temp/claude/s/238098804589/scratchpad/uat18-feedback-analysis.md
2. UAT 20 merges (go 09:04), in this order: ps2 merged (a121e3306; 0306 adds dbo.Notice columns Compliance may read), then ps re-merges main (its 0310 must keep 0302's RootEntryId write in usp_Cycle_MonthEnd) and sends a new sha (full run after), shell brings in OFA-F-335 now (Muhammed 07-12), with ps absorbing it when it re-merges main; then advisor's T96 stack run.
3. UAT 20 plan, wave A only plus Luke's HIGH items (Muhammed 07-12); Monday check-first pages (items 17, 18, 35, 40) being written to docs/hub/2026-12-07-monday-check-first.md. Raising (Muhammed's "UAT 20 Consolidated Plan.docx" on his Desktop, items 1-41): being raised as PMBook rows, nothing built; then Muhammed prioritises. shell: 1, 3, 9, 10, 11+33, 18, 20, 22, 25, 30, 36, 37, 38, 40; ps: 2, 6, 7, 8, 12+13+34, 16, 17, 26, 35; advisor: 4, 5; compliance: 21+39, 23; hub (REL rows in docs/leftovers.md): 14, 15, 19, 24, 27, 28, 29, 31, 32; 41 (Kanban for the hub skill) goes to the Claude Improvements session.
4. Parked for the weekly limit (07-12): ps 0af1553b4, ps2 42c0a1b74 (merged), advisor 82d3f7454, compliance 02ca54769, nothing half-done. Running again (Muhammed 07-12): shell (wave A on main, holding for its next item), compliance (SHELL-F-228's switch fixes), advisor (SHELL-F-226). Resume order for the rest: ps re-merges main and re-sends group 1 (with the OFA-F-355 resize to 5), ps2 G2, then advisor T96.
5. Sync fees on UAT (Muhammed 07-12): SQL refuses the test site's request to start the GridPay job, nothing changes; left as it is. Test Sync fees on production once it is deployed (go-live check).

### On hold

1. Speed round 2: the slow reads left from the 03-12 UAT re-run (p95 5.0 s); target every query under 1 s at the peak; numbers in docs/hub/speed-log.md.
2. Telemetry collector (Muhammed, 02-12): plan in `docs/stash/telemetry/2026-12-02-telemetry-plan.md`; triage with Muhammed first.
3. Production pilot (Luke, 02-12) = the first go-live (REL-016, REL-017, REL-018, REL-035); needs OFA-F-297's adviser select modal (built, merges after the load test); Luke names the advisers.
4. Parity findings of 03-12 (all five components): each owning worker runs Findings Intake.

### Waiting on others

1. Lachlan: how to tell `OFACON` from `OFAREN` (Complii into DART group).

## Release plan

**UAT 19** (released 07-12 08:31; shell, Portfolio Services, Advisor Dashboard, Compliance Dashboard, web and API each): see docs/releases.md.

**UAT 20** (next)
0. On main: SHELL-B-270 the Refresh test data button reads white on the top bar (09f32d134); OFA-F-343 the test-site seed's OFA Team quarantines carry their own month's date (8c35be96e, migration 0317); COMPLIANCE-DASHBOARD-B-189 the Closed months read does about an eighth of the work (385277507); ps2 group 1 (a121e3306): design round 04-12 test fits and screen-title tweaks (the tracker drops "Filed in DART"), OFA-F-337 Last fee charged column on All OFA Arrangements, hidden by default, PS SQL sweep 3b waves 2 and 3 (OFA-B-469, B-473, B-485, B-487, B-489, B-491, B-499, B-501, B-503, B-505); shell wave A (875aebe89): SHELL-F-227 test tools out of production, SHELL-F-228 feature switch audit, SHELL-F-229 pilot access test, SHELL-F-230 Shaw Central tagging.; OFA-F-335 Waiting rows: bulk move to cull or quarantine (d34bd8403); OFA-B-585 email tables with every outline (0ca2d88cc)
1. Still to merge: ps 6829a87ab: OFA-B-551 Issuance shows the Adviser for entries added after the build; ADVISOR-DASHBOARD-F-197 editable salutation; OFA-B-557 wording Preview open to everyone who can load a version; COMPLIANCE-DASHBOARD-B-188 a loaded wording with a per-item field outside a table row is refused at load; OFA-B-561 a carried quarantine entry keeps its reason note; OFA-F-341 No OFA answer moves to the cull list with master status Terminated (date + evidence file) or No OFA.
5. Synced and on main (fff2b9ab1): the 2026-12-07 designer round (13 rows: B184, M91, M92, T98, T99, T100, O71, O97, O98-O102); open for Muhammed: T99 chip colours, Sync fees buttons.
6. UAT 20, Luke's HIGH feedback items (Muhammed 07-12): (UAT18 D2-01) termination voids the open signing request and drops off the tracker and Pending lists, (UAT18 D2-02) cancel or correct and resend a signing request (both ps2); (UAT18 D2-04a) Add by hand asks only what the master status needs, (UAT18 D1-01b) Review the answers did nothing (both advisor); (UAT18 D2-09) needs Luke's and Muhammed's design agreement first. The MED and LOW items wait until after UAT 20; added (Muhammed 07-12): (UAT18 D2-09) Download to print and sign fails on the first click, (UAT18 D2-06) Exceptions select-all, (UAT18 D2-05) Waiting to be let in carries test data from the UAT 20 deploy, (UAT18 D2-08) an Exceptions account whose Adviser can be acted as, with an Initial OFA request sent (same data update). (UAT18 D2-03) the Initial OFA request emails the Adviser a link to the site, per environment.
7. UAT 20 wave A from Muhammed's plan (07-12, wave A only): OFA-F-355 email wall, OFA-F-353 Outbox screen enhanced (ps); OFA-F-359 read-only stored procedure scanner, OFA-F-351 test date everywhere (ps2); SHELL-F-226 make commands kept current (built by advisor). The plan's other items are raised and wait until after UAT 20.
8. UAT 20, shell wave A's HIGH bug: SHELL-B-271 a failed Act As lookup runs the request as the real caller (all four APIs); next for shell on Muhammed's go.
9. UAT 20, Luke (UAT 18 D1-02b): COMPLIANCE-DASHBOARD-B-191 "Fees as at" shows the last GridPay load (compliance, with the same fix for the Adviser Dashboard).
10. UAT 20, shell group (Muhammed 07-12): SHELL-B-272 live server environment pinned, SHELL-B-273 uat-refresh refuses live targets, SHELL-B-274 test host guard, SHELL-B-275 remaining guard tests, SHELL-B-276 directory fallbacks, OFA-B-563 the load-test route and seed-instant parameters kept off Production.


## Designer rows (out with the designer)

Next round (not yet sent):
1. O103: OFA-F-353 Outbox: the selected email opens in a bottom section with To and CC editable; bulk To/CC change.
2. B185: B184's test clock board uses the build's three lines word for word (raised by advisor at the 2026-12-07 sync).
3. O104 (to raise with OFA-F-355): the send confirmation box and the grace-period countdown with Cancel.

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
| | X | REL-038 | Later: plan item 14: production dry run on UAT (or UAT2): production data loaded behind UAT's safeguards, the first real master spreadsheet load; access limited, a wipe date agreed, the email wall holds | Functional | ?? | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | REL-039 | Later: plan item 15: during the dry run, portal figures checked against the source system for 3 to 5 production accounts | Functional | ?? | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | REL-040 | Later: plan item 19: backups: one restore test; the SQL Agent jobs scripted for DB2 | Functional | ?? | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | REL-041 | Later: plan item 24: security review and secrets, starting with database credentials. Ambiguous: after go-live or sooner | Functional | ?? | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | REL-042 | Later: plan item 27: how closely UAT matches production | Functional | ?? | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | REL-043 | Later: plan item 28: a UAT2 environment closer to production, no test tools, safeguards kept. Ambiguous: how it fits the path to production (Monday review) | Functional | ?? | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | REL-044 | Later: plan item 29: new test runbooks from UAT 19 and UAT 20; Muhammed runs them first, then the testers (builds on REL-032) | Functional | ?? | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | REL-045 | Later: plan item 31: bug capture from the testers' Teams chat through a read-only Microsoft 365 connector. Ambiguous: adopt it or not (Monday review) | Functional | ?? | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | REL-046 | Later: plan item 32: UAT exit criteria: all UAT 20 test cases pass, no open critical or high bugs, a sign-off period with Nick's and Luke's sign-off. Ambiguous: the period's length | Functional | 0 | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | REL-047 | Later: Pathway to Production section on the hub status page: every open critical, high and medium item blocking the production release, plus the go-live activities, each with owner and status (replaces SHELL-F-240). Ambiguous: how each PMBook marks critical, high and medium | Functional | ?? | Raised 07-12; hub-owned; severity source first |
| | X | REL-048 | Later: go-live check: Sync fees tested on production once deployed (UAT refuses the job, OFA-F-323) | Functional | 1 | Raised 07-12; after REL-016; Muhammed |
| | X | REL-024 | HK: Handover: training, user documents, sign-off | Functional | ?? | Unsized |
| | X | REL-034 | HK: Remove the unused database attachment store (PS, Adviser, Compliance APIs; OFA-F-032 retired) | Functional | ?? | After go-live |

## Shell (pointer: building SHELL-B-272 to B-276 plus OFA-B-563 as one group (Muhammed 07-12); next SHELL-B-271 (HIGH) on Muhammed's go)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | SHELL-B-272 | UAT 20: the live server is Production only because nothing sets ASPNETCORE_ENVIRONMENT; no shipped web.config names it | Functional | 1 | Shell group (Muhammed 07-12): B-272 to B-276 in one run |
| >> | 1 | SHELL-B-273 | UAT 20: scripts/uat/uat-refresh.ps1 accepts live targets (-ApiFolder, -ConfigurationUrl, -ShellApiUrl) | Functional | 1 | Shell group (Muhammed 07-12): B-272 to B-276 in one run |
| >> | 1 | SHELL-B-274 | UAT 20: business tests and the shell's e2e have no host guard; BT_BASE_URL and BASE_URL may name the live site | Functional | 1 | Shell group (Muhammed 07-12): B-272 to B-276 in one run |
| >> | 1 | SHELL-B-275 | UAT 20: guard tests still missing after SHELL-F-227 (Compliance OpenAPI on Production, the shell's demo build left out, PS signing stub on Production) | Functional | 1 | Shell group (Muhammed 07-12): B-272 to B-276 in one run |
| >> | 1 | SHELL-B-276 | UAT 20: two directory fallbacks found by SHELL-F-230's fail-closed review (defence in depth) | Functional | 1 | Shell group (Muhammed 07-12): B-272 to B-276 in one run |
| >> | 1 | OFA-B-563 | UAT 20: two test tools reach the live database or site: the load-test route is mapped in Production; the seed-instant parameters have no guard test | Functional | 1 | Shell group (Muhammed 07-12): folded in with SHELL-B-272 to B-276 |
| ready | 3 | SHELL-B-271 | UAT 20: when the Act As lookup fails, the request runs as the real caller, in all four APIs (Shell, Portfolio Services, Compliance, Adviser Dashboard) | Functional | 2 | ready, HIGH; next for shell |
| >> | 2 | SHELL-F-226 | UAT 20: plan item 3: make commands kept current (test-site refresh, UAT release, every target matching its script), each with the exact hand-run command beside it; no team walk-through (Muhammed 07-12) | Functional | 3 | advisor builds it now (Muhammed 07-12) |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | SHELL-F-224 | Later: plan item 1: table-tools: reorder columns by dragging their headings | Functional | 5 | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | SHELL-F-225 | Later: plan item 1: table-tools: choose frozen columns by dragging into or out of the frozen area | Functional | 3 | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | SHELL-F-231 | Later: plan item 20: permission checks review; waits on ADVISOR-DASHBOARD-F-196 (plan item 4) | Functional | ?? | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | SHELL-F-232 | Later: plan item 22: decision and ADR: where logs live | Functional | 1 | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | SHELL-F-233 | Later: plan items 25 + 36: one health check per API that PRTG polls and the developer page reads | Functional | 3 | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | SHELL-F-234 | Later: plan item 25: business alerts, a daily summary email and a support guide | Functional | 5 | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | SHELL-F-235 | Later: plan item 30: test runbooks run automatically in Playwright; depends on REL-044 | Functional | 5 | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | SHELL-F-236 | Later: plan item 36: developer landing page; design row B186 first | Functional | ?? | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | SHELL-F-237 | Later: plan item 37: one ID per user action carried everywhere; browser errors captured | Functional | 5 | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | SHELL-F-238 | Later: plan item 37: slow procedures and deadlocks tracked, a log viewer; waits on SHELL-F-232 | Functional | ?? | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | SHELL-F-239 | Later: plan item 38: change alerts: feature switch, pilot group, email wall, Send all | Functional | 3 | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |

## Portfolio Services (pointer: parked 07-12 (weekly limit); on resume: re-merge main, re-send group 1 with the OFA-F-355 resize to 5)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| ready | 1 | OFA-B-551 | UAT 20: Issuance names the Adviser for entries added after the build (quarantine carried by month end, Add an account, late accounts): S19602, S20278 | Functional | ?? | Ready 6829a87ab; go 09:04: ps2 merged, re-merge main (0310 keeps 0302's RootEntryId write in usp_Cycle_MonthEnd) and re-send; full run after |
| ready | 1 | ADVISOR-DASHBOARD-F-197 | UAT 20: Adviser questionnaire: the adviser can edit the salutation; it starts from the joint greeting (T44) and is kept per S-Account for later notices; Advisor Dashboard code, built by ps; migration 0299; design row T100 | Functional | ?? | Ready 6829a87ab |
| ready | 1 | COMPLIANCE-DASHBOARD-B-188 | UAT 20: a loaded wording with a per-item field outside a table row is refused at load, naming the field and the words around it (was OFA-B-559; Compliance code, built by ps) | Functional | 2 | Ready 6829a87ab |
| ready | 1 | OFA-B-557 | UAT 20: Compliance › Wording › Load a new approved version: Preview open to everyone the Wording page lets in (read-only, SAMPLE data) | Functional | 1 | Ready 6829a87ab |
| ready | 1 | OFA-B-561 | UAT 20: a quarantined entry carried into the next month keeps its reason note on the Closed months list | Functional | ?? | Ready 6829a87ab (migration 0310) |
| ready | 1 | OFA-F-341 | UAT 20: Adviser review: when the adviser answers No OFA, the OFA Team's move to the cull list also sets the master status: Terminated (date and a required evidence file) or No OFA; design row O102 | Functional | ?? | Ready 6829a87ab (migration 0311) |
| ready | 2 | OFA-F-353 | UAT 20: plan items 13 + 34, rewritten by Muhammed 07-12: the Outbox screen enhanced: filters (type, status, recipient, date); bulk approve and bulk Don't send; the selected email opens in a bottom section where To and CC can be changed; bulk change of To and CC; never sent twice; Send all shows how many and to whom; every approval and To/CC change logged. No redirect, no allow-lists (plan item 12 dropped): the hold plus this control is the safeguard | Functional | 8 | UAT 20 wave A; PMBook row rewritten (a65016057); bulk approve and Don't send already exist (OFA-F-173); design row O103 for the bottom section, built functionally meanwhile; starts after ps's group 1 merges |
| ready | 2 | OFA-F-355 | UAT 20: plan item 35: email wall, cut down by Muhammed (07-12): a confirmation box before a send, then a grace period (5 to 15 minutes) with Cancel before anything goes out. Not built: type SEND, alerts, holding the long-overdue, batches, roles; the Outbox (OFA-F-353) gives the fine control; ps rescopes and resizes the PMBook row to 5 | Functional | 8 | UAT 20 wave A (Muhammed 07-12); starts after this worker's earlier groups merge |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | OFA-F-345 | Later: plan item 2: master spreadsheet upload tests: first upload, the same file again, a changed file, failures; a gap over OFA-F-011, F-293 and F-297. Ambiguous: what makes an account unique; can a re-upload update a row | Functional | 5 | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | OFA-F-347 | Later: plan item 6: a fake, redacted UAT master spreadsheet made by script from the UAT accounts, in 4 versions (baseline, same, changed, bad rows) | Functional | 3 | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | OFA-F-349 | Later: plan item 7: reset modes on UAT only: reset to empty then load a snapshot spreadsheet, and reset to December; a gap over OFA-F-326. Ambiguous: which snapshots; does Reset to December replace OFA-F-326's seed | Functional | 8 | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | (UAT18 D2-04c) | Later: Luke (UAT 18 feedback): a Reference Date more than 365 days ahead, or within 3 months of today, should ask the person to confirm, wherever a Reference Date is entered (he marked it for further discussion). Proposed: one shared confirmation on every Reference Date entry (by hand, *Add to the master*, *Correct the Reference Date*), once Luke settles the two limits. Open question: are 365 days and 3 months the limits, and do they apply on the Adviser's side too; default: those limits, on the OFA Team's screens only | Functional | 3 | After UAT 20 (Muhammed 07-12: HIGH only now); rank MED |
| | X | (UAT18 D2-04b) | Later: Luke (UAT 18 feedback): *Add an arrangement by hand* needs an "Other" platform for one not on file, and the OFA Team should be able to add, remove or change the platform list. Proposed: an "Other" choice with a typed platform name, and a platform list kept on the Settings page. Unchecked: whether the tool already accepts a typed platform not on the list | Functional | 5 | After UAT 20 (Muhammed 07-12: HIGH only now); rank MED |
| | X | (UAT18 D2-07) | Later: Luke (UAT 18 feedback): the Exceptions row menu has both *Add the arrangement* and *Add to the master*, which seem to do the same thing. They differ: *Add the arrangement* lets a paper-signed SOA found at the check straight in, with no status or dates; *Add to the master* sets the master status and, for Active, the dates. Open question: drop *Add the arrangement*, or rename it; default: rename it "Add the arrangement from the paper SOA" | Cosmetic | 1 | After UAT 20 (Muhammed 07-12: HIGH only now); rank LOW |
| | X | (UAT18 D2-10) | Later: Luke (UAT 18 feedback): sending an Initial OFA for electronic signing showed an error, so he couldn't test it. Proposed: no change, e-signing is switched off on the test site by ruling, so no signing request can be sent there; confirm with Luke. If the error doesn't say so, it should read "Electronic signing is off on the test site." | Cosmetic | 1 | After UAT 20 (Muhammed 07-12: HIGH only now); rank LOW |
| | X | (UAT18 D2-04d) | Later: Luke (UAT 18 feedback): Product on *Add an arrangement by hand* should be typed, not picked, so a product can be pasted in. Proposed: no change, the field already takes typed or pasted text and only suggests products; confirm with Luke, and check the tool saves a product not on the list | Functional | 1 | After UAT 20 (Muhammed 07-12: HIGH only now); rank LOW |
| | X | OFA-F-319 | Later: Go-live load brings in each arrangement's pre-go-live Complii OFA periods (with REL-017 and REL-036); ambiguous: the source and how far back | Functional | 3 | On hold |
| | X | OFA-F-321 | Later: The tool records an OFA period for each of its own renewals (new Source value, migration); ambiguous: which event, the span, who 'accepted by' is, No OFA and terminations | Functional | 3 | On hold; after F-319; the ambiguities go to Muhammed at build |

## Advisor (pointer: building SHELL-F-226 (make commands) on its branch (Muhammed 07-12); then T96 after the merges, then group 2)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| ready | 1 | (job) | UAT 20: the T96 row test (Preview document by its accessible name, ADVISOR-DASHBOARD-F-195) is @skip until a stack run; run it on a stack from main and switch it on | Docs | 0 | Go 09:04: starts after the UAT 20 merges |
| ready | 2 | (UAT18 D2-04a) | UAT 20: Luke: *Add an arrangement by hand* asks a Terminated (or No OFA) arrangement for a Reference Date and an Initial OFA commencement date it doesn't have. Proposed: ask the master status first, then only what it needs: Active, the Reference Date and commencement date; No OFA, neither; Terminated, the termination date only. This is the rule already ruled for *Add to the master* (OFA-F-327). Confirmed in the screen: both dates are required whatever the status | Functional | 3 | UAT 20 (Muhammed 07-12: HIGH items now); built by advisor; PMBook row with the code; size at intake |
| ready | 2 | (UAT18 D1-01b) | UAT 20: Luke: *Review the answers* on an issued month's row did nothing when clicked. Open question: which tab and which S-Account; default: re-test on UAT 19 and raise a bug if it repeats. Likely cause, from the code: the button quietly does nothing when the month's answers hold none for that row | Functional | 2 | UAT 20 (Muhammed 07-12: HIGH items now); built by advisor; PMBook row with the code; size at intake |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | ADVISOR-DASHBOARD-F-196 | Later: plan item 4: Adviser transfers: what the new Adviser sees of an account moved to them. Ambiguous, for Karl or Nick: all history or from the transfer; does the old Adviser lose access at once; the old Adviser's notes, documents and messages; who reports and totals stay with; is the transfer recorded. Plan item 20 depends on it | Functional | ?? | Raised 07-12; waits on Karl or Nick, then Muhammed's priority |
| | X | ADVISOR-DASHBOARD-F-198 | Later: plan item 5: a Show all page size on every paged Adviser table, capped near 200 rows, "200 of N" at the cap; tested at 200, 400 and 1,000 rows. Ambiguous for Muhammed: label "All" or "200". Replaces the wishlist ask | Functional | 5 | Raised 07-12; after UAT 20 (Muhammed 07-12: wave A only) |

## Portfolio Services 2 (pointer: parked 07-12 (weekly limit); on resume: G2, OFA-F-351 then OFA-F-359)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 2 | OFA-F-351 | UAT 20: plan item 8: the test date everywhere, stored procedures included, through one database "now"; audit keeps the real time; a gap over OFA-F-002 and SHELL-F-222. Ambiguous: does UAT get the time setter | Functional | ?? | UAT 20 wave A (Muhammed 07-12); built by ps2, first in its group 2 (Muhammed 07-12: important for testing), then OFA-F-359; in progress |
| ready | 2 | OFA-F-359 | UAT 20: plan item 17: an automated check that scans the stored procedures for writes to other databases (Shaw Central, the warehouse stay read-only) | Functional | 3 | UAT 20 wave A (Muhammed 07-12), built by ps2; after OFA-F-351 |
| ready | 3 | (UAT18 D2-01) | UAT 20: Luke: terminating an OFA leaves its signing request open, so the Adviser and client keep getting follow-ups, and the account stays on the Renewal tracker and the Pending and Expired lists. Proposed: a termination voids the open signing request and records it in History; a terminated arrangement drops off the Renewal tracker (Adviser Dashboard) and Signing and expiry's Pending (Compliance Dashboard). Checked: today a request is cancelled only at its close date, on a resend or on a paper copy; the tracker and Pending half is unchecked. The void half can't be tested on the test site while e-signing is off there | Functional | 5 | UAT 20 (Muhammed 07-12: HIGH items now); built by ps2; PMBook row with the code; size at intake |
| ready | 3 | (UAT18 D2-02) | UAT 20: Luke: the OFA Team can't cancel a signing request, or send it again with corrected details (say a different fee), without terminating the OFA. Proposed: *Cancel the request* (voids it, recorded in History) and *Correct and send again* (re-made with the corrected details, replacing the old one). Today only a resend to another email address exists. Open question: which documents does it cover; default: renewal notices and Initial OFAs both. Can't be tested on the test site while e-signing is off | Functional | 8 | UAT 20 (Muhammed 07-12: HIGH items now); built by ps2; PMBook row with the code; size at intake |
| ready | 3 | (UAT18 D2-09) | UAT 20: Luke: *Download to print and sign* on Separate Initial OFAs did nothing the first time and worked the second time. He also asks: (1) the Fixed/Estimate question should be the Adviser's, not the OFA Team's; (2) the tool should know whether the Adviser nominated a Reference Date; (3) the Adviser shouldn't be forced to give one, and the Initial OFA should carry the date wording only when one is given. Open question: when did it fail, so the test site's log can be read; default: re-test on UAT 19 and ask Luke to note the time of the next failure. Asks (1) to (3) need Luke and Muhammed to agree the design before sizing | Functional | ?? | UAT 20 (Muhammed 07-12): the first-click failure fixed now; asks (1) to (3) wait for Muhammed and Luke to agree the design |
| ready | 3 | (UAT18 D2-06) | UAT 20: Luke (UAT 18 feedback): the Exceptions report has no *Select all*. Proposed: a select-all tick box in the table's header that ticks only the rows the current filter shows, as the Anniversary List's does. Confirmed: the header has no tick box today | Functional | 2 | UAT 20 (Muhammed 07-12) |
| ready | 3 | (UAT18 D2-05) | UAT 20: Luke (UAT 18 feedback): Initial OFAs' *Waiting to be let in* is empty on the test site, so it can't be tested. Proposed: the test site's day-one data puts a few accounts in *Waiting to be let in* (no UAT 19 test-data item adds any) | Functional | 2 | UAT 20 (Muhammed 07-12): still empty on UAT 19; the UAT 20 deploy's day-one data must carry it |
| ready | 3 | (UAT18 D2-08) | UAT 20: Luke (UAT 18 feedback): none of the Exceptions report's accounts let the OFA Team see an Initial OFA request from the Adviser's side (Act As found no Adviser for them). Proposed: the test site's day-one data carries an Exceptions account whose Adviser a tester can act as, with an Initial OFA request already sent to that Adviser; do it with D2-05 | Functional | 2 | UAT 20 (Muhammed 07-12): with D2-05 in the UAT 20 deploy's day-one data update |
| ready | 3 | (UAT18 D2-03) | UAT 20: Luke (UAT 18 feedback): the Initial OFA request sends the Adviser an email with a plain link to the site, as the monthly questionnaire's emails do: the UAT site from UAT, the live site from Production. Today UAT's appsettings.UAT.json has no FollowUps:OfaDashboardLink, so UAT emails carry an empty link; set it to https://intranet.shawandpartners.com.au/ShawPortalUAT/plugin/advisor-dashboard (Muhammed 07-12) | Functional | 3 | Queued for ps2 group 3 |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | OFA-F-357 | Later: plan item 16: safe database scripts: versioned, safe to run twice, checked in review; on UAT run twice, run pending in order against a production schema copy, backup and transaction for data changes, compare schemas before go-live | Functional | 3 | Raised 07-12 by ps for ps2; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | OFA-F-361 | Later: plan item 26: rerun the load tests on UAT 20 and publish the results to the status page; a gap over OFA-F-062 | Functional | 2 | Raised 07-12 by ps for ps2; after UAT 20 (Muhammed 07-12: wave A only) |
| | X | OFA-B-497 | Later: the month-wide lock held through the issue; the 0315 fix was dropped (slower, more reads, untested lock order; ruling 05-12 05:29) | Functional | 1 | On hold, with speed round 2 |
| | X | OFA-B-525 | Later: Questionnaire_Read (highest definition, 0295): OPTION (RECOMPILE) on the statement that reuses a 13-code plan for one code; keep only if the one-code and 13-code reads both improve or hold | Functional | 2 | Parked for a cached-plan measurement; on hold, with speed round 2 |
| | X | OFA-F-308 | Later: the O70 Board Parity Check (1440px) and the @review-O70 scenario, then Done | Functional | 3 | Waits on Muhammed's O70 parity go |

## Compliance (pointer: building SHELL-F-228's 8 switch fixes in Portfolio Services and Adviser code (Muhammed 07-12): OFA-B-569 F-323, OFA-B-571 F-141, OFA-B-573 F-305 (reports first), OFA-B-575 F-265, OFA-B-577 F-269, OFA-B-579 F-285, OFA-B-581 F-306, ADVISOR-DASHBOARD-B-215 F-184; with COMPLIANCE-DASHBOARD-B-191, ADVISOR-DASHBOARD-B-216, OFA-B-583, OFA-B-587 (PS sources) and OFA-B-589 (data set dw_lastmodified) for Fees as at; then waits on Muhammed (the spreadsheet and reset group))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | COMPLIANCE-DASHBOARD-B-191 | UAT 20: Luke (UAT 18 D1-02b): "Fees as at" shows the last successful GridPay sync (scheduled or *Sync fees*) and stays put until the next one, not the daily 08:00 exceptions check; a Portfolio Services migration plus the label source | Functional | 2 | UAT 20 (Muhammed 07-12); folded into compliance's current group; PMBook row with the code |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | COMPLIANCE-DASHBOARD-F-061 | Later: plan items 21 + 39: audit log coverage and review: who viewed or changed client data, the real person and real time, add-only, searchable by compliance; spans every plugin and the shell. Ambiguous: where logs live (plan item 22), which actions are blocked when logging fails, retention (F-062) | Functional | ?? | Raised 07-12 (likely 8, to split); after UAT 20 (Muhammed 07-12: wave A only) |
| | X | COMPLIANCE-DASHBOARD-F-062 | Later: plan item 23 (UAT 20 plan): research: what Australian privacy law requires of us, including how long data is kept. Ambiguous: who at Shaw gives the authoritative answer; whether a Shaw retention policy already exists | Functional | 3 | Raised 07-12; waits on Muhammed's priority |
| | X | REL-032 (time-travel flows) | Later: UAT runbook: end-to-end critical-path journeys run on a local stack with the test clock, one per branch; flow list to the hub first, then written | Docs | 5 | On hold; waits on Muhammed's A/B |
