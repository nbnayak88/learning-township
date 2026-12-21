# Day 3: Concepts 4-6, Journey, Connect the Dots
*CX Consulting: Deliver SAP Customer Experience from Discover to Hypercare: Six moves. One go-live. Customers who never notice the switch.*

## Outline

| Video | Title | Duration | Purpose | CTA |
|---|---|---|---|---|
| D3V1 | Concept 4: Realize: Integrate and Migrate Customer Data | 12-15 min | Plan front-to-back integrations and data loads, run mock loads and reconcile | Share your notes below; next video. |
| D3V2 | Concept 5: Test: Prove the Journey Works Before a Customer Feels It | 12-15 min | Test strategy, journey scripts, SIT, UAT and defect triage | Share your notes below; next video. |
| D3V3 | Concept 6: Deploy and Run: Cutover, Go-Live and Hypercare | 12-15 min | Cutover plan, go/no-go, hypercare and handover | Share your notes below; next video. |
| D3V4 | Journey | 10-12 min | Stages, commitment and the pledge | Share your Commitment Pledge below. |
| D3V5 | Connect Dots | 10-12 min | Recap, biggest learnings, L3 waitlist, Bonus 1 | Join the L3 waitlist; start Bonus 1. |

## Coach scripts

### D3V1: Concept 4: Realize: Integrate and Migrate Customer Data
*Duration: 12-15 min · Purpose: Plan front-to-back integrations and data loads, run mock loads and reconcile*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below (next video)

**Coach's script**

**Hook:** Your configuration is only as good as the customer data you load into it.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Realize: Integrate and Migrate Customer Data**. It's the connect-and-load half of Realize, and it's where most CX surprises hide. [show slide: concept map]

**1. What is the concept?**

Integration connects the front office to the systems around it: S/4HANA for business partners, products, prices and orders, plus commerce, marketing and the contact centre, using SAP Integration Suite and SAP's prepackaged content where it exists. Data migration moves customers and history in: you map fields, cleanse and de-duplicate, load with the product's import tools in mock cycles, and reconcile after every load.

**2. Why is it important?**

Bad customer data breaks everything downstream: duplicates, wrong quote prices, campaigns without consent. Untested integrations fail on the first real order. Mock loads find problems in month three, not go-live week.

Here's a pattern you'll meet often. A first mock load shows the same customer several times, because the old CRM and the ERP kept separate customer lists. Found in mock one, the client had weeks to agree the business partner master and clean the source, instead of fixing duplicates live. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- Clean, de-duplicated, reconciled customer data on day one

- Integrations proven end to end before go-live

- Fewer quote, order and ticket errors after go-live

- A repeatable load plan for future countries and brands

**In your stream and sector.** Business partner replication, quotes and orders into S/4HANA order-to-cash, and consent into marketing are the classic CX paths. Consumer sectors add high order volumes; Industrials adds dealers; Utilities and Communication Services add contracts and billing.

**Your template.** Open the Data Load and Integration Plan below. List every data object and interface, then track each mock cycle and its reconciliation result.

**Take notes.** Write down one customer data quality problem you'd look for in your client's source data before the first load. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 5, Test: Prove the Journey Works Before a Customer Feels It.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Data Load and Integration Plan
**Closing CTA:** Share your notes below; next video.

---

### D3V2: Concept 5: Test: Prove the Journey Works Before a Customer Feels It
*Duration: 12-15 min · Purpose: Test strategy, journey scripts, SIT, UAT and defect triage*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below (next video)

**Coach's script**

**Hook:** Hope isn't a test strategy, and in CX the customer finds what you didn't test.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Test: Prove the Journey Works Before a Customer Feels It**. Testing runs through Realize and peaks just before Deploy. [show slide: concept map]

**1. What is the concept?**

Testing proves the solution meets the agreed requirements. A test strategy sets the levels: unit tests, system integration testing across front and back office, user acceptance testing by reps, agents and marketers, and regression after fixes and product updates. Scripts follow whole journeys, such as email to resolved case, trace back to backlog IDs, and defects go through a daily triage.

**2. Why is it important?**

In CX an untested scenario reaches the customer: a wrong price, an unanswered email, an ignored opt-out. User acceptance testing is also the client's sign-off, which protects you and them.

Here's a pattern you'll meet often. A team tests ticket creation on screen but never sends a real email to the support address. In week one live, customer emails create no tickets. Scripts traced to the backlog would have shown the email channel had no test. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- Every requirement traced to a passed journey test

- Defects found and fixed before customers see them

- Client sign-off based on evidence

- A regression pack you rerun after every product update

**In your stream and sector.** Sales needs tests for every quote and approval path, service for every channel and queue, commerce for checkout and order handoff, marketing for opt-outs. Consumer sectors also need performance tests before peak season.

