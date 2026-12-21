# Day 3: Concepts 4-6, Journey, Connect the Dots
*Procurement Consulting: Deliver SAP Ariba and S/4HANA Procurement from Discover to Hypercare: Six moves. One go-live. Suppliers paid on time.*

## Outline

| Video | Title | Duration | Purpose | CTA |
|---|---|---|---|---|
| D3V1 | Concept 4: Realize: Integrate and Migrate Data | 12-15 min | Plan integrations, supplier, open order and catalogue loads, run mock loads and reconcile | Share your notes below; next video. |
| D3V2 | Concept 5: Test: Prove It Works Before Anyone Depends on It | 12-15 min | Test strategy, end-to-end scripts, SIT, UAT with pilot suppliers and defect triage | Share your notes below; next video. |
| D3V3 | Concept 6: Deploy and Run: Cutover, Go-Live and Hypercare | 12-15 min | Cutover plan, supplier waves, go/no-go, hypercare and handover | Share your notes below; next video. |
| D3V4 | Journey | 10-12 min | Stages, commitment and the pledge | Share your Commitment Pledge below. |
| D3V5 | Connect Dots | 10-12 min | Recap, biggest learnings, L3 waitlist, Bonus 1 | Join the L3 waitlist; start Bonus 1. |

## Coach scripts

### D3V1: Concept 4: Realize: Integrate and Migrate Data
*Duration: 12-15 min · Purpose: Plan integrations, supplier, open order and catalogue loads, run mock loads and reconcile*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below (next video)

**Coach's script**

**Hook:** Your configuration is only as good as the data you load into it.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Realize: Integrate and Migrate Data**. It's the connect-and-load half of Realize, and it's where most surprises hide. [show slide: concept map]

**1. What is the concept?**

Integration connects the procurement solution to SAP S/4HANA for master data, orders, receipts and payments, and to SAP Business Network for suppliers, using standard integrations through SAP Integration Suite and Cloud Integration Gateway. Data migration moves the client's working data across: suppliers, materials, open purchase orders, active contracts and catalogue content. You map fields, cleanse, load in mock cycles and reconcile counts and values after every load.

**2. Why is it important?**

Bad supplier data breaks everything downstream: orders to the wrong address, payments to the wrong account, duplicate spend. Untested integrations fail on the first purchase order. Mock loads and reconciliation are how you find problems in month three instead of go-live week.

Here's a pattern you'll meet often. A first mock load shows the same supplier under several numbers, each with slightly different bank details. Because it surfaced in mock load one, the client had weeks to merge the records and confirm the right bank account with the supplier, instead of finding out on the first payment run. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- Clean, reconciled supplier and order data on day one

- Integrations proven end to end before go-live

- Fewer wrong orders and late payments after go-live

- A repeatable load plan for future waves or countries

**In your stream and sector.** Master data from S/4HANA to SAP Ariba, orders and invoices through SAP Business Network, and catalogue uploads or punchout are the classic paths. Consumer Staples brings large catalogues; Industrials and Energy bring external workforce data from SAP Fieldglass.

**Your template.** Open the Data Load and Integration Plan below. List every data object and interface, then track each mock cycle and its reconciliation result.

**Take notes.** Write down one supplier data problem you'd look for in your client's source data before the first load. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 5, Test: Prove It Works Before Anyone Depends on It.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Data Load and Integration Plan
**Closing CTA:** Share your notes below; next video.

---

### D3V2: Concept 5: Test: Prove It Works Before Anyone Depends on It
*Duration: 12-15 min · Purpose: Test strategy, end-to-end scripts, SIT, UAT with pilot suppliers and defect triage*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below (next video)

**Coach's script**

**Hook:** Hope isn't a test strategy.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Test: Prove It Works Before Anyone Depends on It**. Testing runs through Realize and peaks just before Deploy. [show slide: concept map]

**1. What is the concept?**

