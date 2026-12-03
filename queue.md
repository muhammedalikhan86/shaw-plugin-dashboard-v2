# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.

Updated: 2026-12-03 19:44

## Hub

Stacks: none up after the UAT 16 release (03-12 19:41); workers start their own, at most 3 at once.

0. UAT 16 released 03-12 19:31-19:41 from b768a49b0 (shell, PS, Advisor, Compliance). Next: Muhammed runs uat-refresh.ps1 for Luke. Every new fix goes into UAT 17, released 04-12 when Muhammed is back.

0a. Overnight churn after UAT 16 (Muhammed 03-12, hub supervises): every worker builds and the hub merges through the night, affected tests only, no parity. Must be on main by morning: OFA-F-311 (accept + select-all/Accept all; ps group 5 first, ahead of F-313/F-315), OFA-F-313, OFA-F-315, ADVISOR-DASHBOARD-B-204/B-206, SHELL-B-265/B-266; plus the held merges (ps2 group 4, advisor G4/G5). Hub: merge as each lands, keep the stacks within 3, report at morning.

1. Speed round 2 (Muhammed, 02-12): UAT re-run 03-12 08:58-09:10, month 2027-01: FAIL but p95 31.3 → 5.0 s (report dist/load-test/ofa-f-274/2026-12-03-rerun). UAT cleaned (ExpectClean). ps diagnosing the rest. Next: second UAT release (Muhammed, 03-12) of ps group 1 (merged 2debfeea5) and Advisor F-183/F-189 after its built-app proof, needs Muhammed's push; then uat-refresh.ps1 for the normal register.
2. Telemetry collector (Muhammed, 02-12): traces of every flow with spans, stored in our own database, developer view in the portal; plan in `docs/stash/telemetry/2026-12-02-telemetry-plan.md`; triage with Muhammed first (viewer: own plugin or off the shelf), then overnight runs on Muhammed's account, Shell worker; not before the load-test re-run.
3. Production pilot (Luke, 02-12) = the first go-live (REL-016, REL-017 pilot load, REL-018, REL-035): chosen advisers plus Luke and the OFA Team, Exceptions check and basic functions; Adviser Dashboard on for pilot members; not waiting on the load test. Needs a new go-live load that picks only the pilot advisers' accounts with a select modal (shared accounts shown apart): API merged 02-12 (OFA-F-291/293/295); the dialog OFA-F-297 is built (PS G1, 7677cd399) and merges after the load test. Luke names the advisers.
4. Parity findings 03-12, merged (e4a91f055; all five components: shell 20, landing-page 7, portfolio-services 11, advisor-dashboard 14, compliance-dashboard 7): each owning worker runs Findings Intake after the UAT load test.
5. Speed round 2 scope: take the re-run's slow reads plus the Advisor item below; target every query under 1 s at the peak; numbers kept in docs/hub/speed-log.md (add each run's timings).

### Waiting on others

1. Lachlan: how to tell `OFACON` from `OFAREN` (Complii into DART group).

## Designer rows (not yet back)

| Board | Row | What the designer does | For | Status |
|---|---|---|---|---|
## Runbook notes (Muhammed 03-12; open points only, for the runbook session after UAT 16; anything now an item lives in its queue row)

