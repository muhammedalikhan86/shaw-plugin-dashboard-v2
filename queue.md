# Worker queue

What is left, in order. Forward view only: anything finished or settled leaves this file (done work lives in its PMBook, rulings in `docs/hub/rulings.md`).
**>>** = being worked on now; **ready** (grey) = grouped and ready, starts when Muhammed says go. Grp = group, lowest runs first; X = waiting, grouped once it is free.

Updated: 2026-12-16 18:20

## Hub

| # | Item | Owner | Status / depends on |
|---|---|---|---|
| 11 | Stack in the hub checkout (main) for Muhammed's own checks | hub | Up 16-12 for his testing |
| 12 | Tranche closeout of every component, after the UAT 26 deploy: archive, compact and rewrite superseded sections (plugin-idea-triage Closeout, steps 3-8a); Muhammed reviews the architecture rewrites | each worker | After UAT 26 is deployed |
| 13 | Graph rebuild owed list: run once a day or when a worker's queue empties | hub | None owed |
| 15 | Correct an issue (OFA-F-490), Muhammed 16-12: editable only Salutation, Nominated Reference Date, Payment Frequency, Note (required, named Note), ASF of renewal platforms, add platforms present on the S-Account (empty ASF, editable), signatory emails from DART (names locked). Screenshot docs/design/screenshots/2026-12-16-correct-an-issue.png | ps | Designer O190 sent 16-12; ps OFA-B-759 (G7) builds after the sync |
| 16 | Triage: greeting for mixed paper and electronic signers (sent vs Prepare) | hub | Muhammed needs examples |
| 20 | Bug (Adviser test 16-12): notification form signer email drop-down lists every signer emails; show only that signer own DART emails (one email = one option). Check the Portfolio Services signer email pickers for the same fault. Screenshot docs/design/screenshots/2026-12-16-signer-emails.png | advisor | ADVISOR-DASHBOARD-B-266 built (advisor G6); merges right after ps G5 |
| 21 | One shared multi-pick picker component (Material-built), extracted from the Adviser picker on the Advisor Dashboard Portfolio page (today inline in apps/advisor-dashboard/src/app/controls/dashboard-controls.html) into libs/table-tools; the Adviser picker and every value filter on every table in every app use it; callers only pass values and read the selection. Closed: outlined field such as Status: All 6. Open: search box always (placeholder Search <filter name>), Select all with N of N, tick list, scroll. Optional footer input: the Adviser picker keeps its line, value filters have none. Designer, then build. Screenshot docs/design/screenshots/2026-12-16-value-filter-picker.png At test hand-back, list every screen and table where the picker appears (Muhammed 16-12). | shell, then advisor and ps2 | Designer O184 sent 16-12; SHELL-F-297 (shell G6), then ADVISOR-DASHBOARD-F-234 (advisor G7) and OFA-F-504 (ps2 G9) |
| 22 | Bug (PS test 16-12): Overview Days to Expiry Date card draws an extra left text link (the count and Expired, fee not yet confirmed off) that squeezes the bands and makes the cards taller than Client closures. Build to the board (screenshot docs/design/screenshots/2026-12-16-overview-cards-board.png): bands full width, no left link; the Expired band press still opens the Expired report | ps | OFA-B-739 in ps G5, Integration since 12:52 |
| 23 | No text under any chip in any table in any app (it makes rows taller): who and when goes into the chip tooltip (person · date time). Starts with Exceptions, every tab. Designer fixes every board and stops drawing it. Screenshot docs/design/screenshots/2026-12-16-terminated-chips.png | each owning worker | Designer O183 sent 16-12; OFA-B-741 (ps G5), OFA-F-500 (ps2 G8), ADVISOR-DASHBOARD-F-235 (advisor G7), SHELL-F-298 (shell G6); compliance to raise |
| 24 | PS test 16-12: Add or Update Master dialog order S-Account, Product, Master status, Payment frequency, Reference Date or Termination date, Initial OFA commencement date, Note (master status drives the rest); remove the hints Suggestions follow the platform... and For accounts that came across from the master spreadsheet...; no scrollbar in any master status state (cut padding, not fields; screenshot docs/design/screenshots/2026-12-16-master-dialog-scroll.png) | ps | Designer O187 sent 16-12; OFA-B-755 (ps G7) |
| 25 | PS test 16-12: every email-preview dialog in every app (first: No OFA Send to the adviser): wider, so the dialog never scrolls; a long email scrolls inside its own box. Screenshot docs/design/screenshots/2026-12-16-send-to-adviser.png | ps, advisor | O188 sent 16-12; O198 (the other five windows) sent 16-12; OFA-B-757 and OFA-B-765 (ps G7), ADVISOR-DASHBOARD-F-237 (advisor G7) |
| 26 | Shell bug (test 16-12): a removed feature switch must leave no trace. Feature switches page shows No longer declared for 10 removed switches (advisor-dashboard.alwaysoneditors, 8 portfolio-services.emailsender children, shell.actas.testaccounts). Delete their rows from dbo.FeatureSwitches in every environment (a migration), and drop the No longer declared mark; keep the change history. | shell | SHELL-B-316 with SHELL-B-317 (morning reminder and end of day move) in shell G5, building |
| 27 | PS test 16-12 Outbox (OFA-F-473): (a) bug: Edit the email shows the raw HTML and styles of the email, not the formatted text; (b) layout: no hold sentence, filters in a dialog, card keeps only To, CC, Edit the email and Save, body scrolls alone. Screenshot docs/design/screenshots/2026-12-16-outbox-edit-email.png | ps | (a) OFA-B-751 in ps G5, Integration since 12:52; (b) O195 sent 16-12, OFA-B-761 (ps G7) |
| 28 | After every designer sync: a comparison page, board and app screenshots side by side per changed screen (1440 x 900), each pair marked Build this or Design needs correction with a comment; only Build this pairs go to the workers, corrections go into the next designer prompt (Muhammed 16-12) | hub | Sync of round 2026-12-16 running; page next |
| 29 | Compliance: raise and build O183 (no text under chips), O184 (shared picker) and O193 (Note) in the Compliance Dashboard | hub, then compliance | Open the compliance worker after the sync |


