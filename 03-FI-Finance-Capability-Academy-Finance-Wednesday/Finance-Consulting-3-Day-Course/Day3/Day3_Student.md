# Day 3: Concepts 4-6, Journey, Connect the Dots: student slides and timings

*Finance Consulting: Deliver SAP S/4HANA Finance from Discover to Hypercare*

Total running time: about 62:30. Times are suggested, from each video's planned length.

## Video 1 · D3V1 Concept 4: Realize: Integrate and Migrate Data (13:30, starts at 00:00 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:35 | Opening | A new ledger is only as good as the opening balances you load into it. |
| 00:35-01:20 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:20-01:55 | Today's concept: Realize: Integrate and Migrate Data | Plan integrations and balance loads, run mock loads and reconcile. |
| 01:55-04:00 | What is it? | Integration connects S/4HANA Finance to banks, payroll, tax, logistics and other ERPs, using standard interfaces and SAP Integration Suite. / Data migration moves the opening position into the new system: general ledger balances, open payables and receivables, and fixed assets. / You load with the SAP S/4HANA Migration Cockpit in mock cycles and reconcile after every load. |
| 04:00-05:20 | Why is it important? | Opening balances that don't tie break trust on day one, and open items on the wrong account break the first payment run. / Mock loads and reconciliation find problems in month three instead of go-live week. |
| 05:20-07:00 | A pattern you'll meet | In the first mock load, open receivables don't tie to the legacy control account. / The cause is old customer credit balances parked in a suspense account. / Found in mock load one, it was cleaned up in the source instead of explained to auditors after go-live. |
| 07:00-08:30 | Benefits of doing it right | Opening balances that tie to the cent on day one / Subledgers that agree with the general ledger / Bank, payroll and tax interfaces proven end to end before go-live / A repeatable load plan for the next company code or country |
| 08:30-10:10 | In your stream and sector | The classic finance paths are bank statements and payment files, payroll postings, procurement and sales postings, and tax reporting through SAP Document and Reporting Compliance. / Groups with several ERPs often add central finance. / Energy and Materials add asset-heavy loads; Financial Services adds regulatory feeds. |
| 10:10-11:20 | Your template: Balance Load and Integration Plan | List every data object and interface, then track each mock cycle and its reconciliation result. / Columns: Object / interface, Source, Target, Tool or template, Mock 1 result, Mock 2 result, Reconciled by |
| 11:20-12:30 | Reflect | Write down one balance or open item you'd check in your client's legacy data before the first load. |
| 12:30-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 2 · D3V2 Concept 5: Test: Prove It Works Before Anyone Depends on It (13:30, starts at 13:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:35 | Opening | Hope isn't a test strategy, and it definitely isn't a close strategy. |
| 00:35-01:20 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:20-01:55 | Today's concept: Test: Prove It Works Before Anyone Depends on It | Test strategy, scripts, SIT, UAT, close test and defect triage. |
| 01:55-04:10 | What is it? | Testing proves the solution meets the agreed requirements. / A test strategy sets the levels: unit tests for each setting, system integration testing across interfaces, user acceptance testing by the finance team, a full period-end close test, and regression after fixes. / Test scripts trace back to backlog IDs, and defects are logged, prioritised and fixed in a daily triage. |
| 04:10-05:15 | Why is it important? | Untested scenarios become production incidents, and in finance that means wrong payments, misstated balances or a close that slips. / User acceptance testing is also finance's evidence-based sign-off. |
| 05:15-07:15 | A pattern you'll meet | A team tests postings thoroughly but never runs a full month-end close in the test system. / The first real close finds that foreign currency revaluation posts to the wrong accounts and the accruals don't reverse. / A close test traced to the backlog would have shown that those requirements had no test. |
| 07:15-08:30 | Benefits of doing it right | Every requirement traced to a passed test / Defects found and fixed before finance users see them / Sign-off based on evidence, which auditors respect / A regression pack you reuse after every release |
| 08:30-09:45 | In your stream and sector | Treasury needs payment and statement files tested with each bank. / Tax needs e-invoices and statutory reports tested per country. / Asset Accounting needs a depreciation run tested. / Financial Services needs test evidence auditors accept. |
| 09:45-11:05 | Your template: Test Script Pack and Defect Log | Write one script per scenario with the expected posting, then log every defect with a severity and an owner. / Columns: Script ID, Backlog ID, Scenario, Steps, Expected posting / result, Pass / Fail, Defect ID |
| 11:05-12:15 | Reflect | Write down one period-end step from your stream that you think most teams forget to test. |
| 12:15-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 3 · D3V3 Concept 6: Deploy and Run: Period-End Cutover, Go-Live and Hypercare (13:30, starts at 27:00 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:35 | Opening | A calm go-live is planned, rehearsed and boring. Make it boring. |
| 00:35-01:20 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:20-01:55 | Today's concept: Deploy and Run: Period-End Cutover, Go-Live and Hypercare | Period-end cutover plan, go/no-go, hypercare through the first close, handover. |
| 01:55-04:05 | What is it? | Deploy is the controlled move to production, timed to a period end: close the legacy period, load and reconcile final balances, open the new posting period, switch interfaces and make a go/no-go decision. / Run starts with hypercare, which in finance lasts at least through the first month-end close, and ends with a formal handover to support. |
| 04:05-05:35 | Why is it important? | Most finance go-live problems come from missed steps, not wrong configuration: a posting period not opened, a bank interface still on test, balances loaded before the legacy close was final. / A rehearsed cutover protects the client and your reputation. |
| 05:35-07:15 | A pattern you'll meet | On cutover night the team realises the bank payment interface was never switched from the test connection. / Because the cutover plan had a named owner and a check for every interface, it was caught that evening instead of on the first payment run. |
| 07:15-08:40 | Benefits of doing it right | A predictable go-live with named owners for every step / A first close on the new system that finishes on time / A support team that can actually run the close / A client who calls you for the next phase |
| 08:40-09:55 | In your stream and sector | Finance go-lives line up with period ends, often the start of a fiscal year. / Global rollouts go live in waves by company code or country. / Retail and Consumer sectors avoid peak trading periods. |
| 09:55-11:15 | Your template: Period-End Cutover and Hypercare Plan | List every cutover step with an owner and a check, rehearse it once, then plan hypercare through the first close and the handover. / Columns: Step, Owner, Start, Duration, Check / evidence, Go / no-go criterion |
| 11:15-12:25 | Reflect | Write down the one cutover step you'd double-check on your next finance go-live. |
| 12:25-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 4 · D3V4 Journey (11:00, starts at 40:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:55 | Opening | Knowing the six moves isn't the same as being trusted to lead them. Here's the road. |
| 00:55-02:05 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 02:05-04:05 | STARTER: Associate Consultant | Time: 0-6 months / Skills: Skills 1, 3, 4, 8 / Traits: Curious, careful, coachable / You're there when you can configure one stream's core settings in a sandbox, write its workbook and post and explain test entries. |
| 04:05-05:55 | PRO: Finance Consultant | Time: 6-24 months / Skills: Skills 1-9 / Traits: Ownership, client-ready, calm under pressure / You're there when you lead Fit-to-Standard workshops and own a stream from Explore to the first close after go-live. |
| 05:55-08:10 | STAR: Lead Finance Consultant | Time: 2-5 years / Skills: All 10 skills / Traits: Trusted advisor, commercial, a mentor to others / You're there when you lead multi-stream delivery, handle escalations with the CFO's team, scope new phases and are ready for the Finance Architect path. |
| 08:10-09:15 | Your commitment | Focus. Effort. Dedication. Surrender to the system. / Follow the system even on the days you think you know better. |
| 09:15-11:00 | Share your commitment | Fill in the Commitment Pledge below. / Write your target stage and the date, and post it in the comments. |

## Video 5 · D3V5 Connect Dots (11:00, starts at 51:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:40 | Opening | You started with a list of configuration steps. You're finishing with a way of delivering. |
| 00:40-01:20 | Congratulations | You've finished all three days. |
| 01:20-06:40 | Connect the dots | 1. Discover and Prepare: Start Right: agree what's in and out, and the go-live period, before anyone configures anything. / 2. Explore: Fit-to-Standard and the Fit-Gap Backlog: show the standard, record only real gaps, and decide each one. / 3. Realize: Configure in Sprints, Record Every Decision: build in small sprints, demo with real postings, and write every decision down. / 4. Realize: Integrate and Migrate Data: map, cleanse, load in mock cycles and tie out every balance. / 5. Test: Prove It Works Before Anyone Depends on It: trace every requirement to a test, run a full close, and let finance sign off on evidence. / 6. Deploy and Run: Period-End Cutover, Go-Live and Hypercare: rehearse the period-end cutover, stay close through the first close, and hand over cleanly. |
| 06:40-08:00 | The whole picture | Six moves, any of the 12 Finance streams, any of the 11 sectors. / Every finance project you join from now on, you'll know which move it's in and what good looks like. |
| 08:00-09:15 | Pause and share | Post your single biggest learning below. |
| 09:15-10:15 | Go deeper | Want guidance to Lead Finance Consultant level? Join the L3 certification and coaching waitlist or the Zoom showcase. / The link is below this video. |
| 10:15-11:00 | Next | Bonus 1: Client Mastery: Status, RAID and Change Requests with the Finance Office |