1. Issuance: the renewal notice preview shows "Missing: AdviserName" and "Missing: Annual_amount", though the ready row had the ASF and adviser.
2. Issuance: S18977, S19602, S20278 show no adviser on the Issuance screen, while the account record shows one; the renewal notice also lacks the adviser.
3. Adviser questionnaire: the salutation is not editable; keep today's value as the starting value and make it editable (confirmed 03-12 local).
4. To check in the runbook: a quarantined account the adviser answers (S9971023, now in October's quarantine; S20172) shows "Quarantined · answered" on the OFA side, stays on the Quarantine list and is sent on its own (OFA-B-511).

Moved to items 03-12: Publish refused on an opened-but-unbuilt month (OFA-B-509, in UAT 16); a "Not opened" month can't be started (OFA-B-513, UAT 16); quarantined-and-answered label (OFA-B-511, UAT 16); answer clicks and middle-click scroll freeze the questionnaire, save on leaving (ADVISOR-DASHBOARD-B-201, B-202); a double Submit leaves a second dialog open (ADVISOR-DASHBOARD-B-203). Background save already exists (0.6 s after the last change, since 13-11).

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

## Shell (pointer: overnight 03-12: group 1 (B-265, B-266, B-267) then group 2 (F-221); affected tests only; UAT 17)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | SHELL-B-265 | Test clock panel's Time field: schedule icon and 24-hour time, as the board; drop @skip from test-clock.feature; tests: affected only (test-clock.feature + the panel spec), no parity run | Cosmetic | 1 | After the UAT 16 release (needs the hub tree) |
| >> | 1 | SHELL-B-266 | Table toolkit refits every table on each click: table-fit.ts PASSING_CHROME lacks `.mat-ripple-element` (~1 s freeze per click; cause of ADVISOR-DASHBOARD-B-201/B-202); add it plus a changeMatters() test | Functional | 1 | Found by advisor 03-12; after the UAT 16 release, with SHELL-B-265 |
| >> | 1 | SHELL-B-267 | Also NuGet Microsoft.AspNetCore.Authentication.Negotiate 10.0.11 (GHSA-vrrp-6v32-2p8g, high) bumped in every API. npm audit --omit=dev: 4 new production advisories on Angular 20 (@angular/common GHSA-jfgx-762w-99vr high; forms, platform-browser, router); not in the baseline or PM-007. Raise or fold into PM-007; patch-level upgrade overnight if one exists | Security | 2 | Found by advisor 03-12; Angular 20.3.30 → 20.3.36 patch; tonight with B-265/B-266; every part ships together next release |
| >> | 1 | SHELL-B-268 | Pin patched System.Security.Cryptography.Pkcs in Shell.WebAPI (GHSA-846f-f764-76mx high, GHSA-2fmv-rv2c-59x7) and Microsoft.AspNetCore.WebUtilities in the four test projects, as direct refs | Security | 1 | Found by shell 03-12 20:02; folded into group 1 tonight, ships in UAT 17 |
| | 2 | SHELL-F-221 | Table toolkit status track board options: equal-width bands, day axis, per-band number colour, centred wrapping legend (off by default) | Functional | 2 | Raised 80e759980; after UAT 16; PS follow-up moves the Overview open cards back |
| | X | SHELL-F-220 | Platform rule and helper: a bulk or multi-step operation opens one connection and passes it to the stores it calls (architecture contract + shared helper; each plugin adopts in its own item) | Functional | 5 | Muhammed 03-12: raise now, build after UAT 16 |

Next: the telemetry collector, after triage with Muhammed (Hub item 2).

## Portfolio Services (pointer: UAT 16 shipped B-509/B-511/B-513; group 4 (B-515, F-309, F-311) building for UAT 17)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | OFA-F-141 | Correct a product, logged in the trail (Luke 03-12: option a): screen part | Functional | 5 | API part merged 923a9b8c6 03-12; screen to the O83/O84 board (on main 099570d08) after UAT 16 |
| | 4b | OFA-F-305 | Name, entity type, wholesale, postal address, account emails captured at intake (plus a one-off fill), every read switched to it (warehouse-reads audit 03-12) | Functional | 8 | Muhammed 03-12: release after UAT 16; adviser, QAC expiry, deceased estate stay live; DART monthly re-check kept |
| | X | OFA-F-307 | Overview open cards back onto the shell's status track | Cosmetic | 1 | After UAT 16; depends on SHELL-F-221 |
| >> | 4 | OFA-F-309 | The new month's Anniversary List builds on the 1st, right after the GridPay sync lands (timed job, own switch; after the month's first GridPay sync) | Functional | ?? | Muhammed 03-12; after UAT 16, before Production; B-509 stays the safety net |
| >> | 4 | (docs) | SHELL-B-264 stale prose: test-runbook.md 3046-3047, 4662; architecture.md 1770-1773; handoff.md 568 | Cosmetic | ?? | After UAT 16 |
| >> | 4 | OFA-B-515 | Two PS migration in-place tests red on main (advisor.AttachmentList missing) | Functional | 2 | Folded into group 4; merges after UAT 16 |
| >> | 4 | OFA-F-311 | Anniversary List / Adviser review: Quarantined · answered rows can be accepted (row Accept, tickable); a select-all for the Quarantined · answered rows and for the With us rows, each with an Accept all for that set; a No OFA answer is accepted by its move to the cull list (Accept does that), and Enter the answers on a No OFA row offers that action instead of Save and add to this month's run (S20294, refused today) | Functional | 5 | Muhammed 03-12 on :4230 (select-all added 03-12); design row O90; split into group 4 with B-515 + F-309 (ready ~21:45); F-305 resumes after |
| | 5 | OFA-F-313 | Adviser save/submit stop refusing (a) OFA-saved, not-accepted answers (S20231; replaces ruling Q1) and (b) an open add-signatory Back Office request (code 320, S20266), kept as information; the OFA Team's accept into the run still waits for the Back Office (user 03-12), refused in words such as waiting for the Back Office to add <name>; every rule refusal in Enter the answers reads in words, with no raw key ('SignatoryRequested') and no 'try again in a moment' (seen on the OFA Team's Enter the answers, S20266) | Functional | 3 | Muhammed 03-12; after group 4, after UAT 16 |
| | 5 | OFA-F-315 | An entry the OFA Team entered and accepted stays in the open month's questionnaire, read as Accepted, entered by the OFA Team, with who (S19602; board T74; for ADVISOR-DASHBOARD-B-204) | Functional | 3 | Muhammed 03-12; after group 4, after UAT 16 |
| | 5 | OFA-F-317 | PS test data: one document row with no DART id (a document not yet in DART), so business scenario M30 "Being filed in DART" runs on the built app again | Functional | 1 | Hub 03-12 20:11: found by compliance F-059 (S20114 now has a DART id); folds into ps group 5 |

