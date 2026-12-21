# Day 3: Concepts 4-6, Journey, Connect the Dots: student slides and timings

*Procurement Consulting: Deliver SAP Ariba and S/4HANA Procurement from Discover to Hypercare*

Total running time: about 62:30. Times are suggested, from each video's planned length.

## Video 1 · D3V1 Concept 4: Realize: Integrate and Migrate Data (13:30, starts at 00:00 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:35 | Opening | Your configuration is only as good as the data you load into it. |
| 00:35-01:20 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:20-01:55 | Today's concept: Realize: Integrate and Migrate Data | Plan integrations, supplier, open order and catalogue loads, run mock loads and reconcile. |
| 01:55-04:20 | What is it? | Integration connects the procurement solution to SAP S/4HANA for master data, orders, receipts and payments, and to SAP Business Network for suppliers, using standard integrations through SAP Integration Suite and Cloud Integration Gateway. / Data migration moves the client's working data across: suppliers, materials, open purchase orders, active contracts and catalogue content. / You map fields, cleanse, load in mock cycles and reconcile counts and values after every load. |
| 04:20-05:50 | Why is it important? | Bad supplier data breaks everything downstream: orders to the wrong address, payments to the wrong account, duplicate spend. / Untested integrations fail on the first purchase order. / Mock loads and reconciliation are how you find problems in month three instead of go-live week. |
| 05:50-07:40 | A pattern you'll meet | A first mock load shows the same supplier under several numbers, each with slightly different bank details. / Because it surfaced in mock load one, the client had weeks to merge the records and confirm the right bank account with the supplier, instead of finding out on the first payment run. |
| 07:40-08:50 | Benefits of doing it right | Clean, reconciled supplier and order data on day one / Integrations proven end to end before go-live / Fewer wrong orders and late payments after go-live / A repeatable load plan for future waves or countries |
| 08:50-10:15 | In your stream and sector | Master data from S/4HANA to SAP Ariba, orders and invoices through SAP Business Network, and catalogue uploads or punchout are the classic paths. / Consumer Staples brings large catalogues; Industrials and Energy bring external workforce data from SAP Fieldglass. |
| 10:15-11:25 | Your template: Data Load and Integration Plan | List every data object and interface, then track each mock cycle and its reconciliation result. / Columns: Object / interface, Source, Target, Tool or template, Mock 1 result, Mock 2 result, Reconciled by |
| 11:25-12:30 | Reflect | Write down one supplier data problem you'd look for in your client's source data before the first load. |
| 12:30-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 2 · D3V2 Concept 5: Test: Prove It Works Before Anyone Depends on It (13:30, starts at 13:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:35 | Opening | Hope isn't a test strategy. |
| 00:35-01:20 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:20-01:55 | Today's concept: Test: Prove It Works Before Anyone Depends on It | Test strategy, end-to-end scripts, SIT, UAT with pilot suppliers and defect triage. |
| 01:55-04:20 | What is it? | Testing proves the solution meets the agreed requirements. / A test strategy sets the levels: unit tests for each setting, system integration testing across S/4HANA, SAP Ariba and SAP Business Network, user acceptance testing by the client, and regression after fixes. / In procurement you also test with pilot suppliers using test accounts on the network. / Scripts trace to backlog IDs, and defects go through a daily triage. |
| 04:20-06:00 | Why is it important? | Untested scenarios become production incidents, and in procurement that means suppliers who don't get orders, invoices that won't match and payments that go out late. / User acceptance testing is also the client's sign-off that the system does what they need, which protects you and them. |
| 06:00-07:40 | A pattern you'll meet | A team tests the straight path from requisition to invoice but forgets change orders and partial deliveries. / In week one live, a supplier ships in two parts, invoices once, and the invoice sits in exception. / Scripts traced to the backlog would have shown the gap. |
| 07:40-08:45 | Benefits of doing it right | Every requirement traced to a passed test / Defects found and fixed before buyers and suppliers see them / Client sign-off based on evidence / A regression pack you reuse after every release |
| 08:45-10:05 | In your stream and sector | Procure-to-Pay needs end-to-end tests from requisition to payment, including three-way match and every approval path. / Sourcing needs a full event run with test suppliers. / Materials and Industrials need tests that start from material requirements planning. |
| 10:05-11:15 | Your template: Test Script Pack and Defect Log | Write one script per scenario with expected results, then log every defect with a severity and an owner. / Columns: Script ID, Backlog ID, Scenario, Steps, Expected result, Pass / Fail, Defect ID |
| 11:15-12:20 | Reflect | Write down one procurement scenario from your stream that you think most teams forget to test. |
| 12:20-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 3 · D3V3 Concept 6: Deploy and Run: Cutover, Go-Live and Hypercare (13:30, starts at 27:00 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:35 | Opening | A calm go-live is planned, rehearsed and boring. Make it boring. |
| 00:35-01:20 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:20-01:55 | Today's concept: Deploy and Run: Cutover, Go-Live and Hypercare | Cutover plan, supplier waves, go/no-go, hypercare and handover. |
| 01:55-04:15 | What is it? | Deploy is the controlled move to production: an hour-by-hour cutover plan, final loads of suppliers, open orders and contracts, suppliers switched to SAP Business Network in waves, and a go/no-go decision. / Run starts with hypercare, a period of extra support with daily check-ins for buyers, accounts payable and the supplier help line, and ends with a formal handover to the support team. |
| 04:15-05:55 | Why is it important? | Most go-live failures come from missed steps, not wrong configuration: an open purchase order not migrated, an interface left in test mode, a supplier still receiving orders by email. / A rehearsed cutover and a clear hypercare plan protect the client, the suppliers and your reputation. |
| 05:55-07:45 | A pattern you'll meet | On cutover night the team realises one supplier wave still has its purchase orders set to go out by email. / Because the cutover plan had a named owner and a check for every wave, it was caught that evening instead of when a supplier called asking where its orders were. |
| 07:45-09:10 | Benefits of doing it right | A predictable go-live with named owners for every step / Suppliers who receive their first orders without a phone call / A support team that can actually run the system / A client who calls you for the next phase |
| 09:10-10:15 | In your stream and sector | Procurement go-lives avoid period and year ends, when accounts payable is closing the books. / Suppliers are enabled in waves by spend, and Consumer Discretionary avoids peak trading periods. |
| 10:15-11:20 | Your template: Cutover and Hypercare Plan | List every cutover step with an owner and a check, rehearse it once, then plan hypercare and handover. / Columns: Step, Owner, Start, Duration, Check / evidence, Go / no-go criterion |
| 11:20-12:25 | Reflect | Write down the one cutover step you'd double-check on your next procurement project. |
| 12:25-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 4 · D3V4 Journey (11:00, starts at 40:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:55 | Opening | Knowing the six moves isn't the same as being trusted to lead them. Here's the road. |
| 00:55-02:05 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 02:05-04:00 | STARTER: Associate Consultant | Time: 0-6 months / Skills: Skills 1, 3, 8, 9 / Traits: Curious, careful, coachable / You're there when you can configure one solution area in a test environment, write its workbook and run a test cycle. |
| 04:00-05:55 | PRO: Module Consultant | Time: 6-24 months / Skills: Skills 1-9 / Traits: Ownership, client-ready, calm under pressure / You're there when you lead Fit-to-Standard workshops and own a solution area, such as guided buying or invoicing, from Explore to go-live. |
| 05:55-08:15 | STAR: Lead Consultant | Time: 2-5 years / Skills: All 10 skills / Traits: Trusted advisor, commercial, a mentor to others / You're there when you lead delivery across SAP Ariba, S/4HANA and the network, handle escalations, scope new phases and are ready for the Procurement Architect path. |
| 08:15-09:20 | Your commitment | Focus. Effort. Dedication. Surrender to the system. / Follow the system even on the days you think you know better. |
| 09:20-11:00 | Share your commitment | Fill in the Commitment Pledge below. / Write your target stage and the date, and post it in the comments. |

## Video 5 · D3V5 Connect Dots (11:00, starts at 51:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:40 | Opening | You started with a list of settings. You're finishing with a way of delivering. |
| 00:40-01:20 | Congratulations | You've finished all three days. |
| 01:20-06:45 | Connect the dots | 1. Discover and Prepare: Start Right: agree what's in and out, and who enables the suppliers, before anyone configures anything. / 2. Explore: Fit-to-Standard and the Fit-Gap Backlog: show the standard, record only real gaps, and decide each one. / 3. Realize: Configure in Sprints, Record Every Decision: build in small sprints, demo often, and write every decision down. / 4. Realize: Integrate and Migrate Data: map, cleanse, load in mock cycles and reconcile every time. / 5. Test: Prove It Works Before Anyone Depends on It: trace every requirement to a test, include real suppliers, and let the client sign off on evidence. / 6. Deploy and Run: Cutover, Go-Live and Hypercare: rehearse the cutover, bring suppliers across in waves, support hard in hypercare, and hand over cleanly. |
| 06:45-08:05 | The whole picture | Six moves, any of the 12 procurement streams, any of the 11 sectors. / Every project you join from now on, you'll know which move it's in and what good looks like. |
| 08:05-09:25 | Pause and share | Post your single biggest learning below. |
| 09:25-10:25 | Go deeper | Want guidance to Lead Consultant level? Join the L3 certification and coaching waitlist or the Zoom showcase. / The link is below this video. |
| 10:25-11:00 | Next | Bonus 1: Client Mastery: Status, RAID and Change Requests |

