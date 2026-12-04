# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.

Updated: 2026-12-04 16:17

## Hub

Stacks: :4230 is Muhammed's (compliance serves it); workers start their own, at most 3 at once.

0. UAT 19 release: waits on advisor's group (ADVISOR-DASHBOARD-F-195 built; COMPLIANCE-DASHBOARD-B-187 building); OFA-F-339 (shell) joins if ready first. Then: full run after the merge (manifest's sixth OFA child, migration 0298), every stack down (ask Muhammed before stopping :4230), Muhammed pushes, release (shell, shell-api, portfolio-services, portfolio-services-api, advisor-dashboard, advisor-dashboard-api, compliance-dashboard, compliance-dashboard-api), test-site data refresh, test site update 17 with "What to re-test" (runbook steps) and "Test cases to try" (S-Accounts per case), record in docs/releases.md, remind Muhammed to send Luke the rebuilt runbooks (docs/uat-runbook/generated/*.docx). Right after: merge ps2's b7697e17d (design fits + OFA-F-337), then ps's 370f9d86e (OFA-B-551, after it re-merges and bumps), and give shell the go to re-apply OFA-F-335. Month-end and build-on-the-first jobs stay off until the OFA Team publishes December.
1. Speed round 2: the slow reads left from the 03-12 UAT re-run (p95 5.0 s; report dist/load-test/ofa-f-274/2026-12-03-rerun); target every query under 1 s at the peak; numbers in docs/hub/speed-log.md (add each run's timings). Sweep 3b wave 2 is building (Portfolio Services 2); wave 3 follows.
2. Telemetry collector (Muhammed, 02-12): traces of every flow with spans, stored in our own database, developer view in the portal; plan in `docs/stash/telemetry/2026-12-02-telemetry-plan.md`; triage with Muhammed first (viewer: own plugin or off the shelf), then overnight runs on Muhammed's account, Shell worker; not before the load-test re-run.
3. Production pilot (Luke, 02-12) = the first go-live (REL-016, REL-017 pilot load, REL-018, REL-035): chosen advisers plus Luke and the OFA Team, Exceptions check and basic functions; Adviser Dashboard on for pilot members; not waiting on the load test. Needs the pilot go-live load with the adviser select modal (OFA-F-297, built, merges after the load test). Luke names the advisers.
4. Parity findings of 03-12 (all five components): each owning worker runs Findings Intake after the UAT load test.

### Waiting on others

1. Lachlan: how to tell `OFACON` from `OFAREN` (Complii into DART group).

## Release plan

**UAT 18** (released 04-12 11:34; shell, landing page, Portfolio Services): see docs/releases.md.

**UAT 19** (next; parts: shell, shell API, Portfolio Services, Advisor Dashboard, Compliance Dashboard, web and API each)
1. On main: OFA-F-323 Sync fees on the Exceptions report; OFA-F-324 fee-off and adviser-ended terminations need a file; OFA-F-325 folded Overview cards show their figures; OFA-F-326 test-data refresh from the portal (SHELL-F-223 button); OFA-F-327 Add to the master takes Reference Date, payment frequency, initial OFA date; OFA-F-329 Anniversary List row actions and bulk move to cull; OFA-F-331 entered-answers counts; OFA-B-539 September seed advisers; OFA-B-547 a repeated issue closes quietly; OFA-B-553, ADVISOR-DASHBOARD-B-211, COMPLIANCE-DASHBOARD-B-185 a dialog's one required note takes focus.
2. On main: ADVISOR-DASHBOARD-F-193 fee-off files mandatory; F-194 Submit the ready ones; B-209 history counts; B-210 questionnaire names the missing detail; B-212 entity-type line points to Request a correction.
3. On main: COMPLIANCE-DASHBOARD-F-060 S110438 previews; B-184 History wording; B-186 Expired lists lapsed expiries only.
4. On main: OFA-F-333 the OFA Team closes an adviser's correction (migration 0298); OFA-F-328, OFA-F-330 new test-site cases (S9976001-023, S9976013 open correction); OFA-B-555 local notices on the real letterhead.
5. Still to merge: ADVISOR-DASHBOARD-F-195 My requests page; COMPLIANCE-DASHBOARD-B-187 answers dialog shows past ASF and forecast; OFA-F-339 quarantined accounts in the closed months' test data (if it lands first).

**UAT 20** (planned)
1. OFA-F-335 Waiting rows: bulk move to cull or quarantine (built, parked).
2. OFA-F-337 Last fee charged column on All OFA Arrangements, hidden by default (ready).
3. OFA-B-551 Issuance shows the Adviser for entries added after the build (ready).
4. ADVISOR-DASHBOARD-F-197 editable salutation, starting from the joint greeting (ps building).
5. Design round 04-12 test fits and screen-title tweaks; the tracker drops "Filed in DART" (ps2, ready b7697e17d).
6. PS SQL sweep 3b wave 2 (ps2).
7. OFA-F-341 No OFA answer: move to the cull list with master status Terminated (date + evidence file) or No OFA (shell, queued).
8. OFA-B-557 wording Preview open to everyone who can load a version (ps, queued).
9. OFA-B-559 a loaded wording with a per-item field outside a table row is refused at load, naming where (ps, queued).
10. OFA-B-561 a carried quarantine entry keeps its reason note (shell, queued).

**Wishlist** (no release): Adviser Dashboard "All" page size.

## Designer rows (not yet back)

Next prompt, being written 04-12, not yet sent: B184 (redraw B182's test clock on Shell-ActAs), O100 (redraw B166 "Add attachments *" and OFA-F-323's Sync fees; old copies in 9c29b17b2, 13c6f20e4, d3763efeb), M91, M92, O98, O99, O101, O102 (OFA-F-341 cull-with-status choice on a No OFA answer), T99, T100, the O71 Import dialog headings, and O97's Needs attention figure name.

## Go-live (Maintenance and Fixes, hub-owned)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | REL-012 | UAT: End sweep on main before go-live | Cosmetic | 3 | Every component's sweep fixes on main; D-04 (PS sweep list picks) waits on Muhammed |
| | 2 | REL-013 | PROD: Live settings filled in | Functional | 2 | PS values in (merged 02-12); the rest at the live release |
| | 3 | REL-030 | PROD: Approved test-site wordings replace the starters before the production build | Functional | 2 | Before REL-016; ps |
| | 3 | REL-016 | PROD: Live release with every safety switch thrown; the OFA pilot on with Luke only | Functional | 2 | After the load test; Muhammed deploys |
| | 3 | REL-022 | PROD: Check: live, the OFA tool reads the warehouse and PowerBI only through OFA procedures | Functional | 0 | At the live release |
| | 3 | REL-017 | PROD: Pilot load, only the pilot advisers' ticked accounts | Functional | 2 | After the live release; needs OFA-F-295 and F-297 |
| | 3 | REL-018 | PROD: Live checks, the read-only checklist | Functional | 3 | After the load |
| | 3 | REL-035 | PROD: Pilot start: advisers on the pilot, Adviser Dashboard on for them, mail held for Luke | Functional | 1 | After REL-018; Luke names the advisers |
| | 4 | REL-036 | PROD: Full go-live load (top-up) | Functional | 1 | After the pilot and W-11: stakeholder sign-off (Luke, pilot advisers, Compliance) |
| | 4 | REL-019 | PROD: Go-live switch-on from the admin page | Functional | 1 | Last |
| | X | REL-024 | HK: Handover: training, user documents, sign-off | Functional | ?? | Unsized |
| | X | REL-034 | HK: Remove the unused database attachment store (PS, Adviser, Compliance APIs; OFA-F-032 retired) | Functional | ?? | After go-live |

## Shell (pointer: closed-month quarantine data)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | OFA-F-339 | UAT 19: test-site seed puts 2-3 accounts on each issued month's Quarantine list (Sep, Oct, Nov) through the real quarantine path, so Compliance › Closed months shows them (Luke via Muhammed 04-12, uat19-closed-month.png) | Functional | ?? | Reviewer since 16:16; seed tests 24/24; Sep 2, Oct 4 (2 + 2 carried), Nov 0 until November's month end runs (hub: leave it); joins UAT 19 if ready before advisor's group; PMBook row with the code |
| | 2 | OFA-F-335 | UAT 20: Adviser review (step 2) Anniversary List, Waiting rows: tick boxes (select-all when the track is on Waiting) and bulk Move to cull list / Move to quarantine glyph buttons, as step 1's bulk move (OFA-F-329) (Muhammed 04-12, uat19-waiting-bulk.png); design row O99 | Functional | ?? | Built; parked 15:30 (C:/Users/muhammedali.khan/AppData/Local/Temp/claude/9963bec79fa11d0f/ad9bfec7-46ca-4904-b656-175072fbace9/scratchpad/f335-park.patch); re-applies, reviews and commits after the UAT 19 release on the hub's go; PMBook row with the code |
| | 3 | OFA-F-341 | UAT 20: Adviser review: when the adviser answers No OFA, the OFA Team's move to the cull list also sets the master status: Terminated (termination date and a required evidence file that fees are off, as OFA-F-324's termination dialog) or No OFA (Luke via Muhammed 04-12, uat19-noofa-status-cull.png); design row O102 | Functional | ?? | Next after OFA-F-339; artboard O102 first or build to the F-324 dialog and fit later; PMBook row with the code |
| | 4 | OFA-B-561 | UAT 20: a quarantined entry carried into the next month loses its reason note, so September's moved account shows on October's Closed months list without its note (found by shell building OFA-F-339) | Functional | ?? | After OFA-F-341; PMBook row with the code |
| | X | OFA-F-343 | Later: test-site seed's OFA Team quarantines carry their own month's date, not the seed's run date (needs a time parameter on dbo.usp_CycleEntry_MoveToQuarantineByOfaTeam, a migration) | Functional | ?? | Not planned; PMBook row with the code |

## Portfolio Services (pointer: editable salutation)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | OFA-B-551 | UAT 20: Issuance names the Adviser for entries added after the build (quarantine carried by month end, Add an account, late accounts): S19602, S20278 | Functional | ?? | Ready 370f9d86e; merges after the UAT 19 release, after ps2's (both took PMBook v413: re-merge and bump then) |
| >> | 2 | ADVISOR-DASHBOARD-F-197 | UAT 20: Adviser questionnaire: the adviser can edit the salutation; it starts from the joint greeting (T44) and is kept per S-Account for later notices (Muhammed 04-12); Advisor Dashboard code, built by ps; migration 0299; design row T100 | Functional | ?? | Developer since 16:00 (~60 min); PMBook row and T100 commit with the code; affected tests |
| | 3 | OFA-B-559 | UAT 20: Renewal notice preview on UAT (S19630) fails: "%SERVICE_NAME% is written once per item, but is not inside a table row" after a new renewal-notice wording was loaded 04-12. (1) The load dialog showed every field "Will be filled" and took it: the load check must run the same per-item rule the notice maker runs and refuse with that reason. The loaded document (Renewal notice v5) has "Dear %SERVICE_NAME%" and "Account Number: %SETTING_FDS_SALUTATIONS%": two fields swapped in the header, an authoring slip, so no layout change; the refusal names the field and the words around it so the author can find it (Luke via Muhammed 04-12, uat20-prev-issue2.png) | Functional | 2 | Ahead of OFA-B-557, same group; tier: affected; PMBook row with the code |
| | 3 | OFA-B-557 | UAT 20: Compliance › Wording › Load a new approved version: Preview refuses anyone outside the Compliance Team ("Only the Compliance Team can preview a wording.", PS POST /notices/preview) while the same person can load the version; open the preview to everyone the Wording page lets in (it is read-only, SAMPLE data) (Luke via Muhammed 04-12, uat20-prev-issue.png) | Functional | 1 | After F-197; groups with B-551's re-merge; tier: affected; PMBook row with the code |
| | X | OFA-F-319 | Later: Go-live load brings in each arrangement's pre-go-live Complii OFA periods (with REL-017 and REL-036); ambiguous: the source and how far back | Functional | 3 | After UAT 19 |
| | X | OFA-F-321 | Later: The tool records an OFA period for each of its own renewals (new Source value, migration); ambiguous: which event, the span, who 'accepted by' is, No OFA and terminations | Functional | 3 | After UAT 19, after F-319; the ambiguities go to Muhammed at build |

## Advisor (pointer: My requests + forecast fix)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | ADVISOR-DASHBOARD-F-195 | UAT 19: "My requests" page in the Adviser Dashboard: every Back Office request the adviser raised (S-Account, detail, raised on, Open or Done, Back Office's answer), across months; the questionnaire's CHANGE REQUEST RAISED chip shows Open or Done and opens it (Muhammed 04-12); design row T99; lists both request kinds (corrections and missing-detail asks) | Functional | 8 | Built and tested with 0298; merges with B-187 |
| >> | 1 | COMPLIANCE-DASHBOARD-B-187 | UAT 19: Compliance Closed months, The answers dialog: the figure labelled "past 12 months" is the adviser's forecast; relabel it "forecast next 12 months" (and its tip) and add the real past-12-months ASF (compliance.MasterList AsfExclGst/AsfUnavailable) beside it, as the Adviser tools show both (Muhammed 04-12, uat19-forecast-missing.png); design row M92 | Functional | 2 | Developer since 16:12 (restarted after a stalled first run); ready with F-195 ~16:50; T96 row-test fit follows after the merge |
| | X | (wishlist) | Wishlist: Adviser Dashboard tables: an "All" page size (Luke via Muhammed 04-12). Performance cost; built last, only to test it breaks nothing; needs a test data set far larger than the 71 test accounts | Functional | ?? | Wishlist; not before go-live work |

## Portfolio Services 2 (pointer: sweep 3b wave 2)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | 2 | (design fits) | UAT 20: Design round 04-12 test fits: O87, O88, O90, O95, O97 row tests on; stale build-and-cull and follows-the-board move-column scenarios; @skip B166 and Sync fees scenarios awaiting O100 | Functional | 1 | Ready, inside b7697e17d (see OFA-F-337); merges right after the UAT 19 release |
| | 3 | OFA-F-337 | UAT 20: Overview master list (All OFA Arrangements): a "Last fee charged" column, same value and MM-YYYY form as the Anniversary List's Last fee charged (LastFeeMonth), sortable, hidden by default (shown from the column picker), in the download (Luke via Muhammed 04-12, uat19-fee-charged-date.png); design row O101 | Functional | 3 | Ready b7697e17d (with the design fits, the tracker dropping "Filed in DART", O85 artboards-only, ofa-team 16.3 line; main merged in); merges right after the UAT 19 release |
| | X | OFA-F-308 | Later: the O70 Board Parity Check (1440px) and the @review-O70 scenario, then Done | Functional | 3 | Waits on Muhammed's O70 parity go |
| >> | 1 | OFA-B-469 to OFA-B-505 (odd) | UAT 20: PS SQL sweep 3b, open items B-469, B-473, B-485, B-487, B-489, B-491, B-497, B-499, B-501, B-503, B-505: wave 2 compliance S9, S17, S18; wave 3 register writes S1, S3, S10-S12, S15, S16 + usp_Signatories_Save (B-505) | Functional | 22 | Wave 2 resumed 15:59 (F-339 moved to shell): OFA-B-485 (S9), B-501 (S17), B-503 (S18), 7 pts; merges after the UAT 19 release; wave 3 next |
| | X | OFA-B-525 | Later: Questionnaire_Read (highest definition, 0295): OPTION (RECOMPILE) on the statement that reuses a 13-code plan for one code (+16.5k pages); keep only if the one-code and 13-code reads both improve or hold | Functional | 2 | Parked for a cached-plan measurement or OPTIMIZE FOR UNKNOWN |

## Compliance (pointer: Muhammed's test stack)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 0 | (job) | Later: Muhammed's local test stack: main merged in, day-one data, make up on :4230; kept up; refreshed from main on the hub's word. No build work while it serves (Muhammed 04-12) | Docs | 0 | Up; reset from main 3b007b97c with day-one data at 15:38 |
| | 1 | (design sync) | UAT 20: sync the designer's round when Muhammed says the designer is done (sync-artboards, full mode), findings back to the hub; rows B184, O100, M91, M92, O98, O99, O101, O102, T99, T100, O71 headings, O97 figure name (Muhammed 04-12) | Docs | 0 | Waits on the designer; prompt being written 04-12 |
| | 2 | REL-032 (time-travel flows) | Later: UAT runbook: end-to-end critical-path journeys run on a local stack with the test clock, one per branch (month to month, quarantine, follow-ups, signing and expiry, month end and next start, ...); flow list to the hub first, then written | Docs | 5 | Waits on Muhammed's A/B; after the :4230 stack and Stage 8 |