Testing proves the solution meets the agreed requirements. A test strategy sets the levels: unit tests for each setting, system integration testing across S/4HANA, SAP Ariba and SAP Business Network, user acceptance testing by the client, and regression after fixes. In procurement you also test with pilot suppliers using test accounts on the network. Scripts trace to backlog IDs, and defects go through a daily triage.

**2. Why is it important?**

Untested scenarios become production incidents, and in procurement that means suppliers who don't get orders, invoices that won't match and payments that go out late. User acceptance testing is also the client's sign-off that the system does what they need, which protects you and them.

Here's a pattern you'll meet often. A team tests the straight path from requisition to invoice but forgets change orders and partial deliveries. In week one live, a supplier ships in two parts, invoices once, and the invoice sits in exception. Scripts traced to the backlog would have shown the gap. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- Every requirement traced to a passed test

- Defects found and fixed before buyers and suppliers see them

- Client sign-off based on evidence

- A regression pack you reuse after every release

**In your stream and sector.** Procure-to-Pay needs end-to-end tests from requisition to payment, including three-way match and every approval path. Sourcing needs a full event run with test suppliers. Materials and Industrials need tests that start from material requirements planning.

**Your template.** Open the Test Script Pack and Defect Log below. Write one script per scenario with expected results, then log every defect with a severity and an owner.

**Take notes.** Write down one procurement scenario from your stream that you think most teams forget to test. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 6, Deploy and Run: Cutover, Go-Live and Hypercare.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Test Script Pack and Defect Log
**Closing CTA:** Share your notes below; next video.

---

### D3V3: Concept 6: Deploy and Run: Cutover, Go-Live and Hypercare
*Duration: 12-15 min · Purpose: Cutover plan, supplier waves, go/no-go, hypercare and handover*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below (next video)

**Coach's script**

**Hook:** A calm go-live is planned, rehearsed and boring. Make it boring.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Deploy and Run: Cutover, Go-Live and Hypercare**. It covers SAP Activate's Deploy and Run phases. [show slide: concept map]

**1. What is the concept?**

Deploy is the controlled move to production: an hour-by-hour cutover plan, final loads of suppliers, open orders and contracts, suppliers switched to SAP Business Network in waves, and a go/no-go decision. Run starts with hypercare, a period of extra support with daily check-ins for buyers, accounts payable and the supplier help line, and ends with a formal handover to the support team.

**2. Why is it important?**

Most go-live failures come from missed steps, not wrong configuration: an open purchase order not migrated, an interface left in test mode, a supplier still receiving orders by email. A rehearsed cutover and a clear hypercare plan protect the client, the suppliers and your reputation.

Here's a pattern you'll meet often. On cutover night the team realises one supplier wave still has its purchase orders set to go out by email. Because the cutover plan had a named owner and a check for every wave, it was caught that evening instead of when a supplier called asking where its orders were. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- A predictable go-live with named owners for every step

- Suppliers who receive their first orders without a phone call

- A support team that can actually run the system

- A client who calls you for the next phase

**In your stream and sector.** Procurement go-lives avoid period and year ends, when accounts payable is closing the books. Suppliers are enabled in waves by spend, and Consumer Discretionary avoids peak trading periods.

**Your template.** Open the Cutover and Hypercare Plan below. List every cutover step with an owner and a check, rehearse it once, then plan hypercare and handover.

**Take notes.** Write down the one cutover step you'd double-check on your next procurement project. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Journey.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Cutover and Hypercare Plan
**Closing CTA:** Share your notes below; next video.

---

### D3V4: Journey
*Duration: 10-12 min · Purpose: Stages, commitment and the pledge*

**Beats**

- Did you share your notes in the previous video?
- What to expect: stages STARTER, PRO, STAR, each with Time, Skills, Traits
- Demand commitment: focus, effort, dedication, surrender to the system
- Share their commitment (next video)

**Coach's script**

**Hook:** Knowing the six moves isn't the same as being trusted to lead them. Here's the road.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Your journey has three stages. [show slide]

