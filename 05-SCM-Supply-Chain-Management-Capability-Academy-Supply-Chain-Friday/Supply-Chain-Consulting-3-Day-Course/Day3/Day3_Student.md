# Day 3: Concepts 4-6, Journey, Connect the Dots: student slides and timings

*Supply Chain Consulting: Deliver SAP Supply Chain from Discover to Hypercare*

Total running time: about 62:30. Times are suggested, from each video's planned length.

## Video 1 · D3V1 Concept 4: Realize: Integrate and Migrate Data (13:30, starts at 00:00 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:30 | Opening | Your configuration is only as good as the data you load into it. |
| 00:30-01:15 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:15-01:45 | Today's concept: Realize: Integrate and Migrate Data | Plan integrations, master data, stock and open-order loads, and reconcile. |
| 01:45-03:45 | What is it? | Integration connects S/4HANA with the systems around it, using standard integrations and SAP Integration Suite. / Data migration moves the client's master data, stock balances and open orders into the new system: you map fields, cleanse data, load it with the SAP S/4HANA Migration Cockpit in mock cycles, and reconcile quantities and values after every load. |
| 03:45-05:10 | Why is it important? | Bad master data breaks everything downstream: wrong plans, wrong picks, wrong shipments. / Open orders that don't migrate cleanly mean missed receipts and deliveries in week one. / Mock loads and reconciliation find problems in month three instead of go-live week. |
| 05:10-07:10 | A pattern you'll meet | A first mock load of stock doesn't match the legacy totals. / The cause is units of measure: the old system counted some materials in pallets, the new one in pieces, with no conversion maintained. / Because it surfaced in mock load one, the client fixed it calmly over several weeks instead of during the stock count. |
| 07:10-08:25 | Benefits of doing it right | Clean, reconciled stock and open orders on day one / Integrations proven end to end before go-live / Fewer planning, picking and shipping errors after go-live / A repeatable load plan for the next plant or warehouse wave |
| 08:25-10:10 | In your stream and sector | The classic paths are S/4HANA to Integrated Business Planning for master data and orders, to Extended Warehouse Management for deliveries, to Transportation Management for freight, to SAP Digital Manufacturing for production orders, and purchase orders out to SAP Business Network. / Industrials adds machine data; Consumer Staples adds retailer EDI. |
| 10:10-11:20 | Your template: Data Load and Integration Plan | List every data object and interface, then track each mock cycle and its reconciliation result. / Columns: Object / interface, Source, Target, Tool or template, Mock 1 result, Mock 2 result, Reconciled by |
| 11:20-12:25 | Reflect | Write down one master data problem you'd look for in your client's source data before the first load. |
| 12:25-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 2 · D3V2 Concept 5: Test: Prove It Works Before Anyone Depends on It (13:30, starts at 13:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:35 | Opening | Hope isn't a test strategy. |
| 00:35-01:20 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:20-01:55 | Today's concept: Test: Prove It Works Before Anyone Depends on It | Test strategy, end-to-end scripts, SIT, UAT and defect triage. |
| 01:55-04:15 | What is it? | Testing proves the solution meets the agreed requirements. / A test strategy sets the levels: unit tests for each setting, system integration testing across end-to-end flows such as plan to produce and order to cash, user acceptance testing by the client, and regression after fixes. / Test scripts trace back to backlog IDs, and defects are logged, prioritised and fixed in a daily triage. |
| 04:15-05:40 | Why is it important? | Untested scenarios become production incidents, and in supply chain that means stopped lines and orders that don't ship. / User acceptance testing is also the client's sign-off that the system does what they need, which protects you and them. |
| 05:40-07:35 | A pattern you'll meet | A team tests outbound deliveries thoroughly but forgets customer returns. / In the first week live, returned goods arrive at the dock and nobody can post them, so they pile up beside the door. / A script set traced to the backlog would have shown that the returns requirement had no test. |
| 07:35-08:40 | Benefits of doing it right | Every requirement traced to a passed test / Defects found and fixed before users see them / Client sign-off based on evidence / A regression pack you reuse after every release |
| 08:40-10:00 | In your stream and sector | Planning needs the new plan compared with the old one for the same period. / Warehouse tests must run on the real handhelds, printers and labels. / Health Care and Consumer Staples need batch traceability and recall tests. |
| 10:00-11:15 | Your template: Test Script Pack and Defect Log | Write one script per scenario with expected results, then log every defect with a severity and an owner. / Columns: Script ID, Backlog ID, Scenario, Steps, Expected result, Pass / Fail, Defect ID |
| 11:15-12:25 | Reflect | Write down one scenario from your stream that you think most teams forget to test. |
| 12:25-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 3 · D3V3 Concept 6: Deploy and Run: Cutover, Go-Live and Hypercare (13:30, starts at 27:00 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:35 | Opening | A calm go-live is planned, rehearsed and boring. Make it boring. |
| 00:35-01:20 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:20-01:55 | Today's concept: Deploy and Run: Cutover, Go-Live and Hypercare | Cutover with stock count, go/no-go, hypercare and handover. |
| 01:55-04:00 | What is it? | Deploy is the controlled move to production: an hour-by-hour cutover plan, a legacy freeze, a physical inventory count, the final stock and open-order loads, a go/no-go decision, and support for the first days. / Run starts with hypercare, extra support with daily check-ins, and ends with a formal handover to support with documentation, known issues and open defects. |
| 04:00-05:30 | Why is it important? | Most go-live failures come from missed steps, not wrong configuration: a printer not set up, an interface not switched on, a stock count not reconciled. / A rehearsed cutover and a clear hypercare plan protect the client, the customers and your reputation. |
| 05:30-07:10 | A pattern you'll meet | On cutover weekend the team finds the shipping label printers were never connected to the new warehouse system. / Because the cutover plan had an owner and a check for every device, it was caught on Saturday instead of at the first wave on Monday. |
| 07:10-08:25 | Benefits of doing it right | A predictable go-live with named owners for every step / Faster problem resolution in the first weeks / A support team that can actually run the system / A client who calls you for the next site |
| 08:25-10:10 | In your stream and sector | Warehouse go-lives are timed for low volume, often with shipments built up beforehand. / Plant go-lives line up with period end and a full stock count. / Planning go-lives line up with the monthly sales and operations planning cycle. / Consumer Discretionary avoids peak trading; multi-site rollouts go live in waves. |
| 10:10-11:15 | Your template: Cutover and Hypercare Plan | List every cutover step with an owner and a check, rehearse it once, then plan hypercare and handover. / Columns: Step, Owner, Start, Duration, Check / evidence, Go / no-go criterion |
| 11:15-12:20 | Reflect | Write down the one cutover step you'd double-check on your next project. |
| 12:20-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 4 · D3V4 Journey (11:00, starts at 40:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:55 | Opening | Knowing the six moves isn't the same as being trusted to lead them. Here's the road. |
| 00:55-02:05 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 02:05-04:00 | STARTER: Associate Consultant | Time: 0-6 months / Skills: Skills 1, 3, 7, 8 / Traits: Curious, careful, coachable / You're there when you can configure one process in a sandbox, write its workbook and run a test cycle. |
| 04:00-05:55 | PRO: Module Consultant | Time: 6-24 months / Skills: Skills 1-9 / Traits: Ownership, client-ready, calm under pressure / You're there when you lead Fit-to-Standard workshops and own a module, such as warehouse or planning, from Explore to go-live. |
| 05:55-08:05 | STAR: Lead Consultant | Time: 2-5 years / Skills: All 10 skills / Traits: Trusted advisor, commercial, a mentor to others / You're there when you lead multi-site, multi-module delivery, handle escalations, scope new waves and are ready for the Supply Chain Architect path. |
| 08:05-09:10 | Your commitment | Focus. Effort. Dedication. Surrender to the system. / Follow the system even on the days you think you know better. |
| 09:10-11:00 | Share your commitment | Fill in the Commitment Pledge below. / Write your target stage and the date, and post it in the comments. |

## Video 5 · D3V5 Connect Dots (11:00, starts at 51:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:40 | Opening | You started with a list of settings. You're finishing with a way of delivering. |
| 00:40-01:20 | Congratulations | You've finished all three days. |
| 01:20-06:45 | Connect the dots | 1. Discover and Prepare: Start Right: agree which sites, products and processes are in and out before anyone configures anything. / 2. Explore: Fit-to-Standard and the Fit-Gap Backlog: show the standard, record only real gaps, and decide each one. / 3. Realize: Configure in Sprints, Record Every Decision: build in small sprints, demo with real materials, and write every decision down. / 4. Realize: Integrate and Migrate Data: map, cleanse, load stock and open orders in mock cycles and reconcile every time. / 5. Test: Prove It Works Before Anyone Depends on It: trace every requirement to an end-to-end test, and let the client sign off on evidence. / 6. Deploy and Run: Cutover, Go-Live and Hypercare: rehearse the cutover, count the stock, support hard in hypercare, and hand over cleanly. |
| 06:45-08:05 | The whole picture | Six moves, any of the 12 Supply Chain streams, any of the 11 sectors. / Every project you join from now on, you'll know which move it's in and what good looks like. |
| 08:05-09:20 | Pause and share | Post your single biggest learning below. |
| 09:20-10:20 | Go deeper | Want guidance to Lead Consultant level? Join the L3 certification and coaching waitlist or the Zoom showcase. / The link is below this video. |
| 10:20-11:00 | Next | Bonus 1: Client Mastery: Status, RAID and Change Requests |

