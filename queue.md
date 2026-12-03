# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.

Updated: 2026-12-03 11:10

## Hub

0. Account switch to Lachlan (Muhammed, 03-12 ~16:55): every worker parking. ps finishes group 3 to ready-to-merge, ps2 finishes C batch 2, shell safe stop on SHELL-F-222, advisor and compliance park now.

1. Speed round 2 (Muhammed, 02-12): UAT re-run 03-12 08:58-09:10, month 2027-01: FAIL but p95 31.3 → 5.0 s (report dist/load-test/ofa-f-274/2026-12-03-rerun). UAT cleaned (ExpectClean). ps diagnosing the rest. Next: second UAT release (Muhammed, 03-12) of ps group 1 (merged 2debfeea5) and Advisor F-183/F-189 after its built-app proof, needs Muhammed's push; then uat-refresh.ps1 for the normal register.
2. Telemetry collector (Muhammed, 02-12): traces of every flow with spans, stored in our own database, developer view in the portal; plan in `docs/stash/telemetry/2026-12-02-telemetry-plan.md`; triage with Muhammed first (viewer: own plugin or off the shelf), then overnight runs on Muhammed's account, Shell worker; not before the load-test re-run.
3. Production pilot (Luke, 02-12) = the first go-live (REL-016, REL-017 pilot load, REL-018, REL-035): chosen advisers plus Luke and the OFA Team, Exceptions check and basic functions; Adviser Dashboard on for pilot members; not waiting on the load test. Needs a new go-live load that picks only the pilot advisers' accounts with a select modal (shared accounts shown apart): API merged 02-12 (OFA-F-291/293/295); the dialog OFA-F-297 is built (PS G1, 7677cd399) and merges after the load test. Luke names the advisers.
4. Parity findings 03-12, merged (e4a91f055; all five components: shell 20, landing-page 7, portfolio-services 11, advisor-dashboard 14, compliance-dashboard 7): each owning worker runs Findings Intake after the UAT load test.
5. Speed round 2 scope: take the re-run's slow reads plus the Advisor item below; target every query under 1 s at the peak; numbers kept in docs/hub/speed-log.md (add each run's timings).
6. UAT 16 cut (Muhammed, 03-12 late): ship what is built or in progress; affected tests only; merge ps2, ps, advisor; push; release; uat-refresh so Luke tests on UAT (no load test for UAT 16, Muhammed 03-12). Earlier scope (Muhammed, 03-12; also OFA-F-290, ADVISOR-DASHBOARD-F-184 and OFA-F-141's product part): compliance G1 (design sync and row builds, B172 by Shell), the database-pattern sweep's fixes, ps group 2, Advisor group 2 (B-188 plus sweep items); all 50 sweep findings (Muhammed 03-12). Then the load test again.

### Waiting on others

1. Lachlan: how to tell `OFACON` from `OFAREN` (Complii into DART group).
2. No owner yet: DART's open-a-document address, and whether staff have DART logins.

## Designer rows (not yet back)

| Board | Row | What the designer does | For | Status |
|---|---|---|---|---|
## Runbook notes (Muhammed 03-12, noted only; not acted on until the runbook session after UAT 16 and its load test)

1. Issuance: the renewal notice preview shows "Missing: AdviserName" and "Missing: Annual_amount", though the ready row had the ASF and adviser.
2. Issuance: S18977, S19602, S20278 show no adviser on the Issuance screen, while the account record shows one; the renewal notice also lacks the adviser.
3. Adviser questionnaire: the salutation is not editable; it should show the default and be editable.
4. (Being fixed in UAT 16, Muhammed 03-12) Monthly cycle: Publish and send to advisers refused, "the month is built before its Anniversary List is published", though the Anniversary List shows 44 rows (dbo.usp_Cycle_Publish: the month's BuiltUtc is empty; build is usp_Cycle_Build via CycleRegister.cs).
5. Adviser questionnaire (Advisor Dashboard): the salutation is not amendable; keep today's value as the starting value, make it editable (repeat of 3, confirmed 03-12 local).
6. Adviser questionnaire (Advisor Dashboard): clicking an answer is slow; the save call blocks the screen. Update the screen at once and save in the background (Muhammed 03-12: save ~1-2 s after the last change, one call; also on leaving or submitting).
7. S9971023 on the questionnaire but not the OFA Dashboard: expected; it is quarantined in 2026-08 (OFA side: 2026-08 Quarantine list). To check in the runbook: once answered, the OFA side shows the answers came in (design: it stays on the Quarantine list, can be answered, and is sent on its own). Test data fixed (SHELL-B-264): S9971023 now carried to October's quarantine, answerable there.

8. (Being fixed in UAT 16) Quarantined account answered by the adviser: Muhammed expects 'With us' on the OFA Dashboard; as built (dbo.CycleEntryAnswerState, 0040) a quarantined entry reads 'Quarantined' whether answered or not.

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

## Shell (pointer: test-data month order fix (03-12); REL-037 brief done 12610a52c; UAT 16 group on main 03-12, 6aabc5756 + 69e5a407b)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | SHELL-F-222 | Test clock beside Act As: shows it and sets it (every loaded plugin API pinned to one moment, clear back to real time; dev-only "Run month end now" from the chip); local only, never UAT or Production | Functional | 3+ | Muhammed 03-12 go; board row B182 first; shell also does the PS, Advisor, Compliance adoption on main (Muhammed wants it now) |
| | X | SHELL-F-221 | Table toolkit status track board options: equal-width bands, day axis, per-band number colour, centred wrapping legend (off by default) | Functional | 2 | Raised 80e759980; after UAT 16; PS follow-up moves the Overview open cards back |
| | X | SHELL-F-220 | Platform rule and helper: a bulk or multi-step operation opens one connection and passes it to the stores it calls (architecture contract + shared helper; each plugin adopts in its own item) | Functional | 5 | Muhammed 03-12: raise now, build after UAT 16 |

Next: the telemetry collector, after triage with Muhammed (Hub item 2).

## Portfolio Services (pointer: UAT 16 cut 03-12: finish what is in progress (OFA-F-141 API), unstarted items after UAT 16, then Integration (affected) and merge)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 3 | OFA-F-141 | Correct a product, logged in the trail (Luke 03-12: option a); plus check every value still read live from the warehouse after intake and capture it at intake instead | Functional | 5 | Luke answered 03-12 (stash §6.50); after group 2; UAT 16; screen part to the O83/O84 board (on main 099570d08); API part committed 84bf7bae1 03-12 (screen after UAT 16) |
| | 4 | OFA-F-305 | Name, entity type, wholesale, postal address, account emails captured at intake (plus a one-off fill), every read switched to it (warehouse-reads audit 03-12) | Functional | 8 | Muhammed 03-12: release after UAT 16; adviser, QAC expiry, deceased estate stay live; DART monthly re-check kept |
| | X | OFA-F-307 | Overview open cards back onto the shell's status track | Cosmetic | 1 | After UAT 16; depends on SHELL-F-221 |
| >> | 3 | OFA-B-507 | DART type: MISC stand-in switched to OFAREN (settings and test locks) | Functional | 1 | Committed d9ed55ffb 03-12; UAT filing stays off (SHELL-ADR-031); group 3; UAT 16 |
| >> | 3 | OFA-B-509 | P1: Publish builds an opened-but-unbuilt month first (UAT: publish refused, BuiltUtc empty after month-end open) | Functional | 2 | Muhammed 03-12: in UAT 16; committed 6d686be11; main merged in; 0280 fixes 0270 over 0258 (usp_InitialOfas_Read) |
| | 4 | OFA-F-309 | The new month's Anniversary List builds on the 1st, right after the GridPay sync lands (timed job, own switch; after the month's first GridPay sync) | Functional | ?? | Muhammed 03-12; after UAT 16, before Production; B-509 stays the safety net |
| | 4 | (docs) | SHELL-B-264 stale prose: test-runbook.md 3046-3047, 4662; architecture.md 1770-1773; handoff.md 568 | Cosmetic | ?? | After UAT 16 |
| | 3b | OFA-B-511 | P1: a quarantined entry the adviser submitted reads "Quarantined · answered" (not With us) on Adviser review and the Quarantine list; design row O85 | Functional | ?? | Muhammed 03-12: in UAT 16, after group 3 merges |
| >> | 3 | OFA-B-451 | Test register reset: a cancel mid-SQL surfaces as SqlException, not a cancellation (TestRegisterResetTests flake) | Functional | 1 | P2; group 3, 03-12 |
| >> | 3 | Findings Intake | docs/portfolio-services/findings/2026-12-03-all.md | Functional | ?? | After group 2; UAT 16 |
| >> | 3 | OFA-B-447 | advisor.usp_ClientClosure_List takes a ClientClosureId (or a by-id read) for ADVISOR-DASHBOARD-B-196 | Functional | 2 | Routed 03-12; group 3; UAT 16 |
| >> | 3 | PS SQL sweep S1-S19 | The register SQL items of docs/portfolio-services/findings/2026-12-03-db-patterns.md, plus usp_Signatories_Save's ~1,200 reads | Functional | ?? | Muhammed 03-12: every sweep finding in UAT 16 |

Groups 1 and 2 ("Complii into DART") merged 2026-12-02. OFA-F-281 closed 02-12 (Get proven on UAT); OFAREN created in DART 03-12; Lachlan to tell OFACON from OFAREN.
| >> | 3 | OFA-B-469 to OFA-B-505 (odd) | PS SQL sweep 3b: wave 1 adviser reads S2, S4-S8, S13, S14; wave 2 compliance S9, S17, S18; wave 3 register writes S1, S3, S10-S12, S15, S16 + usp_Signatories_Save (B-505) | Functional | ?? | group 3, 03-12; UAT 16; Muhammed 03-12: waves not started move after UAT 16 |

## Advisor (pointer: UAT 16 cut 03-12: B-196 + B-197 only; merge main in after ps2 and ps land, then Integration (affected); F-184 after UAT 16)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 3 | ADVISOR-DASHBOARD-B-196 | Closure reads its one row by id (advisor.usp_ClientClosure_List @ClientClosureId, OFA-B-447) | Functional | ?? | group 3, 03-12; UAT 16 |
| >> | 3 | ADVISOR-DASHBOARD-B-197 | Dashboard tiles batch the months (66 calls a load to ~12); B-189 ships the stop-gap (4 calls in sequence) | Functional | ?? | Waits on OFA-F-310 (PS2 group 3); UAT 16; committed 624463c04 03-12, waits for main |
| | 4 | ADVISOR-DASHBOARD-F-184 | Adviser share of OFA-F-290: the OFA Notification Form chooses consent format per holder; Show signatories on paper forms | Functional | 3 | Muhammed 03-12: after UAT 16 (with OFA-F-308) |

## Portfolio Services 2 (pointer: F-306 + F-310 merged 03-12 (430363b85); now group 4, merges after UAT 16: OFA-B-458, then OFA-F-308, then C# sweep C1-C13)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | 4 | OFA-F-308 | (b) PS screen for OFA-F-290: row menu, both prepare dialogs, per-signatory upload, Signed column (O70) | Functional | 3 | Same run; UAT 16; Muhammed 03-12: after UAT 16; committed d2f153a71 03-12, board check after C batches |
| >> | 4 | PS C# sweep C1-C13 | The C# items of docs/portfolio-services/findings/2026-12-03-db-patterns.md (timeouts, one connection per entry, bulk accept per entry, blank client name on a timed-out read) | Functional | ?? | Muhammed 03-12: after UAT 16 |
| | 4 | OFA-B-458 | DART filing for a mixed electronic/paper Initial OFA files only the latest paper copy, not the envelope document (0243) | Functional | 2 | Raised by ps2 03-12; after UAT 16; before OFA-F-308; committed 00e284cd7 03-12 |

## Compliance (pointer: standing by; knock-ons merged ec4a22e7d; designer round 2026-12-03 (2) merged 03-12 as 099570d08; B-182 closes with OFA-B-449)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | COMPLIANCE-DASHBOARD-B-182 | Signing and expiry confirmed-off read | Functional | ?? | Waits on OFA-B-449 (ps group 3, the event-type index); UAT 16; 03-12: OFA-B-449 committed (5c511171c), no Compliance code needed; closes as Fixed by OFA-B-449 once ps group 3 is on main |
