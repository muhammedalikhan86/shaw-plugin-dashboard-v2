# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.

Updated: 2026-12-04 13:17

## Hub

Stacks: the hub's full test run is using the hub stack; workers start their own, at most 3 at once.

0. UAT 19 release: remind Muhammed to send Luke the new runbooks (docs/uat-runbook/generated/*.docx, rebuilt) with the release. Changelog (test site update 17): a "What to re-test" section (runbook steps each change affects; helper mapping UAT 19 now) and a "Test cases to try" section naming each new test-data case (OFA-F-328, OFA-F-330) with its S-Accounts and advisers, from ps2's ready message (Muhammed 04-12). 0. UAT 18 handed to Luke: data refreshed again 12:10 (S110438 Preview, formatted renewal notice); test site update 16 published with the known issues. Month-end and build-on-the-first jobs stay off until the OFA Team publishes December. Next: UAT 19 (parts: shell, shell-api, portfolio-services, portfolio-services-api, advisor-dashboard) once F-323 and the Exceptions add-to-master fields are in; F-193, F-324, B-547, B-210, SHELL-F-223 and OFA-F-326 merged.
1. Speed round 2: the slow reads left from the 03-12 UAT re-run (p95 5.0 s; report dist/load-test/ofa-f-274/2026-12-03-rerun); target every query under 1 s at the peak; numbers in docs/hub/speed-log.md (add each run's timings). Sweep 3b waves 2-3 (Portfolio Services 2) follow UAT 17.
2. Telemetry collector (Muhammed, 02-12): traces of every flow with spans, stored in our own database, developer view in the portal; plan in `docs/stash/telemetry/2026-12-02-telemetry-plan.md`; triage with Muhammed first (viewer: own plugin or off the shelf), then overnight runs on Muhammed's account, Shell worker; not before the load-test re-run.
3. Production pilot (Luke, 02-12) = the first go-live (REL-016, REL-017 pilot load, REL-018, REL-035): chosen advisers plus Luke and the OFA Team, Exceptions check and basic functions; Adviser Dashboard on for pilot members; not waiting on the load test. Needs the pilot go-live load with the adviser select modal (OFA-F-297, built, merges after the load test). Luke names the advisers.
4. Parity findings of 03-12 (all five components): each owning worker runs Findings Intake after the UAT load test.

### Waiting on others

1. Lachlan: how to tell `OFACON` from `OFAREN` (Complii into DART group).

## Designer rows (not yet back)

Round of 04-12 synced (8d9d06890), all 15 rows Done. Next prompt carries: B184 (redraw B182's test clock on Shell-ActAs), O100 (redraw B166 "Add attachments *" and OFA-F-323's Sync fees on Portfolio Services; old copies in 9c29b17b2, 13c6f20e4, d3763efeb); plus the O71 Import dialog headings, M91, M92, O98, O99, T99.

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

## Shell (pointer: Compliance expired = expiry only)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 2 | OFA-F-335 | UAT 19: Adviser review (step 2) Anniversary List, Waiting rows: tick boxes (select-all when the track is on Waiting) and bulk Move to cull list / Move to quarantine glyph buttons, as step 1's bulk move (OFA-F-329) (Muhammed 04-12, uat19-waiting-bulk.png); design row O99 | Functional | ?? | Next after COMPLIANCE-DASHBOARD-B-186; affected tests only |
| >> | 1 | (design) | Before OFA-F-335: mark M90 Done in review-compliance-dashboard.md; @skip the two Shell test-clock board scenarios awaiting B184 | Docs | 0.5 | Hub 04-12: go after B-186 |

## Portfolio Services (pointer: close a correction)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | OFA-F-333 | UAT 19: the OFA Team closes an adviser's Request a correction by hand with a note, on its Back Office requests page (append-only closure row + history row, as 0159); the read gives Open/Done and the note, for ADVISOR-DASHBOARD-F-195; plus advisor.usp_BackOfficeMissingDetails_List; design row O98 (Muhammed 04-12) | Functional | 5 | Building; migration 0298; affected tests only |
| | X | OFA-F-319 | Go-live load brings in each arrangement's pre-go-live Complii OFA periods (with REL-017 and REL-036); ambiguous: the source and how far back | Functional | 3 | After UAT 18 |
| | X | OFA-F-321 | The tool records an OFA period for each of its own renewals (new Source value, migration); ambiguous: which event, the span, who 'accepted by' is, No OFA and terminations | Functional | 3 | After UAT 18, after F-319; the ambiguities go to Muhammed at build |

## Advisor (pointer: My requests)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | ADVISOR-DASHBOARD-F-195 | UAT 19: "My requests" page in the Adviser Dashboard: every Back Office request the adviser raised (S-Account, detail, raised on, Open or Done, Back Office's answer), across months; the questionnaire's CHANGE REQUEST RAISED chip shows Open or Done and opens it (Muhammed 04-12); design row T99; lists both request kinds (corrections and missing-detail asks); corrections show Done once OFA-F-333 lands | Functional | 8 | Building |
| | 2 | COMPLIANCE-DASHBOARD-B-187 | UAT 19: Compliance Closed months, The answers dialog: the figure labelled "past 12 months" is the adviser's forecast; relabel it "forecast next 12 months" (and its tip) and add the real past-12-months ASF (compliance.MasterList AsfExclGst/AsfUnavailable) beside it, as the Adviser tools show both (Muhammed 04-12, uat19-forecast-missing.png); design row M92 | Functional | ?? | Building, folded into the F-195 merge (advisor builds compliance code); T96 row-test fit folded in too |

## Portfolio Services 2 (pointer: expiry test data)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | OFA-F-328 | UAT 19: test-site seed: expired unconfirmed, expiring in the next days, adviser-marked waiting, confirmed off with a file, open Back Office requests; expired unconfirmed rows on the PS Expired report and in an adviser's Renewal tracker (Luke) | Functional | 8 | Main merged in (ca1cf03bc), runbook hints a36f0a034 (ofa-team, adviser); re-running affected tests (Hub 04-12: go); merges after shell's B-186 |
| >> | 1 | OFA-F-330 | UAT 19: test-site seed: client closures in every band + overdue, one marked fee-off, declined, partly signed, fully signed, put back from the cull | Functional | 5 | Same run as OFA-F-328 |
| >> | 1 | OFA-B-555 | Local dev notices use the real Shaw letterhead (appsettings.Development.json LetterheadPath as UAT/Production); unit tests keep the fictional fixture (Muhammed 04-12, renewal-not.png) | Functional | 0.5 | Folded into the F-328/F-330 group; affected tests |
| | 2 | (design fits) | Design round 04-12 test fits: O87, O88, O90, O95, O97 row tests on; stale build-and-cull and follows-the-board move-column scenarios; @skip B166 and Sync fees scenarios awaiting O100 | Functional | 1 | After the F-328 group merges; affected tests |
| | X | OFA-F-308 | Owed after UAT 16: the O70 Board Parity Check (1440px) and the @review-O70 scenario, then Done | Functional | 3 | Waits on Muhammed's O70 parity go |
| | X | OFA-B-469 to OFA-B-505 (odd) | PS SQL sweep 3b, open items B-469, B-473, B-485, B-487, B-489, B-491, B-497, B-499, B-501, B-503, B-505: wave 2 compliance S9, S17, S18; wave 3 register writes S1, S3, S10-S12, S15, S16 + usp_Signatories_Save (B-505) | Functional | 22 | After UAT 17; one wave per run |
| | X | OFA-B-525 | Questionnaire_Read (highest definition, 0295): OPTION (RECOMPILE) on the statement that reuses a 13-code plan for one code (+16.5k pages); keep only if the one-code and 13-code reads both improve or hold | Functional | 0.5 | Parked after UAT 17 for a cached-plan measurement or OPTIMIZE FOR UNKNOWN |

## Compliance (pointer: Muhammed's test stack)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 0 | (job) | Muhammed's local test stack: main merged in, day-one data, make up on :4230; kept up; refreshed from main on the hub's word. No build work while it serves (Muhammed 04-12) | Docs | 0 | Hub 04-12: go |
| | 2 | REL-032 (time-travel flows) | UAT runbook: end-to-end critical-path journeys run on a local stack with the test clock, one per branch (month to month, quarantine, follow-ups, signing and expiry, month end and next start, ...); flow list to the hub first, then written | Docs | 5 | Waits on Muhammed's A/B; after the :4230 stack and Stage 8 |