**Your template.** Open the Journey Test Pack and Defect Log below. Write one script per journey with expected results at each hand-off, then log every defect with a severity and an owner.

**Take notes.** Write down one journey from your stream that you think most teams forget to test end to end. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 6, Deploy and Run: Cutover, Go-Live and Hypercare.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Journey Test Pack and Defect Log
**Closing CTA:** Share your notes below; next video.

---

### D3V3: Concept 6: Deploy and Run: Cutover, Go-Live and Hypercare
*Duration: 12-15 min · Purpose: Cutover plan, go/no-go, hypercare and handover*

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

Deploy is the controlled move to production: an hour-by-hour cutover plan, final delta loads of open opportunities and tickets, switching every integration and channel to production, and a go/no-go decision. Run starts with hypercare, extra support with daily check-ins, and ends with a formal handover to support with documentation and known issues.

**2. Why is it important?**

Most go-live failures come from missed steps, not wrong configuration: a channel still pointing at test, an interface left off, a load in the wrong order. In CX customers see them within hours. A rehearsed cutover protects everyone.

Here's a pattern you'll meet often. On cutover night the team finds the order integration to S/4HANA still points at the test system. Because every interface had an owner and a check, it was caught at 9 PM, not when the first customer order went missing. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- A predictable go-live with named owners for every step

- Faster problem resolution in the first weeks

- A support team that can actually run the system

- A client who calls you for the next phase

**In your stream and sector.** Commerce go-lives avoid peak trading. Service go-lives line up with contact centre staffing. Subscription billing go-lives line up with billing cycles. Global rollouts go in waves by country or brand.

**Your template.** Open the Cutover and Hypercare Plan below. List every cutover step with an owner and a check, rehearse it once, then plan hypercare and handover.

**Take notes.** Write down the one cutover step you'd double-check on your next CX project. [pause]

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

- **STARTER (Associate CX Consultant)** | Time: 0-6 months | Skills: Skills 1, 3, 7, 8 | Traits: Curious, careful, coachable. You'll know you're there when: you can configure one product area in a test tenant, write its workbook and run a test cycle.

- **PRO (CX Product Consultant)** | Time: 6-24 months | Skills: Skills 1-9 | Traits: Ownership, client-ready, calm under pressure. You'll know you're there when: you lead Fit-to-Standard workshops and own a product area, such as sales or service, from Explore to go-live.

- **STAR (Lead CX Consultant)** | Time: 2-5 years | Skills: All 10 skills | Traits: Trusted advisor, commercial, a mentor to others. You'll know you're there when: you lead multi-product delivery, handle escalations, scope new phases and are ready for the CX Architect path.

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

- Concept 1, **Discover and Prepare: Start Right**: agree which products, channels and teams are in and out before anyone configures anything.

- Concept 2, **Explore: Fit-to-Standard and the Fit-Gap Backlog**: show the standard, record only real gaps, and decide each one.

- Concept 3, **Realize: Configure in Sprints, Record Every Decision**: build in small sprints, demo to real users, and write every decision down.

- Concept 4, **Realize: Integrate and Migrate Customer Data**: agree the customer master, then map, cleanse, load in mock cycles and reconcile every time.

- Concept 5, **Test: Prove the Journey Works Before a Customer Feels It**: test whole journeys across every channel, and let the client sign off on evidence.

- Concept 6, **Deploy and Run: Cutover, Go-Live and Hypercare**: rehearse the cutover, switch every channel deliberately, support hard in hypercare and hand over cleanly.

Six moves, any of the 12 CX streams, any of the 11 sectors. Every customer project you join from now on, you'll know which move it's in and what good looks like.

**Pause and share.** Post your single biggest learning below. [pause and share]

**Go deeper.** If you want me to guide you to Lead CX Consultant level, I run an L3 certification and high-ticket coaching track. Join the waitlist or the Zoom showcase here: [L3 certification waitlist / Zoom showcase link: add]

**Next.** Go to Bonus 1: Client Mastery: Status, RAID and Change Requests Across Sales, Service and Marketing. See you there!

**On-screen / slide cues:** Six concepts on one page; Waitlist / Zoom showcase link; Bonus 1 card
**Closing CTA:** Join the L3 waitlist; start Bonus 1.

---

## Artifacts

- [Data Load and Integration Plan](Artifacts/Data_Load_and_Integration_Plan.md)
- [Journey Test Pack and Defect Log](Artifacts/Journey_Test_Pack_and_Defect_Log.md)
- [Cutover and Hypercare Plan](Artifacts/Cutover_and_Hypercare_Plan.md)
- [Stage Tracker](Artifacts/Stage_Tracker.md)
- [Commitment Pledge](Artifacts/Commitment_Pledge.md)
- [Certification Waitlist Page](Artifacts/Certification_Waitlist_Page.md)

## Quiz

See [Day3_Quiz.md](Day3_Quiz.md) (8 questions).
