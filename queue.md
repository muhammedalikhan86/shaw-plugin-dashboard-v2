# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.

Updated: 2026-12-03 11:10

## Hub

1. Speed round 2 (Muhammed, 02-12): UAT re-run 03-12 08:58-09:10, month 2027-01: FAIL but p95 31.3 → 5.0 s (report dist/load-test/ofa-f-274/2026-12-03-rerun). UAT cleaned (ExpectClean). ps diagnosing the rest. Next: second UAT release (Muhammed, 03-12) of ps group 1 (merged 2debfeea5) and Advisor F-183/F-189 after its built-app proof, needs Muhammed's push; then uat-refresh.ps1 for the normal register.
2. Telemetry collector (Muhammed, 02-12): traces of every flow with spans, stored in our own database, developer view in the portal; plan in `docs/stash/telemetry/2026-12-02-telemetry-plan.md`; triage with Muhammed first (viewer: own plugin or off the shelf), then overnight runs on Muhammed's account, Shell worker; not before the load-test re-run.
3. Production pilot (Luke, 02-12) = the first go-live (REL-016, REL-017 pilot load, REL-018, REL-035): chosen advisers plus Luke and the OFA Team, Exceptions check and basic functions; Adviser Dashboard on for pilot members; not waiting on the load test. Needs a new go-live load that picks only the pilot advisers' accounts with a select modal (shared accounts shown apart): API merged 02-12 (OFA-F-291/293/295); the dialog OFA-F-297 is built (PS G1, 7677cd399) and merges after the load test. Luke names the advisers.
4. Parity findings 03-12, merged (e4a91f055; all five components: shell 20, landing-page 7, portfolio-services 11, advisor-dashboard 14, compliance-dashboard 7): each owning worker runs Findings Intake after the UAT load test.
5. Speed round 2 scope: take the re-run's slow reads plus the Advisor item below; target every query under 1 s at the peak; numbers kept in docs/hub/speed-log.md (add each run's timings).
6. UAT 16 (Muhammed, 03-12; also OFA-F-290, ADVISOR-DASHBOARD-F-184 and OFA-F-141's product part): compliance G1 (design sync and row builds, B172 by Shell), the database-pattern sweep's fixes, ps group 2, Advisor group 2 (B-188 plus sweep items); all 50 sweep findings (Muhammed 03-12). Then the load test again.

### Waiting on others

1. Agility: create the DART type `OFAREN` (DART filing).
2. Lachlan: how to tell `OFACON` from `OFAREN` (Complii into DART group).
3. No owner yet: DART's open-a-document address, and whether staff have DART logins.

## Designer rows (not yet back)

| Board | Row | What the designer does | For | Status |
|---|---|---|---|---|
| OFA | O78 | The board's logIt stops putting the OFA Team's whole note on fields; the whole note shows only in Account History (OFA-F-244 ruling, 30-11) | OFA-B-429 | Not sent; next designer prompt |
| OFA | O79 | Settings board: the "Add a note" box sits 40px below the Reporting Configurations card at 1440 since O76 (OFA-B-384 board check fails) | OFA-B-384 | Not sent; next designer prompt |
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

## Shell (pointer: standing by)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | SHELL-B-259 | Portal search shows Adviser Dashboard's and PS's identical results with nothing saying which opens which; show the plugin's name on each result (found by ps, OFA-B-431) | Functional | 1 | Go 03-12; UAT 16; B172 joins after compliance's sync merges |
| >> | 1 | SHELL-B-260 (B172) | Pilots and Feature switches: History panel empty and could-not-be-read states (raise the item when the designer returns B172) | Functional | ?? | Muhammed 03-12: into the next UAT release after the designer draws it; waits on design row B172 |

| >> | 1 | SHELL-B-261, B-262, B-263 | Sweep Lows: Act As lookup cache, feature-switch pilot-names read, pilot endpoints 503 vs 500; plus plugin0's stale search comment | Functional | 2.5 | Muhammed 03-12: every sweep finding in UAT 16 |

| | X | SHELL-F-220 | Platform rule and helper: a bulk or multi-step operation opens one connection and passes it to the stores it calls (architecture contract + shared helper; each plugin adopts in its own item) | Functional | 5 | Muhammed 03-12: raise now, build after UAT 16 |

Next: the telemetry collector, after triage with Muhammed (Hub item 2).

## Portfolio Services (pointer: group 2, the load-test fixes, for UAT 16; Integration A go 03-12 11:45, then part B: stack is ps's from 11:44)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | 3 | OFA-F-141 | Correct a product, logged in the trail (Luke 03-12: option a); plus check every value still read live from the warehouse after intake and capture it at intake instead | Functional | 5 | Luke answered 03-12 (stash §6.50); after group 2; UAT 16 |
| >> | 2 | OFA-B-433 | Issue times out at 30 s (one month-wide transaction), 500 and roll back: long bulk timeout, timeout → 503, then the slow statement | Functional | 3 | P1; go 03-12 09:26, tier affected + LocalDB timing |
| >> | 2 | OFA-B-435 | Accept works out signatories one account at a time: move onto the set-based functions | Functional | 3 | P1; group 2 |
| >> | 2 | OFA-B-437 | Every save on a quarantined entry times out (scans AnswerVersion) | Functional | 3 | P1; group 2 |
| >> | 2 | OFA-B-439 | Review the answers read 36.5 s: parses answers twice, returns every version's text | Functional | 3 | P1; group 2 |
| >> | 2 | OFA-B-443 | advisor.usp_Answers_Save reads ~15,000 pages a call vs 60 for the register's save (routed from Advisor; register DB is PS's) | Functional | 3 | P1; group 2, routed 03-12 |
| >> | 2 | OFA-B-445 | Fix dbo.AnswersMissing itself (parses all twelve answers per question per entry), drop B-439's copy | Functional | 3 | P1; group 2, migration 0255 |
| >> | 2 | OFA-B-441 | Load-test harness submits after a failed save (the 120 × 409) | Functional | 1 | P2; group 2 |
| >> | 2 | OFA-B-429 | S20231 shows no "Enter the answers": quarantine and review-answers tests red | Functional | 2 | P2; group 2 |
| >> | 2 | OFA-B-431 | Portal search card title "Every renewal notice issued" missing (@OFA-F-243) | Functional | 1 | P2; group 2 |
| | 3 | Findings Intake | docs/portfolio-services/findings/2026-12-03-all.md | Functional | ?? | After group 2; UAT 16 |
| | 3 | OFA-B-447 | advisor.usp_ClientClosure_List takes a ClientClosureId (or a by-id read) for ADVISOR-DASHBOARD-B-196 | Functional | 2 | Routed 03-12; group 3; UAT 16 |
| | 3 | PS SQL sweep S1-S19 | The register SQL items of docs/portfolio-services/findings/2026-12-03-db-patterns.md, plus usp_Signatories_Save's ~1,200 reads | Functional | ?? | Muhammed 03-12: every sweep finding in UAT 16 |

