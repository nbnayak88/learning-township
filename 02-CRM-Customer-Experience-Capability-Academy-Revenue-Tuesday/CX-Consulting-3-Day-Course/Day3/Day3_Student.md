# Day 3: Concepts 4-6, Journey, Connect the Dots: student slides and timings

*CX Consulting: Deliver SAP Customer Experience from Discover to Hypercare*

Total running time: about 62:30. Times are suggested, from each video's planned length.

## Video 1 · D3V1 Concept 4: Realize: Integrate and Migrate Customer Data (13:30, starts at 00:00 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:35 | Opening | Your configuration is only as good as the customer data you load into it. |
| 00:35-01:20 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:20-01:55 | Today's concept: Realize: Integrate and Migrate Customer Data | Plan front-to-back integrations and data loads, run mock loads and reconcile. |
| 01:55-04:20 | What is it? | Integration connects the front office to the systems around it: S/4HANA for business partners, products, prices and orders, plus commerce, marketing and the contact centre, using SAP Integration Suite and SAP's prepackaged content where it exists. / Data migration moves customers and history in: you map fields, cleanse and de-duplicate, load with the product's import tools in mock cycles, and reconcile after every load. |
| 04:20-05:30 | Why is it important? | Bad customer data breaks everything downstream: duplicates, wrong quote prices, campaigns without consent. / Untested integrations fail on the first real order. / Mock loads find problems in month three, not go-live week. |
| 05:30-07:15 | A pattern you'll meet | A first mock load shows the same customer several times, because the old CRM and the ERP kept separate customer lists. / Found in mock one, the client had weeks to agree the business partner master and clean the source, instead of fixing duplicates live. |
| 07:15-08:30 | Benefits of doing it right | Clean, de-duplicated, reconciled customer data on day one / Integrations proven end to end before go-live / Fewer quote, order and ticket errors after go-live / A repeatable load plan for future countries and brands |
| 08:30-09:50 | In your stream and sector | Business partner replication, quotes and orders into S/4HANA order-to-cash, and consent into marketing are the classic CX paths. / Consumer sectors add high order volumes; Industrials adds dealers; Utilities and Communication Services add contracts and billing. |
| 09:50-11:05 | Your template: Data Load and Integration Plan | List every data object and interface, then track each mock cycle and its reconciliation result. / Columns: Object / interface, Source, Target, Tool or template, Mock 1 result, Mock 2 result, Reconciled by |
| 11:05-12:15 | Reflect | Write down one customer data quality problem you'd look for in your client's source data before the first load. |
| 12:15-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 2 · D3V2 Concept 5: Test: Prove the Journey Works Before a Customer Feels It (13:30, starts at 13:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:35 | Opening | Hope isn't a test strategy, and in CX the customer finds what you didn't test. |
| 00:35-01:25 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:25-02:00 | Today's concept: Test: Prove the Journey Works Before a Customer Feels It | Test strategy, journey scripts, SIT, UAT and defect triage. |
| 02:00-04:25 | What is it? | Testing proves the solution meets the agreed requirements. / A test strategy sets the levels: unit tests, system integration testing across front and back office, user acceptance testing by reps, agents and marketers, and regression after fixes and product updates. / Scripts follow whole journeys, such as email to resolved case, trace back to backlog IDs, and defects go through a daily triage. |
| 04:25-05:35 | Why is it important? | In CX an untested scenario reaches the customer: a wrong price, an unanswered email, an ignored opt-out. / User acceptance testing is also the client's sign-off, which protects you and them. |
| 05:35-07:10 | A pattern you'll meet | A team tests ticket creation on screen but never sends a real email to the support address. / In week one live, customer emails create no tickets. / Scripts traced to the backlog would have shown the email channel had no test. |
| 07:10-08:20 | Benefits of doing it right | Every requirement traced to a passed journey test / Defects found and fixed before customers see them / Client sign-off based on evidence / A regression pack you rerun after every product update |
| 08:20-09:40 | In your stream and sector | Sales needs tests for every quote and approval path, service for every channel and queue, commerce for checkout and order handoff, marketing for opt-outs. / Consumer sectors also need performance tests before peak season. |
| 09:40-11:05 | Your template: Journey Test Pack and Defect Log | Write one script per journey with expected results at each hand-off, then log every defect with a severity and an owner. / Columns: Script ID, Backlog ID, Journey, Steps, Expected result, Pass / Fail, Defect ID |
| 11:05-12:15 | Reflect | Write down one journey from your stream that you think most teams forget to test end to end. |
| 12:15-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 3 · D3V3 Concept 6: Deploy and Run: Cutover, Go-Live and Hypercare (13:30, starts at 27:00 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:35 | Opening | A calm go-live is planned, rehearsed and boring. Make it boring. |
| 00:35-01:25 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:25-02:00 | Today's concept: Deploy and Run: Cutover, Go-Live and Hypercare | Cutover plan, go/no-go, hypercare and handover. |
| 02:00-04:05 | What is it? | Deploy is the controlled move to production: an hour-by-hour cutover plan, final delta loads of open opportunities and tickets, switching every integration and channel to production, and a go/no-go decision. / Run starts with hypercare, extra support with daily check-ins, and ends with a formal handover to support with documentation and known issues. |
| 04:05-05:35 | Why is it important? | Most go-live failures come from missed steps, not wrong configuration: a channel still pointing at test, an interface left off, a load in the wrong order. / In CX customers see them within hours. / A rehearsed cutover protects everyone. |
| 05:35-07:10 | A pattern you'll meet | On cutover night the team finds the order integration to S/4HANA still points at the test system. / Because every interface had an owner and a check, it was caught at 9 PM, not when the first customer order went missing. |
| 07:10-08:30 | Benefits of doing it right | A predictable go-live with named owners for every step / Faster problem resolution in the first weeks / A support team that can actually run the system / A client who calls you for the next phase |
| 08:30-09:45 | In your stream and sector | Commerce go-lives avoid peak trading. / Service go-lives line up with contact centre staffing. / Subscription billing go-lives line up with billing cycles. / Global rollouts go in waves by country or brand. |
| 09:45-11:00 | Your template: Cutover and Hypercare Plan | List every cutover step with an owner and a check, rehearse it once, then plan hypercare and handover. / Columns: Step, Owner, Start, Duration, Check / evidence, Go / no-go criterion |
| 11:00-12:15 | Reflect | Write down the one cutover step you'd double-check on your next CX project. |
| 12:15-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 4 · D3V4 Journey (11:00, starts at 40:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:55 | Opening | Knowing the six moves isn't the same as being trusted to lead them. Here's the road. |
| 00:55-02:05 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 02:05-04:05 | STARTER: Associate CX Consultant | Time: 0-6 months / Skills: Skills 1, 3, 7, 8 / Traits: Curious, careful, coachable / You're there when you can configure one product area in a test tenant, write its workbook and run a test cycle. |
| 04:05-06:00 | PRO: CX Product Consultant | Time: 6-24 months / Skills: Skills 1-9 / Traits: Ownership, client-ready, calm under pressure / You're there when you lead Fit-to-Standard workshops and own a product area, such as sales or service, from Explore to go-live. |
| 06:00-08:05 | STAR: Lead CX Consultant | Time: 2-5 years / Skills: All 10 skills / Traits: Trusted advisor, commercial, a mentor to others / You're there when you lead multi-product delivery, handle escalations, scope new phases and are ready for the CX Architect path. |
| 08:05-09:10 | Your commitment | Focus. Effort. Dedication. Surrender to the system. / Follow the system even on the days you think you know better. |
| 09:10-11:00 | Share your commitment | Fill in the Commitment Pledge below. / Write your target stage and the date, and post it in the comments. |

## Video 5 · D3V5 Connect Dots (11:00, starts at 51:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:40 | Opening | You started with a list of settings. You're finishing with a way of delivering. |
| 00:40-01:20 | Congratulations | You've finished all three days. |
| 01:20-06:45 | Connect the dots | 1. Discover and Prepare: Start Right: agree which products, channels and teams are in and out before anyone configures anything. / 2. Explore: Fit-to-Standard and the Fit-Gap Backlog: show the standard, record only real gaps, and decide each one. / 3. Realize: Configure in Sprints, Record Every Decision: build in small sprints, demo to real users, and write every decision down. / 4. Realize: Integrate and Migrate Customer Data: agree the customer master, then map, cleanse, load in mock cycles and reconcile every time. / 5. Test: Prove the Journey Works Before a Customer Feels It: test whole journeys across every channel, and let the client sign off on evidence. / 6. Deploy and Run: Cutover, Go-Live and Hypercare: rehearse the cutover, switch every channel deliberately, support hard in hypercare and hand over cleanly. |
| 06:45-08:05 | The whole picture | Six moves, any of the 12 CX streams, any of the 11 sectors. / Every customer project you join from now on, you'll know which move it's in and what good looks like. |
| 08:05-09:20 | Pause and share | Post your single biggest learning below. |
| 09:20-10:20 | Go deeper | Want guidance to Lead CX Consultant level? Join the L3 certification and coaching waitlist or the Zoom showcase. / The link is below this video. |
| 10:20-11:00 | Next | Bonus 1: Client Mastery: Status, RAID and Change Requests Across Sales, Service and Marketing |

