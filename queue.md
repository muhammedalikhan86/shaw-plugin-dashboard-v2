# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.

Updated: 2026-12-04 09:42

## Hub

Stacks: the hub's full test run is using the hub stack; workers start their own, at most 3 at once.

0. UAT 17 (shell, Portfolio Services, Advisor, Compliance): every planned group is merged. Next: the hub's full test run finishes; then, after Muhammed's go, the UAT 17 release and the test-site refresh with the day-one seed (OFA-F-320).
1. Speed round 2: the slow reads left from the 03-12 UAT re-run (p95 5.0 s; report dist/load-test/ofa-f-274/2026-12-03-rerun); target every query under 1 s at the peak; numbers in docs/hub/speed-log.md (add each run's timings). Sweep 3b waves 2-3 (Portfolio Services 2) follow UAT 17.
2. Telemetry collector (Muhammed, 02-12): traces of every flow with spans, stored in our own database, developer view in the portal; plan in `docs/stash/telemetry/2026-12-02-telemetry-plan.md`; triage with Muhammed first (viewer: own plugin or off the shelf), then overnight runs on Muhammed's account, Shell worker; not before the load-test re-run.
3. Production pilot (Luke, 02-12) = the first go-live (REL-016, REL-017 pilot load, REL-018, REL-035): chosen advisers plus Luke and the OFA Team, Exceptions check and basic functions; Adviser Dashboard on for pilot members; not waiting on the load test. Needs the pilot go-live load with the adviser select modal (OFA-F-297, built, merges after the load test). Luke names the advisers.
4. Parity findings of 03-12 (all five components): each owning worker runs Findings Intake after the UAT load test.

### Waiting on others

1. Lachlan: how to tell `OFACON` from `OFAREN` (Complii into DART group).

## Designer rows (not yet back)

Owed for the next designer round: M90, T96, O86-O88, O90, O92, G21.

## Runbook notes (Muhammed 03-12; open points only, for the runbook session; anything now an item lives in its queue row)

1. Issuance: the renewal notice preview shows "Missing: AdviserName" and "Missing: Annual_amount", though the ready row had the ASF and adviser.
2. Issuance: S18977, S19602, S20278 show no adviser on the Issuance screen, while the account record shows one; the renewal notice also lacks the adviser.
3. Adviser questionnaire: the salutation is not editable; keep today's value as the starting value and make it editable (confirmed 03-12 local).
4. To check in the runbook: a quarantined account the adviser answers (S9971023, now in October's quarantine; S20172) shows "Quarantined · answered" on the OFA side, stays on the Quarantine list and is sent on its own (OFA-B-511).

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

## Shell (pointer: group 1, UAT 17 no-cache headers)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | SHELL-B-269 | UAT 17: deploy/Web.config sends no-cache for index.html and remoteEntry*.json, so a release reaches every open browser on its next load (Muhammed's tab ran the UAT 16 front end after the UAT 17 release) | Functional | ?? | Hub 04-12 09:42: go, affected tests (scripts/test-ship-scripts.ps1); edit the file only, never run anything under deploy/ |

## Portfolio Services (pointer: group 3, UAT 17 cull dialog overlap)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 3 | OFA-B-541 | UAT 17, Move to cull list dialog: the Termination date's two-line hint ('It can be in the past... loses its Reference Date') runs into the Reason field's label below it; every hint and field keeps its own space, at any number of platform accounts | Cosmetic | ?? | Hub 04-12 10:22: Muhammed on UAT 17, S19598; screenshot docs/design/screenshots/uat17-cull-dialog-overlap.png; ships with UAT 18 |
| | X | OFA-B-539 | The --seed september seed draws real notices: give its by-hand September entries (S19780, S9970005-06, S9970014-18, S9970024-30) an adviser name, then switch it to the real renderer (follow-up of OFA-B-537) | Functional | 0.5 | Parked after UAT 17 |
| | X | (new, ps) | AnswersEnteredByOfaTeam event detail gains questionsEntered, questionsAsked, forecastEntered (usp_Answers_Enter and its send-alone branch) for Advisor B-209 | Cosmetic | 1 | Parked after UAT 17; raise when ps is next free |

## Advisor (pointer: parked until after UAT 17)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | ADVISOR-DASHBOARD-B-209 | History line suffix "· 6 of 6 questions and the forecast" (T74), once the PS event carries the counts | Cosmetic | 0.5 | Parked after UAT 17; depends on the PS counts item |
| | X | (test, advisor) | Rename the business scenario "An accepted row is not shown to the advisor" (ofa-questionnaire.feature): its title is stale after B-204; the check (S20185 not under Submitted) stays | Cosmetic | 0.5 | Parked after UAT 17, with B-209 |
| | X | (test, advisor) | De-flake OfaDataAccessCommandTimeoutSettingTests.A_scope_wide_timeout_not_above_zero_stops_the_host("-5"): failed once in the full Advisor .NET run on main (c8fafaeda), passes alone twice | Functional | 0.5 | Parked after UAT 17, with B-209 |

## Portfolio Services 2 (pointer: group 9, UAT 17 next month opens on issue)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 9 | OFA-B-543 | UAT 17: on the test site only (a setting, off in production), issuing a month opens the next month and builds its Anniversary List straight away, unpublished; Publish and send to advisers stays the OFA Team's step after review. The day-one seed issues November through Issue, so a refresh leaves December open and built. Runbook steps 3.15-3.16, the month-cycle doc and the scripts/uat refresh text follow | Functional | ?? | Hub 04-12 10:20: Muhammed; ships with UAT 18 |
| | X | OFA-F-308 | Owed after UAT 16: the O70 Board Parity Check (1440px) and the @review-O70 scenario, then Done | Functional | 3 | Waits on Muhammed's O70 parity go |
| | X | OFA-B-469 to OFA-B-505 (odd) | PS SQL sweep 3b, open items B-469, B-473, B-485, B-487, B-489, B-491, B-497, B-499, B-501, B-503, B-505: wave 2 compliance S9, S17, S18; wave 3 register writes S1, S3, S10-S12, S15, S16 + usp_Signatories_Save (B-505) | Functional | 22 | After UAT 17; one wave per run |
| | X | OFA-B-525 | Questionnaire_Read (highest definition, 0295): OPTION (RECOMPILE) on the statement that reuses a 13-code plan for one code (+16.5k pages); keep only if the one-code and 13-code reads both improve or hold | Functional | 0.5 | Parked after UAT 17 for a cached-plan measurement or OPTIMIZE FOR UNKNOWN |

## Compliance (pointer: group 1, local stack with the test site's data)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | (new, compliance) | Local stack with the test site's data: one command (e.g. make test-site-data) loads the same day-one seed the UAT refresh loads (uat-load-warehouse, uat-reset-register, uat-seed-register --seed day-one) into this checkout's LocalDB, so Muhammed checks locally beside UAT 18; run it in the hub checkout once OFA-B-543 is merged | Functional | ?? | Moved from ps to compliance (idle) 10:29; Hub 04-12 10:29: Muhammed |
| | 2 | REL-032 (time-travel flows) | UAT runbook: end-to-end critical-path journeys run on a local stack with the test clock, one per branch (month to month, quarantine, follow-ups, signing and expiry, month end and next start, ...); flow list to the hub first, then written | Docs | 5 | Waits on Muhammed's A/B; after the :4230 stack and Stage 8 |
