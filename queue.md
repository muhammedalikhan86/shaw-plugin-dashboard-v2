# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.

Updated: 2026-12-04 11:14

## Hub

Stacks: the hub's full test run is using the hub stack; workers start their own, at most 3 at once.

0. UAT 18 released 11:34 (shell, Landing Page, Portfolio Services from 1e5e204c9). Data refreshed 11:40; Muhammed is testing. At hand-over: a second refresh (now also brings in S110438 for Preview, COMPLIANCE-DASHBOARD-F-060, merged), then test site update 16 is published.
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

## Shell (pointer: UAT 18 renewal notice formatting)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | OFA-B-549 (by shell) | UAT 18: the issued renewal notice loses the Word wording's formatting (headings, bold, spacing), values present; check the $123,412,342,134 fee (uat18-renewal-notice-format.png) | Functional | ?? | Hub 04-12: go, outside roots; affected tests only; never run deploy/ |

## Portfolio Services (pointer: group 1, Sync fees back for UAT 19)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | OFA-F-323 | UAT 19: Sync fees back on the Exceptions report (Luke): restore the board's button (undo O21) and its progress dialog, and a sync endpoint; endpoint → PS-database procedure → starts the GridPay SQL Agent job; the month rebuilds after (Muhammed 04-12) | Functional | 5 | Developer since 11:22; affected tests only |
| | X | OFA-F-319 | Go-live load brings in each arrangement's pre-go-live Complii OFA periods (with REL-017 and REL-036); ambiguous: the source and how far back | Functional | 3 | After UAT 18 |
| | X | OFA-F-321 | The tool records an OFA period for each of its own renewals (new Source value, migration); ambiguous: which event, the span, who 'accepted by' is, No OFA and terminations | Functional | 3 | After UAT 18, after F-319; the ambiguities go to Muhammed at build |
| | X | OFA-B-539 | The --seed september seed draws real notices: give its by-hand September entries (S19780, S9970005-06, S9970014-18, S9970024-30) an adviser name, then switch it to the real renderer (follow-up of OFA-B-537) | Functional | 0.5 | Parked after UAT 17 |
| | X | (new, ps) | AnswersEnteredByOfaTeam event detail gains questionsEntered, questionsAsked, forecastEntered (usp_Answers_Enter and its send-alone branch) for Advisor B-209 | Cosmetic | 1 | Parked after UAT 17; raise when ps is next free |

## Advisor (pointer: group 1, UAT 19 fee-off attachments)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | ADVISOR-DASHBOARD-F-193 | UAT 19: Closures and Renewal tracker › Fee turned off at the platform take mandatory attachments (approval email, fee-off evidence), shown on the closure's History on both sides (Luke, adv-term.png); with ps2's OFA-F-324; migration 0305 (both fee-off procedures take a note with files); also fills B-210's PMBook row (merged, built by compliance) | Functional | 5 | Building since 11:58; merges before OFA-F-324; affected tests only |
| | X | ADVISOR-DASHBOARD-B-209 | History line suffix "· 6 of 6 questions and the forecast" (T74), once the PS event carries the counts | Cosmetic | 0.5 | Parked after UAT 17; depends on the PS counts item |
| | X | (test, advisor) | Rename the business scenario "An accepted row is not shown to the advisor" (ofa-questionnaire.feature): its title is stale after B-204; the check (S20185 not under Submitted) stays | Cosmetic | 0.5 | Parked after UAT 17, with B-209 |
| | X | (test, advisor) | De-flake OfaDataAccessCommandTimeoutSettingTests.A_scope_wide_timeout_not_above_zero_stops_the_host("-5"): failed once in the full Advisor .NET run on main (c8fafaeda), passes alone twice | Functional | 0.5 | Parked after UAT 17, with B-209 |

## Portfolio Services 2 (pointer: group 1, UAT 19 termination upload)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | OFA-F-324 | UAT 19: Record a termination the adviser ended, and every OFA Team fee-off confirmation, take mandatory files (the approval email, the platform's fee-off evidence), shown on the termination's History entry (Luke, ps-termination.png); board first, reusing the attach pattern | Functional | 6 | Building since 11:29; the History lookup of advisor's fee-off note waits on F-193's merge (0305); no PS migration |
| | X | OFA-F-308 | Owed after UAT 16: the O70 Board Parity Check (1440px) and the @review-O70 scenario, then Done | Functional | 3 | Waits on Muhammed's O70 parity go |
| | X | OFA-B-469 to OFA-B-505 (odd) | PS SQL sweep 3b, open items B-469, B-473, B-485, B-487, B-489, B-491, B-497, B-499, B-501, B-503, B-505: wave 2 compliance S9, S17, S18; wave 3 register writes S1, S3, S10-S12, S15, S16 + usp_Signatories_Save (B-505) | Functional | 22 | After UAT 17; one wave per run |
| | X | OFA-B-525 | Questionnaire_Read (highest definition, 0295): OPTION (RECOMPILE) on the statement that reuses a 13-code plan for one code (+16.5k pages); keep only if the one-code and 13-code reads both improve or hold | Functional | 0.5 | Parked after UAT 17 for a cached-plan measurement or OPTIMIZE FOR UNKNOWN |

## Compliance (pointer: UAT 18 Issue dialog bug)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | OFA-B-547 (by compliance) | UAT 18: Issue the month leaves its dialog open with "December 2026 is already issued." after a successful issue; plus the empty quarantine clause (uat18-issue-error.png) | Functional | ?? | Hub 04-12: go, outside roots; no migration; affected tests only |
| | 2 | REL-032 (time-travel flows) | UAT runbook: end-to-end critical-path journeys run on a local stack with the test clock, one per branch (month to month, quarantine, follow-ups, signing and expiry, month end and next start, ...); flow list to the hub first, then written | Docs | 5 | Waits on Muhammed's A/B; after the :4230 stack and Stage 8 |