### Backlog (unscheduled)

| # | Item | Owner | Status / depends on |
|---|---|---|---|
| 1 | Speed round 2: the slow reads left from the 03-12 UAT re-run (p95 5.0 s); every query under 1 s at the peak (docs/hub/speed-log.md) | hub | On hold |
| 2 | Telemetry collector (`docs/stash/telemetry/2026-12-02-telemetry-plan.md`) | Muhammed | On hold; triage first |
| 3 | Production pilot: deploy to production at function complete (UAT 26), then onboard a few users and accounts (REL-016, REL-017, REL-018, REL-035) | Muhammed | Luke names the advisers |
| 4 | Parity findings of 03-12, all five components: Findings Intake by each owner | workers | On hold |
| 5 | Onboarding 1a | hub | On hold |
| 6 | How to tell `OFACON` from `OFAREN` (Complii into DART group) | Lachlan | Waiting on Lachlan |
| 7 | Load tests on UAT 25: the preliminary application load test, then the UAT load test (blocks go-live) | hub | Cancelled by Muhammed 14-12 (tokens); waits for his word |


## Release plan

**UAT 26**
0. On main: SHELL-F-280 Refresh keeps the plugin page you were on (every plugin) (6919ac143); SHELL-F-279 status cards open expanded and keep each user's fold (6919ac143); SHELL-F-278 Events Board setting opens the Events tab (6919ac143); SHELL-F-277 Plugin health card with scrolling hover cards; SHELL-F-275 (8ab97e519); OFA-F-464 OFA notification form CAT questions (c54b38d3b); OFA-B-731 salutation changes show on both sides (Adviser greeting in (c54b38d3b); OFA-F-459 Settings as one card with four tabs (aacfe6a7e); OFA-F-481 a refresh keeps the counter list and Settings tab (with (aacfe6a7e); OFA-B-729 Outbox selects and counts only emails that will go (HEAD); OFA-F-461 delete the Account lookup page and its code (HEAD); OFA-F-457 Audit log rework with entry dialog and searchable filters (HEAD); OFA-B-730 PS Audit log filter dialog adopts the shell table-tools fix (HEAD); SHELL-F-284 Developer page tabs: Feature switches and Pilots (bed563c17); SHELL-B-315 Toolkit filter chip outlined, Clear filters neutral (bed563c17); SHELL-F-282 Developer page activity card with three tabs (bed563c17); SHELL-F-283 Developer page activity card with three tabs (bed563c17); SHELL-F-286 Plugin Context: optional navigateToShellPage (bed563c17); LANDING-PAGE-F-007 landing page for the development team (bed563c17); LANDING-PAGE-F-008 landing page for the development team (bed563c17); LANDING-PAGE-F-009 landing page for the development team (bed563c17); ADVISOR-DASHBOARD-F-223 OFA notification form asks the CAT 1 or CAT 2 questions by (HEAD); ADVISOR-DASHBOARD-B-261 Back Office Requests S-Account on one line (HEAD); SHELL-F-285 Toolkit multi-pick drop-down with search, Select all, Add (06fe2e3dd); ADVISOR-DASHBOARD-F-226 OFA Notification Form in the by-hand window layout with all (e2e0a5808); OFA-F-467 Exceptions report wording, Status column (960b217ba); OFA-F-469 Add or Update Master dialog (960b217ba); OFA-F-471 Terminated tab lists only accounts charged after termination (960b217ba); OFA-F-465 prior months exceptions test data in the day-one seed (960b217ba); OFA-B-723 arrangement record widths and folded Renewal tracker band (ed52e8ccb); OFA-B-725 Renewal tracker cancelled request shows Cancelled (ed52e8ccb); OFA-F-485 Applied filters as chips inside the table card (Overview (ed52e8ccb); OFA-F-475 Renewal tracker: preview signed and paper copies (ed52e8ccb); OFA-F-477 Renewal tracker: one correction screen for every renewal (ed52e8ccb); COMPLIANCE-DASHBOARD-F-078 (498cfcd74); COMPLIANCE-DASHBOARD-F-079 (498cfcd74); SHELL-F-281 Home cards carry an optional min/max grid size; LANDING-PAGE-F-005 Personalise Home: add, remove and move cards, saved per user; LANDING-PAGE-F-006 Personalise Home: resize a card within its min/max; SHELL-F-287 Act As test accounts off in Production by code; SHELL-F-288 Release runbook 5.1.4 lists the nine missing switches; SHELL-F-289 Held test lines and ps2 G3; ADVISOR-DASHBOARD-B-262 Initial OFA form: Reference Date and Payment frequency (5b83dbab3); ADVISOR-DASHBOARD-B-263 S20114 greeting test steps read input values (5b83dbab3); ADVISOR-DASHBOARD-F-230 History title for a corrected renewal notice (5b83dbab3); ADVISOR-DASHBOARD-F-231 Housekeeping: always-on switch removed, dead card (5b83dbab3); SHELL-F-290 Table value filters multi-pick by default (127cb026b); SHELL-F-291 Filter chip says its filter and value count to screen (127cb026b); SHELL-F-293 (127cb026b); OFA-F-470 Adviser form Save/Send with several platform accounts (row (c6914b9d8); OFA-F-466 Send refuses incomplete service answers (after the Adviser (c6914b9d8); OFA-F-468 Audit log multi-pick drop-downs with search (c6914b9d8); OFA-B-734 Outbox tick box name and filled bulk buttons (c6914b9d8); OFA-B-736 Adviser tracker cancelled renewal read (database) (c6914b9d8); OFA-F-476 Adviser read: latest DART SOA per S-Account (c6914b9d8); OFA-F-478 Adviser read: signer emails per S-Account (c6914b9d8); OFA-F-482 Initial OFA read returns the platform accounts list (c6914b9d8); OFA-F-491 Separate Initial OFAs (c6914b9d8); OFA-F-489 Overview: add an OFA by hand with its master status (c6914b9d8); OFA-F-480 Audit log filter in the board layout (c6914b9d8); OFA-F-484 Correct an issue: Client Information and Account (c6914b9d8); OFA-F-486 Keep How the client signs and Salutation on the master for (c6914b9d8); OFA-B-738 Tracker overflow with a signatory row open (16e63f3b8); OFA-B-742 Audit log duplicate styles (16e63f3b8); OFA-B-744 Renewal tracker soon date lost its error colour (16e63f3b8); OFA-F-488 Retire the old add-by-hand endpoint (16e63f3b8); OFA-F-472; OFA-B-746 Renewal tracker expanded rows line up with their columns (841379299); SHELL-F-295 Status cards open closed on a first visit (5b6a25d39); SHELL-F-296 Shared test step drives the multi-pick list (5b6a25d39); OFA-F-479 confirm a client closure fee off from the Overview closures (5b675632f); OFA-B-727 Expired report lists expired OFAs only (5b675632f); OFA-B-735 Confirming an expired account fee off keeps it in Confirmed (5b675632f); OFA-F-483 Overview bar bands: expired fee not confirmed off (5b675632f); OFA-F-473 Outbox: edit an email subject and body before sending (5b675632f); OFA-F-463 Overview cards open expanded and keep each user's fold (5b675632f); OFA-B-733 Record links keep the sidebar item and page on refresh (5b675632f); OFA-F-487 Settings: PS amends the insurance platform list (5b675632f); SHELL-F-294 e2e Overview count mock gets expired and feeMarkedOff (276f553ef); OFA-F-497 Exceptions Terminated chips and texts (f6a5225af); OFA-F-499 No OFA Send to the adviser shows the real email (O173) (f6a5225af); OFA-F-501 Drop the 11 email switches a job switch already guards (f6a5225af); ADVISOR-DASHBOARD-F-227 ships in UAT 26 with advisor G4 (queuecheck misreads merge (20b7448b5); ADVISOR-DASHBOARD-F-228 SOA eye on the Initial OFA form, greyed when no SOA (20b7448b5); ADVISOR-DASHBOARD-F-229 Signer email pick-list (20b7448b5); ADVISOR-DASHBOARD-B-264 Service questions card scrolls: tighten padding (20b7448b5); ADVISOR-DASHBOARD-F-232 Advisor tables switch on multi-pick value filters (20b7448b5); ADVISOR-DASHBOARD-F-233 Adviser status cards open closed on a first visit (20b7448b5); OFA-F-490 Correct an issue becomes an edit-and-re-issue dialog (06df7094e); OFA-F-492 PS add dialogs lose How the client signs and Salutation (06df7094e); OFA-F-494 PS add dialogs fixed size (06df7094e); OFA-F-474 Retire the old tracker correction routes (06df7094e); OFA-B-750 Initial OFA prepare dialog shows the greeting the API sends (06df7094e); ADVISOR-DASHBOARD-B-265 (52fee1851); OFA-F-509 Expired band shows the Expired report in place of the (cd98e1a44); OFA-F-511 PS tables switch on multi-pick value filters (cd98e1a44); OFA-F-495 Page search says Import data, plus clean-ups (cd98e1a44); OFA-B-737 (cd98e1a44); SHELL-B-316 Removed feature switches leave no trace (cc7120f75); SHELL-B-317 Morning reminder and end of day switches move to their job (cc7120f75); OFA-B-739 Overview Days to Expiry card built to the board (013625b77); OFA-B-741 Exceptions chips: who and when in the tooltip (013625b77); OFA-B-743 Signer emails: own DART email only (013625b77); OFA-B-749 Download to print and sign refused when the Initial OFA has (013625b77); OFA-B-751 Outbox Edit the email shows the raw HTML (013625b77); ADVISOR-DASHBOARD-B-266 Notification form: each signer offered only their own email (c66df6482); OFA-B-745 Server refuses send and accept when a signer has no own (dd76827fc); OFA-B-747 Resend offers only the signer own email (dd76827fc); OFA-B-767 Initial OFA: signer with no own email accepted and sent to (dd76827fc); SHELL-F-297 One shared multi-pick picker for every value filter (O184) (0593a19b2); SHELL-F-298 No text under any chip in shell tables (O183) (0593a19b2); SHELL-F-299 Every note box labelled Note (O193) (0593a19b2).
1. The last release before production (function complete); release when Muhammed says go.
17. ps (hub 14-12): Status column
25. ps (hub 14-12): (Adviser
26. shell (hub 14-12): (every
31. shell (hub 14-12): remove and move cards
37. ps2 (hub 14-12): (after
50. ps2 (hub 15-12): (database)
52. ps (hub 15-12): plus clean-ups
59. shell (hub 15-12): SHELL-F-292 Table filter dialog: full-row drop-down and
63. advisor (hub 15-12): dead card
68. advisor (hub 15-12): Service questions and notes tab still scrolls: tighten the gaps between question, notes and Add attachments (not the questions), raise at the G4 go
77. ps (hub 15-12): OFA-F-493 faster ArrangementEvent writes, p95 under 2 s
86. ps (hub 16-12): OFA-B-753 Platform-account step by hand requires the
88. ps (hub 16-12): OFA-B-755 Add or Update Master order, no hint, no top text
89. ps (hub 16-12): OFA-B-757 Send to the adviser dialog wider
90. ps (hub 16-12): OFA-B-759 Correct an issue: only six things change (O190)
91. ps (hub 16-12): OFA-B-761 Outbox layout: filters in a dialog
92. ps (hub 16-12): OFA-B-763 Cycle rules footer sentence into the info tip
93. advisor (hub 16-12): ADVISOR-DASHBOARD-F-234 Every value filter on the shared picker (O184)
94. advisor (hub 16-12): ADVISOR-DASHBOARD-F-235 No text under any chip in advisor tables (O183)
95. advisor (hub 16-12): ADVISOR-DASHBOARD-F-236 Every note box labelled Note (O193)
98. shell (hub 16-12): (O183)
99. shell (hub 16-12): (O193)
100. ps (hub 16-12): OFA-B-765 Email-preview windows wide, no scroll (O198)
101. advisor (hub 16-12): ADVISOR-DASHBOARD-F-237 Email-preview windows wide, no scroll (O198)
102. ps2 (hub 16-12): OFA-F-496 Add an OFA by hand order (O191)
103. ps2 (hub 16-12): OFA-F-498 Add an Initial OFA by hand
104. ps2 (hub 16-12): OFA-F-500 No text under chips in PS tables (O183)
105. ps2 (hub 16-12): OFA-F-502 Every note box reads Note (O193)
106. ps2 (hub 16-12): OFA-F-504 Every PS value filter on the shared picker (O184)
107. advisor (hub 16-12): ADVISOR-DASHBOARD-B-267 Resend Pick another email
108. ps2 (hub 16-12): OFA-F-506 One Download item and window on every Initial OFA
109. advisor (hub 16-12): ADVISOR-DASHBOARD-B-268 Questionnaire pre-picks own email after
110. advisor (hub 16-12): ADVISOR-DASHBOARD-B-269 Initial OFA form: signer with no own email no
112. ps2 (hub 16-12): OFA-F-508 Add an Initial OFA by hand text matches the
113. advisor (hub 16-12): ADVISOR-DASHBOARD-F-238 Attachment control is the icon alone on every
114. advisor (hub 16-12): ADVISOR-DASHBOARD-F-239 Notification Form checked on a 4+ holder account
115. shell (hub 16-12): SHELL-B-318 Tests that find repo files by a fixed folder depth
116. ps (hub 16-12): OFA-B-769 Overview: smaller gap
117. ps (hub 16-12): OFA-B-771 Attachment icon alone on every PS screen
118. ps (hub 16-12): OFA-B-773 Test account with 4+ holders for the Notification
119. shell (hub 16-12): SHELL-F-300 Shell Logs and Events filters pick several values
120. ps (hub 16-12): OFA-B-775 Re-sync PS business features to the 16-12 boards
121. ps (hub 16-12): OFA-F-513 Adviser fee step, PS side
122. advisor (hub 16-12): ADVISOR-DASHBOARD-F-241 Adviser fee step: Fee needed chip and badge
123. shell (hub 16-12): SHELL-F-301 Every boxed field 40px tall, was 48px, every app
124. ps (hub 16-12): OFA-B-777 Outbox remembers who changed an email address and
125. advisor (hub 16-12): ADVISOR-DASHBOARD-B-270 Questionnaire Excel export makes the same

## Designer rows (out with the designer)

Sync when the designer says done.

| Row | Item | For | Status |
|---|---|---|---|
| O182 | Overview foldable cards drawn closed on a first visit (OFA-F-463) | ps | Open |
| O183 | No text under any table chip, every app; line into the tooltip | ps | Sent 16-12; sync running |
| O184 | Every table value filter is the Adviser picker, every app | shell | Sent 16-12; sync running |
| O185 | Add an Initial OFA by hand text matches the window | ps | Sent 16-12; sync running |
| O186 | Notification form greeting follows the build | advisor | Sent 16-12; sync running |
| O187 | Add or Update Master order, no hint, no top text, never scrolls | ps | Sent 16-12; sync running |
| O188 | Send to the adviser dialog wider, never scrolls; email scrolls in its box | ps | Sent 16-12; sync running |
| O189 | Exceptions statuses drawn as words become chips (Form requested, Sent to the Adviser, follow-up steps), who and when in tooltips; next round | ps | Sent 16-12; sync running |
| O190 | Correct an issue redrawn, only six things change | ps | Sent 16-12; sync running |
| O191 | Add an OFA by hand: Master status first, then Add a platform account, then the list | ps | Sent 16-12; sync running |
| O192 | Add an Initial OFA by hand: Add a platform account above the list | ps | Sent 16-12; sync running |
| O193 | Note box labelled Note everywhere, every app | ps | Sent 16-12; sync running |
| O195 | Outbox: filters in a dialog, no hold sentence, lean email card, body scrolls | ps | Sent 16-12; sync running |
| O196 | Platform-account step asks for the estimated fee, required | ps | Sent 16-12; sync running |
| O197 | Cycle rules footers line up; third category sentence into the info tip | ps | Sent 16-12; sync running |
| B229 | Shell board: remove the No longer declared chip (SHELL-B-316) | shell | Shell writes it at B-316 Finalization; next round |
| O198 | Every email-preview window wide, no scroll | ps | Sent 16-12 |
| O199 | Outbox Edit the email: board shows the formatted email (OFA-B-751) | ps | Next round |
| O200 | Next round: Initial OFAs one Download item and window for every row; no fee basis, tick or attachments; salutation editable | ps2 | Open |
| O201 | Next round: board chip colours follow the app rule | ps | Open |
| B230 | Next round: Adviser board dialogs draw the attachment icon alone (ADVISOR-DASHBOARD-F-238) | advisor | Open |
| O202 | Next round: remove the ASF estimated field from both by-hand boards (OFA-B-753) | ps2 | Open |

## Go-live (Maintenance and Fixes, hub-owned)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | 1 | REL-012 | UAT: End sweep on main before go-live | Cosmetic | 3 | On hold; D-04 (PS sweep list picks) waits on Muhammed |
| | 2 | REL-013 | PROD: Live settings filled in | Functional | 2 | The rest at the live release |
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
| | X | REL-039 | Later: plan item 15: during the dry run, portal figures checked against the source system for 3 to 5 production accounts | Functional | ?? | Raised 07-12 |
| | X | REL-040 | Later: plan item 19: backups: one restore test; the SQL Agent jobs scripted for DB2 | Functional | ?? | Raised 07-12 |
| | X | REL-046 | Later: plan item 32: UAT exit criteria: all UAT 20 test cases pass, no open critical or high bugs, a sign-off period with Nick's and Luke's sign-off. Ambiguous: the period's length | Functional | 0 | Raised 07-12 |
| | X | REL-048 | Later: go-live check: Sync fees tested on production once deployed (UAT refuses the job, OFA-F-323) | Functional | 1 | Raised 07-12; after REL-016; Muhammed |
| | X | REL-024 | HK: Handover: training, user documents, sign-off | Functional | ?? | Unsized |
| | X | REL-052 | Later: Function complete: UAT 26 released | Functional | 0 | Raised 14-12 |
| | X | REL-050 | Later: UAT 25 load test results accepted | Functional | 0 | Raised 14-12 |
| | X | REL-051 | Later: Remaining risks accepted and signed off | Functional | 0 | Raised 14-12 |
| | X | REL-053 | Later: HK: Run the full code review | Functional | ?? | Raised 14-12 |

## Shell (pointer: ready: group 4/7/8 (SHELL-F-292, SHELL-B-318, SHELL-F-300))

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| ready | 4 | SHELL-F-292 | UAT 26: Table filter dialog: full-row drop-down and heading-less date range, opt-in | Functional | ?? | shell / released from hold (hub 16-12): done 15-12 |
| ready | 7 | SHELL-B-318 | UAT 26: Tests that find repo files by a fixed folder depth | Functional | 2 | shell / ready, group 7 (hub 16-12); tier: affected |
| ready | 8 | SHELL-F-300 | UAT 26: Shell Logs and Events filters pick several values (API and client) | Functional | 3 | shell / ready, group 8 (hub 16-12); tier: affected |
| | 7 | SHELL-F-301 | UAT 26: Every boxed field 40px tall, was 48px, every app | Functional | 3 | shell / Raised 16-12 |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| | X | SHELL-F-302 | Later: Tables can hide their search box (showSearch) | Functional | 1 | shell / Raised 16-12 |

## Portfolio Services (pointer: group 7: OFA-B-755, OFA-B-757, OFA-B-759, OFA-B-761, OFA-B-763, OFA-B-765, OFA-B-769, OFA-B-771, OFA-B-773, OFA-B-775 building since 17:13; next: group 8)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 7 | OFA-B-755 | UAT 26: Add or Update Master order, no hint, no top text, never scrolls (O187) | Functional | 2 | ps / building since 17:13; tier: affected |
| >> | 7 | OFA-B-757 | UAT 26: Send to the adviser dialog wider, email scrolls in its box (O188) | Functional | 2 | ps / go given (hub 16-12); tier: affected |
| >> | 7 | OFA-B-759 | UAT 26: Correct an issue: only six things change (O190) | Functional | 5 | ps / go given (hub 16-12); tier: affected |
| >> | 7 | OFA-B-761 | UAT 26: Outbox layout: filters in a dialog, lean card (O195) | Functional | 3 | ps / go given (hub 16-12); tier: affected |
| >> | 7 | OFA-B-763 | UAT 26: Cycle rules footer sentence into the info tip (O197) | Functional | 1 | ps / go given (hub 16-12); tier: affected |
| >> | 7 | OFA-B-765 | UAT 26: Email-preview windows wide, no scroll (O198) | Functional | 2 | ps / go given (hub 16-12); tier: affected |
| >> | 7 | OFA-B-769 | UAT 26: Overview: smaller gap, Needs attention links on one line (O182) | Functional | 2 | ps / go given (hub 16-12); tier: affected |
| >> | 7 | OFA-B-771 | UAT 26: Attachment icon alone on every PS screen; SOA icon centred (O185) | Functional | 3 | ps / go given (hub 16-12); tier: affected |
| >> | 7 | OFA-B-773 | UAT 26: Test account with 4+ holders for the Notification Form (O186) | Functional | 2 | ps / go given (hub 16-12); tier: affected |
| >> | 7 | OFA-B-775 | UAT 26: Re-sync PS business features to the 16-12 boards | Functional | ?? | ps / go given (hub 16-12); tier: affected |
| ready | 8 | OFA-F-513 | UAT 26: Adviser fee step, PS side: by-hand Initial OFA writes an AskedByOfaTeam form; fee flows back | Functional | 5 | ps / ready, group 8 (hub 16-12); tier: affected |
| | 8 | OFA-B-777 | UAT 26: Outbox remembers who changed an email address and what it was | Functional | 3 | ps / Raised 16-12 |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

## Portfolio Services 2 (pointer: group 7/8: OFA-F-493, OFA-F-506, OFA-F-496, OFA-F-498, OFA-F-500, OFA-F-502, OFA-F-508, OFA-B-753 Integration since 18:08 (affected); next: group 9)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 7 | OFA-F-493 | UAT 26: PERF: faster ArrangementEvent writes, p95 under 2 s | Functional | 5 | ps2 / Integration since 18:08 (affected) |
| >> | 8 | OFA-F-506 | UAT 26: One Download item and window on every Initial OFA row; salutation editable | Functional | 3 | ps2 / Integration since 18:08 (affected) |
| >> | 8 | OFA-F-496 | UAT 26: Add an OFA by hand order (O191) | Functional | 2 | ps2 / Integration since 18:08 (affected) |
| >> | 8 | OFA-F-498 | UAT 26: Add an Initial OFA by hand: Add a platform account above the list (O192) | Functional | 1 | ps2 / Integration since 18:08 (affected) |
| >> | 8 | OFA-F-500 | UAT 26: No text under chips in PS tables (O183) | Functional | 3 | ps2 / Integration since 18:08 (affected) |
| >> | 8 | OFA-F-502 | UAT 26: Every note box reads Note (O193) | Functional | 5 | ps2 / Integration since 18:08 (affected) |
| >> | 8 | OFA-F-508 | UAT 26: Add an Initial OFA by hand text matches the window (O185) | Functional | 1 | ps2 / Integration since 18:08 (affected) |
| >> | 8 | OFA-B-753 | UAT 26: Platform-account step by hand requires the estimated fee | Functional | 3 | ps2 / Integration since 18:08 (affected) |
| ready | 9 | OFA-F-504 | UAT 26: Every PS value filter on the shared picker (O184) | Functional | 3 | ps2 / ready, group 9 (hub 16-12); tier: affected |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| held | X | OFA-B-748 | Later: Adviser submit waits on an accept for another account (signatories check) | Functional | ?? | ps2 / held (hub 15-12): Muhammed morning triage: locking change in a submit path |

## Advisor (pointer: group 7/8: ADVISOR-DASHBOARD-F-235, ADVISOR-DASHBOARD-F-236, ADVISOR-DASHBOARD-F-237, ADVISOR-DASHBOARD-F-238, ADVISOR-DASHBOARD-B-267 built, waiting merge 75f622604; next: group 9)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| >> | 7 | ADVISOR-DASHBOARD-F-235 | UAT 26: No text under any chip in advisor tables (O183) | Functional | 2 | advisor / built, waiting merge 75f622604 |
| >> | 7 | ADVISOR-DASHBOARD-F-236 | UAT 26: Every note box labelled Note (O193) | Functional | 1 | advisor / built, waiting merge 75f622604 |
| >> | 7 | ADVISOR-DASHBOARD-F-237 | UAT 26: Email-preview windows wide, no scroll (O198) | Functional | 2 | advisor / built, waiting merge 75f622604 |
| >> | 7 | ADVISOR-DASHBOARD-F-238 | UAT 26: Attachment control is the icon alone on every Adviser screen (O185) | Functional | 1 | advisor / built, waiting merge 75f622604 |
| >> | 8 | ADVISOR-DASHBOARD-B-267 | UAT 26: Resend Pick another email: ask Back Office and block on an empty list | Functional | 2 | advisor / building since 17:36; tier: affected |
| ready | 8 | ADVISOR-DASHBOARD-B-268 | UAT 26: Questionnaire pre-picks own email; shows server refusal words | Functional | 2 | advisor / ready, group 8 (hub 16-12); tier: affected |
| ready | 8 | ADVISOR-DASHBOARD-B-269 | UAT 26: Initial OFA form: signer with no own email no longer blocks sending; goes to OFA inbox (needs a PS item) | Functional | 2 | advisor / ready, group 8 (hub 16-12); tier: affected |
| ready | 9 | ADVISOR-DASHBOARD-F-234 | UAT 26: Every value filter on the shared picker (O184) | Functional | 3 | advisor / ready, group 9 (hub 16-12); tier: affected |
| ready | 9 | ADVISOR-DASHBOARD-F-239 | UAT 26: Notification Form checked on a 4+ holder account (O186; needs a PS seed item) | Functional | 1 | advisor / ready, group 9 (hub 16-12); tier: affected |
| ready | 10 | ADVISOR-DASHBOARD-F-241 | UAT 26: Adviser fee step: Fee needed chip and badge; fee typed in the form (after OFA-F-513) | Functional | 2 | advisor / ready, group 10 (hub 16-12); tier: affected |
| | 8 | ADVISOR-DASHBOARD-B-270 | UAT 26: Questionnaire Excel export makes the same own-email pick as the screen | Functional | 1 | advisor / Raised 16-12 |

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
| held | X | ADVISOR-DASHBOARD-F-240 | Later: Renewal tracker Add a note as the board draws it (State Managers, earlier notes, no Who sees it) | Functional | 2 | advisor / held (hub 16-12): waiting on Muhammed |

## Compliance (pointer: idle)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|

### Backlog (unscheduled)

| # | Grp | ID | Item | Category | Size | Status |
|---|---|---|---|---|---|---|