- **STARTER (Associate Consultant)** | Time: 0-6 months | Skills: Skills 1, 3, 8, 9 | Traits: Curious, careful, coachable. You'll know you're there when: you can configure one solution area in a test environment, write its workbook and run a test cycle.

- **PRO (Module Consultant)** | Time: 6-24 months | Skills: Skills 1-9 | Traits: Ownership, client-ready, calm under pressure. You'll know you're there when: you lead Fit-to-Standard workshops and own a solution area, such as guided buying or invoicing, from Explore to go-live.

- **STAR (Lead Consultant)** | Time: 2-5 years | Skills: All 10 skills | Traits: Trusted advisor, commercial, a mentor to others. You'll know you're there when: you lead delivery across SAP Ariba, S/4HANA and the network, handle escalations, scope new phases and are ready for the Procurement Architect path.

**Commitment.** I need four things from you: focus, effort, dedication, and surrender to the system. Follow the system even on the days you think you know better. [pause]

**Share your commitment.** Fill in the Commitment Pledge below, write the stage you're aiming for and the date, and post it in the comments. Next video: Connect the Dots.

**On-screen / slide cues:** Three stages slide; Commitment Pledge (Day 3 artifact)
**Closing CTA:** Share your Commitment Pledge below.

---

### D3V5: Connect Dots
*Duration: 10-12 min · Purpose: Recap, biggest learnings, L3 waitlist, Bonus 1*

**Beats**

- Congratulate learners
- Ask them to share their biggest learnings (pause and share)
- Talk about your L3 certification / high-ticket coaching: link to the waitlist / Zoom showcase
- Go to the next course: Bonus 1

**Coach's script**

**Hook:** You started with a list of settings. You're finishing with a way of delivering.

Congratulations! You've finished all three days. [pause]

**Connect the dots.** [show slide]

- Concept 1, **Discover and Prepare: Start Right**: agree what's in and out, and who enables the suppliers, before anyone configures anything.

- Concept 2, **Explore: Fit-to-Standard and the Fit-Gap Backlog**: show the standard, record only real gaps, and decide each one.

- Concept 3, **Realize: Configure in Sprints, Record Every Decision**: build in small sprints, demo often, and write every decision down.

- Concept 4, **Realize: Integrate and Migrate Data**: map, cleanse, load in mock cycles and reconcile every time.

- Concept 5, **Test: Prove It Works Before Anyone Depends on It**: trace every requirement to a test, include real suppliers, and let the client sign off on evidence.

- Concept 6, **Deploy and Run: Cutover, Go-Live and Hypercare**: rehearse the cutover, bring suppliers across in waves, support hard in hypercare, and hand over cleanly.

Six moves, any of the 12 procurement streams, any of the 11 sectors. Every project you join from now on, you'll know which move it's in and what good looks like.

**Pause and share.** Post your single biggest learning below. [pause and share]

**Go deeper.** If you want me to guide you to Lead Consultant level, I run an L3 certification and high-ticket coaching track. Join the waitlist or the Zoom showcase here: [L3 certification waitlist / Zoom showcase link: add]

**Next.** Go to Bonus 1: Client Mastery: Status, RAID and Change Requests. See you there!

**On-screen / slide cues:** Six concepts on one page; Waitlist / Zoom showcase link; Bonus 1 card
**Closing CTA:** Join the L3 waitlist; start Bonus 1.

---

## Artifacts

- [Data Load and Integration Plan](Artifacts/Data_Load_and_Integration_Plan.md)
- [Test Script Pack and Defect Log](Artifacts/Test_Script_Pack_and_Defect_Log.md)
- [Cutover and Hypercare Plan](Artifacts/Cutover_and_Hypercare_Plan.md)
- [Stage Tracker](Artifacts/Stage_Tracker.md)
- [Commitment Pledge](Artifacts/Commitment_Pledge.md)
- [Certification Waitlist Page](Artifacts/Certification_Waitlist_Page.md)

## Quiz

See [Day3_Quiz.md](Day3_Quiz.md) (8 questions).