Groups 1 and 2 ("Complii into DART") merged 2026-12-02. OFA-F-281 closed 02-12 (Get proven on UAT); OFAREN created in DART 03-12; Lachlan to tell OFACON from OFAREN.
| | X | OFA-B-469 to OFA-B-505 (odd) | PS SQL sweep 3b: wave 1 adviser reads S2, S4-S8, S13, S14; wave 2 compliance S9, S17, S18; wave 3 register writes S1, S3, S10-S12, S15, S16 + usp_Signatories_Save (B-505) | Functional | ?? | group 3, 03-12; UAT 16; Muhammed 03-12: waves not started move after UAT 16 |

## Advisor (pointer: G4 + G5 merged 03-12 (343c60656, UAT 17); F-190 building; B-204/B-206 wait on OFA-F-315/F-313)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 5 | ADVISOR-DASHBOARD-B-201 | Questionnaire freezes on middle-click scroll (Muhammed 03-12) | Functional | 3 | After UAT 16; profile first |
| >> | 5 | ADVISOR-DASHBOARD-B-204 | Answers the OFA Team entered and accepted (S19602) stay on the Adviser's questionnaire as Accepted, "Entered by the OFA Team · <name>" (board T74), read-only (now the row disappears) | Functional | 2 | Muhammed 03-12: after UAT 16; waits on OFA-F-315 |
| >> | 5 | (doc, advisor) | Adviser runbook step 17.3 (OFA History, the OFA PDF "opens in a new tab"): check against F-190 and correct it if F-190 changed it | Functional | 0.5 | Hub 03-12 20:11: found by compliance; folds into group 5 |
| | 5 | ADVISOR-DASHBOARD-B-206 | OFA-saved answers not yet accepted (S20231) stay editable for the Adviser: editable() locks only once accepted; the 'waiting for the Back Office' note reads in words, without blocking Submit (S20266) | Functional | 2 | Muhammed 03-12; waits on OFA-F-313; after UAT 16 |
| | X | ADVISOR-DASHBOARD-F-191 | Show signatories reads each paper holder's own consent | Functional | 1 | After OFA-F-316 |