Groups 1 and 2 ("Complii into DART") merged 2026-12-02. OFA-F-281 closed 02-12 (Get proven on UAT); the OFAREN type still waits on Agility; Lachlan to tell OFACON from OFAREN.

## Advisor (pointer: B-188, the bulk-save fix for UAT 16)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 2 | ADVISOR-DASHBOARD-B-188 | Advisor API bulk answer save: ~20 sequential saves on new connections, batch on one session; catch-all maps every SQL error to 503 (from the 03-12 load test) | Functional | 2 | P1; routed 03-12 09:26, after G1 merges; goes in UAT 16 |
| >> | 3 | ADVISOR-DASHBOARD-B-189 to B-196 | The 8 sweep items (B-189 dashboard tiles, B-190 shared 503 classifier and 11 write sites, B-191 to B-195; B-196 waits on ps's ClientClosureId read) | Functional | 14 | G2 go 03-12; UAT 16 |
| >> | 3 | ADVISOR-DASHBOARD-B-198 | Write dialogs show "This may have been saved. Refresh the page before you try again." on a timed-out write instead of "Try again" | Functional | 2 | G2, 03-12; UAT 16 |
| | 3 | ADVISOR-DASHBOARD-B-197 | Dashboard tiles batch the months (66 calls a load to ~12); B-189 ships the stop-gap (4 calls in sequence) | Functional | ?? | Waits on OFA-F-310 (PS2 group 3); UAT 16 |
| | 4 | ADVISOR-DASHBOARD-F-184 | Adviser share of OFA-F-290: the OFA Notification Form chooses consent format per holder; Show signatories on paper forms | Functional | 3 | Muhammed 03-12: after OFA-F-290 lands; UAT 16 |

## Portfolio Services 2 (pointer: OFA-F-290 as F-306 + F-308)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 2 | OFA-F-290 → OFA-F-306 | (a) DB + PS API: each holder's own consent format, per-holder paper upload, advisor surface field | Functional | 5 | Go 03-12; tell the hub when committed (F-184 waits); UAT 16 |
| >> | 2 | OFA-F-308 | (b) PS screen for OFA-F-290: row menu, both prepare dialogs, per-signatory upload, Signed column (O70) | Functional | 3 | Same run; UAT 16 |
| | 3 | OFA-F-310 | powerbi.GetBookNetNewMoneyByMonth (@Slots) and datawarehouse.GetBookAccountsByMonth (@Months), for ADVISOR-DASHBOARD-B-197 | Functional | 3 | Routed 03-12; migration 0271; UAT 16 |
| | 3 | PS C# sweep C1-C13 | The C# items of docs/portfolio-services/findings/2026-12-03-db-patterns.md (timeouts, one connection per entry, bulk accept per entry, blank client name on a timed-out read) | Functional | ?? | After F-290; UAT 16 |

## Compliance (pointer: the database-pattern findings)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 1 | COMPLIANCE-DASHBOARD-B-176 to B-181 | Sweep items: IsIssued from compliance.Cycle, long timeout for month-wide reads, 503 + Retry-After handler, Wording one query, History UNION ALL, Cull list note counts | Functional | 11 | Go 03-12; UAT 16 |
| | X | COMPLIANCE-DASHBOARD-B-182 | Signing and expiry confirmed-off read | Functional | ?? | Waits on OFA-B-449 (ps group 3, the event-type index); UAT 16 |
