# Day 3: Concepts 4-6, Journey, Connect the Dots: student slides and timings

*HR Consulting: Deliver SAP SuccessFactors from Discover to Hypercare*

Total running time: about 62:30. Times are suggested, from each video's planned length.

## Video 1 · D3V1 Concept 4: Realize: Integrate and Migrate Data (13:30, starts at 00:00 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:35 | Opening | Your configuration is only as good as the data you load into it. |
| 00:35-01:20 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:20-01:55 | Today's concept: Realize: Integrate and Migrate Data | Plan integrations and data loads, run mock loads and reconcile. |
| 01:55-04:00 | What is it? | Integration connects SuccessFactors to the systems around it: payroll, finance, identity, time clocks and partners, using standard integrations, Integration Center or SAP Integration Suite. / Data migration moves the client's history into the new system: you map fields, cleanse data, load it with import templates in mock cycles, and reconcile counts and values after every load. |
| 04:00-05:30 | Why is it important? | Bad data breaks everything downstream: wrong pay, wrong reports, wrong access. / Integrations that aren't tested end to end fail on the first payroll run. / Mock loads and reconciliation are how you find problems in month three instead of go-live week. |
| 05:30-07:15 | A pattern you'll meet | A first mock load shows 400 employees without a manager. / The cause is a legacy system that stored managers by name, not by ID. / Because it surfaced in mock load one, the client had six weeks to fix the source data instead of fixing it live. |
| 07:15-08:20 | Benefits of doing it right | Clean, reconciled data on day one / Integrations proven end to end before go-live / Fewer payroll and access errors after go-live / A repeatable load plan for future waves or countries |
| 08:20-09:50 | In your stream and sector | Employee Central to Employee Central Payroll replication, Recruiting to Onboarding to Employee Central, and HR to finance cost postings are the classic integration paths in HR. / Manufacturing and Energy often add time clocks; Financial Services adds identity and compliance feeds. |
| 09:50-11:05 | Your template: Data Load and Integration Plan | List every data object and interface, then track each mock cycle and its reconciliation result. / Columns: Object / interface, Source, Target, Tool or template, Mock 1 result, Mock 2 result, Reconciled by |
| 11:05-12:15 | Reflect | Write down one data quality problem you'd look for in your client's source data before the first load. |
| 12:15-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 2 · D3V2 Concept 5: Test: Prove It Works Before Anyone Depends on It (13:30, starts at 13:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:35 | Opening | Hope isn't a test strategy. |
| 00:35-01:25 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:25-02:00 | Today's concept: Test: Prove It Works Before Anyone Depends on It | Test strategy, scripts, SIT, UAT and defect triage. |
| 02:00-04:05 | What is it? | Testing proves the solution meets the agreed requirements. / A test strategy sets the levels: unit tests for each setting, system integration testing across interfaces, user acceptance testing by the client, and regression after fixes. / Test scripts trace back to backlog IDs, and defects are logged, prioritised and fixed in a daily triage. |
| 04:05-05:35 | Why is it important? | Untested scenarios become production incidents, and production incidents in HR mean people paid wrongly or locked out. / User acceptance testing is also the client's sign-off that the system does what they need, which protects you and them. |
| 05:35-07:15 | A pattern you'll meet | A team tests hires and terminations thoroughly but forgets rehires. / On the first week live, three rehired staff get new IDs and their history splits. / A script set traced to the backlog would have shown that the rehire requirement had no test. |
| 07:15-08:25 | Benefits of doing it right | Every requirement traced to a passed test / Defects found and fixed before users see them / Client sign-off based on evidence / A regression pack you reuse after every release |
| 08:25-09:45 | In your stream and sector | Payroll needs parallel runs that compare old and new payslips. / Employee Central needs event and permission tests by role. / Sectors with unions or shift work need tests for every agreement and pattern. |
| 09:45-11:05 | Your template: Test Script Pack and Defect Log | Write one script per scenario with expected results, then log every defect with a severity and an owner. / Columns: Script ID, Backlog ID, Scenario, Steps, Expected result, Pass / Fail, Defect ID |
| 11:05-12:20 | Reflect | Write down one scenario from your stream that you think most teams forget to test. |
| 12:20-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 3 · D3V3 Concept 6: Deploy and Run: Cutover, Go-Live and Hypercare (13:30, starts at 27:00 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:35 | Opening | A calm go-live is planned, rehearsed and boring. Make it boring. |
| 00:35-01:25 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:25-02:00 | Today's concept: Deploy and Run: Cutover, Go-Live and Hypercare | Cutover plan, go/no-go, hypercare and handover. |
| 02:00-04:05 | What is it? | Deploy is the controlled move to production: an hour-by-hour cutover plan, final data loads, a go/no-go decision, and support for the first days. / Run starts with hypercare, a period of extra support with daily check-ins, and ends with a formal handover to the support team with documentation, known issues and open defects. |
| 04:05-05:45 | Why is it important? | Most go-live failures come from missed steps, not wrong configuration: a permission not moved, an interface not switched on, a load in the wrong order. / A rehearsed cutover and a clear hypercare plan protect the client, the users and your reputation. |
| 05:45-07:25 | A pattern you'll meet | On cutover night the team realises the production interface to payroll was never switched from test mode. / Because the cutover plan had a named owner and a check for every interface, it was caught at 9 PM instead of on payday. |
| 07:25-08:45 | Benefits of doing it right | A predictable go-live with named owners for every step / Faster problem resolution in the first weeks / A support team that can actually run the system / A client who calls you for the next phase |
| 08:45-09:55 | In your stream and sector | Payroll go-lives must line up with pay periods and tax year ends. / Global rollouts go live in waves by country. / Retail and Consumer sectors avoid peak trading periods. |
| 09:55-11:05 | Your template: Cutover and Hypercare Plan | List every cutover step with an owner and a check, rehearse it once, then plan hypercare and handover. / Columns: Step, Owner, Start, Duration, Check / evidence, Go / no-go criterion |
| 11:05-12:15 | Reflect | Write down the one cutover step you'd double-check on your next project. |
| 12:15-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 4 · D3V4 Journey (11:00, starts at 40:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-01:00 | Opening | Knowing the six moves isn't the same as being trusted to lead them. Here's the road. |
| 01:00-02:15 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 02:15-04:15 | STARTER: Associate Consultant | Time: 0-6 months / Skills: Skills 1, 3, 7, 8 / Traits: Curious, careful, coachable / You're there when you can configure one module in a sandbox, write its workbook and run a test cycle. |
| 04:15-05:55 | PRO: Module Consultant | Time: 6-24 months / Skills: Skills 1-9 / Traits: Ownership, client-ready, calm under pressure / You're there when you lead Fit-to-Standard workshops and own a module from Explore to go-live. |
| 05:55-08:05 | STAR: Lead Consultant | Time: 2-5 years / Skills: All 10 skills / Traits: Trusted advisor, commercial, a mentor to others / You're there when you lead multi-module delivery, handle escalations, scope new phases and are ready for the HR Architect path. |
| 08:05-09:15 | Your commitment | Focus. Effort. Dedication. Surrender to the system. / Follow the system even on the days you think you know better. |
| 09:15-11:00 | Share your commitment | Fill in the Commitment Pledge below. / Write your target stage and the date, and post it in the comments. |

## Video 5 · D3V5 Connect Dots (11:00, starts at 51:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:40 | Opening | You started with a list of settings. You're finishing with a way of delivering. |
| 00:40-01:20 | Congratulations | You've finished all three days. |
| 01:20-06:25 | Connect the dots | 1. Discover and Prepare: Start Right: agree what's in and out before anyone configures anything. / 2. Explore: Fit-to-Standard and the Fit-Gap Backlog: show the standard, record only real gaps, and decide each one. / 3. Realize: Configure in Sprints, Record Every Decision: build in small sprints, demo often, and write every decision down. / 4. Realize: Integrate and Migrate Data: map, cleanse, load in mock cycles and reconcile every time. / 5. Test: Prove It Works Before Anyone Depends on It: trace every requirement to a test, and let the client sign off on evidence. / 6. Deploy and Run: Cutover, Go-Live and Hypercare: rehearse the cutover, support hard in hypercare, and hand over cleanly. |
| 06:25-07:50 | The whole picture | Six moves, any of the 12 HR streams, any of the 11 sectors. / Every project you join from now on, you'll know which move it's in and what good looks like. |
| 07:50-09:10 | Pause and share | Post your single biggest learning below. |
| 09:10-10:15 | Go deeper | Want guidance to Lead Consultant level? Join the L3 certification and coaching waitlist or the Zoom showcase. / The link is below this video. |
| 10:15-11:00 | Next | Bonus 1: Client Mastery: Status, RAID and Change Requests |