## Portfolio Services 2 (pointer: group 4 merged 03-12 (3c8ff5230, UAT 17); group 5 building (F-316 done c5195eacc, F-312 rework, F-314 next))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 5 | OFA-F-312 | Preview a Complii file in one click (download from Complii, file in DART, show in the tool's preview with the app's login); remove the Open document button, Preview is the only way | Functional | 5 | Muhammed 03-12; after UAT 16; design row O86 |
| >> | 5 | OFA-F-314 | Initial OFAs SOA and Renewal tracker signed-doc links open in the tool's preview (app login); PS's DART link setting then retired | Functional | 3 | After UAT 16; design rows O87, O88 first |
| >> | 5 | OFA-F-316 | Paper holder's own consent on the Initial OFA signatories read (optional column) for Advisor F-184 | Functional | 2 | After UAT 16 |
| | 6 | OFA-B-464 | Issuance preview (PreviewAsync/PreviewPdfAsync) reads the whole month's entries and signatories to show one S-Account | Functional | 1 | Raised by ps2 03-12; after group 5 |
| | 6 | OFA-B-466 | Five senders open one database session per email (SigningFollowUpEmailer, ClosureConfirmationSender, BackOfficeChangeRequestSender, ClientRenewalFollowUpSender, RenewalConfirmationSender) | Functional | 2 | Raised by ps2 03-12 (sweep C9); after group 5 |
| | 6 | OFA-B-470 | uat-refresh.ps1: every check (the register's migrations against this checkout's, settings, login) runs before anything is wiped; no typed yes (the hub runs it when Muhammed asks); README and docs/deployment/uat.md say so. First in group 6 | Functional | 3 | Muhammed 03-12 19:53 (an empty test site after a refused seed) |
| | 6 | OFA-F-320 | Test-site seed "day 1 of the current month": every earlier month built, published and issued; the current month (December on 04-12) not opened, holding about 80 accounts due in it (the September story's mix, moved), so Luke opens, builds and publishes it himself; months relative to the run date; uat-refresh loads it by default | Functional | 5 | Muhammed 03-12 19:57; second in group 6; loaded on UAT right after the UAT 17 release |
| | 6 | OFA-F-318 | Issuance: once the month is issued, *Issue the month* greys out, reads "Issued", hover gives the issue date (board first, design row O91) | Cosmetic | 2 | Muhammed 03-12 19:25; after UAT 16 |
| | 6 | OFA-B-468 | Notices keep the Word file's formatting (bold headings, sizes, spacing, table lines): starters re-loaded through Compliance's Free Spire.Doc converter (with COMPLIANCE-DASHBOARD-B-183's header/footer clearing) as a new version per slot still at its starter | Functional | 5 | Muhammed 03-12 (S20114 PDF); Muhammed 19:26: overnight, after UAT 16; UAT 16 notes list plain notices as known |
| | 6 | OFA-B-460 | About 15 more display reads swallow a failed read silently; log each (findings 2026-12-03-db-patterns C7) | Functional | 2 | Hub 03-12 20:03: was unqueued; group 6 tail |
| | 6 | OFA-B-462 | Warehouse switched off by configuration: an issue could still go out with blank client names; block it | Functional | 2 | Hub 03-12 20:03: was unqueued; group 6 tail |
| | 6 | OFA-F-308 | Owed after UAT 16: the O70 Board Parity Check (1440px) and the @review-O70 scenario, then Done | Functional | 3 | Hub 03-12 20:03: parity run needs Muhammed's go (morning 04-12); group 6 merges without it |

## Compliance (pointer: B-183 merged 03-12 (25d5be5e4); overnight: F-059 (group 3); REL-032 clock journeys wait on Muhammed's A/B)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 2 | REL-032 (time-travel flows) | UAT runbook: end-to-end critical-path journeys run on a local stack with the test clock, one per branch (month to month, quarantine, follow-ups, signing and expiry, month end and next start, ...); flow list to the hub first, then written | Docs | 5 | Muhammed 03-12; after the :4230 stack and Stage 8 |
| >> | 3 | COMPLIANCE-DASHBOARD-F-059 | Documents card and Account History's OFA PDF open in the tool's preview with the app's login (new relay client); with it, UAT runbook OFA Team 16.8 and Adviser 17.7 change Open document to Preview, and the month-cycle start-month and send-on-its-own steps take B-513/B-511's real labels | Functional | 5 | After UAT 16; after OFA-F-299/F-301; design row M90 (owed); overnight go 03-12 |
