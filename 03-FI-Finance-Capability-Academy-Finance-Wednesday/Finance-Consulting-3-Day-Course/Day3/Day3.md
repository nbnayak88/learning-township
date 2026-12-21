# Day 3: Concepts 4-6, Journey, Connect the Dots
*Finance Consulting: Deliver SAP S/4HANA Finance from Discover to Hypercare: Six moves. One clean close. A CFO who trusts you.*

## Outline

| Video | Title | Duration | Purpose | CTA |
|---|---|---|---|---|
| D3V1 | Concept 4: Realize: Integrate and Migrate Data | 12-15 min | Plan integrations and balance loads, run mock loads and reconcile | Share your notes below; next video. |
| D3V2 | Concept 5: Test: Prove It Works Before Anyone Depends on It | 12-15 min | Test strategy, scripts, SIT, UAT, close test and defect triage | Share your notes below; next video. |
| D3V3 | Concept 6: Deploy and Run: Period-End Cutover, Go-Live and Hypercare | 12-15 min | Period-end cutover plan, go/no-go, hypercare through the first close, handover | Share your notes below; next video. |
| D3V4 | Journey | 10-12 min | Stages, commitment and the pledge | Share your Commitment Pledge below. |
| D3V5 | Connect Dots | 10-12 min | Recap, biggest learnings, L3 waitlist, Bonus 1 | Join the L3 waitlist; start Bonus 1. |

## Coach scripts

### D3V1: Concept 4: Realize: Integrate and Migrate Data
*Duration: 12-15 min · Purpose: Plan integrations and balance loads, run mock loads and reconcile*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below (next video)

**Coach's script**

**Hook:** A new ledger is only as good as the opening balances you load into it.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Realize: Integrate and Migrate Data**. It's the connect-and-load half of Realize, and it's where most surprises hide. [show slide: concept map]

**1. What is the concept?**

Integration connects S/4HANA Finance to banks, payroll, tax, logistics and other ERPs, using standard interfaces and SAP Integration Suite. Data migration moves the opening position into the new system: general ledger balances, open payables and receivables, and fixed assets. You load with the SAP S/4HANA Migration Cockpit in mock cycles and reconcile after every load.

**2. Why is it important?**

Opening balances that don't tie break trust on day one, and open items on the wrong account break the first payment run. Mock loads and reconciliation find problems in month three instead of go-live week.

Here's a pattern you'll meet often. In the first mock load, open receivables don't tie to the legacy control account. The cause is old customer credit balances parked in a suspense account. Found in mock load one, it was cleaned up in the source instead of explained to auditors after go-live. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- Opening balances that tie to the cent on day one

- Subledgers that agree with the general ledger

- Bank, payroll and tax interfaces proven end to end before go-live

- A repeatable load plan for the next company code or country

**In your stream and sector.** The classic finance paths are bank statements and payment files, payroll postings, procurement and sales postings, and tax reporting through SAP Document and Reporting Compliance. Groups with several ERPs often add central finance. Energy and Materials add asset-heavy loads; Financial Services adds regulatory feeds.

**Your template.** Open the Balance Load and Integration Plan below. List every data object and interface, then track each mock cycle and its reconciliation result.

**Take notes.** Write down one balance or open item you'd check in your client's legacy data before the first load. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 5, Test: Prove It Works Before Anyone Depends on It.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Balance Load and Integration Plan
**Closing CTA:** Share your notes below; next video.

---

### D3V2: Concept 5: Test: Prove It Works Before Anyone Depends on It
*Duration: 12-15 min · Purpose: Test strategy, scripts, SIT, UAT, close test and defect triage*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below (next video)

**Coach's script**

**Hook:** Hope isn't a test strategy, and it definitely isn't a close strategy.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Test: Prove It Works Before Anyone Depends on It**. Testing runs through Realize and peaks just before Deploy. [show slide: concept map]

**1. What is the concept?**

Testing proves the solution meets the agreed requirements. A test strategy sets the levels: unit tests for each setting, system integration testing across interfaces, user acceptance testing by the finance team, a full period-end close test, and regression after fixes. Test scripts trace back to backlog IDs, and defects are logged, prioritised and fixed in a daily triage.

**2. Why is it important?**

Untested scenarios become production incidents, and in finance that means wrong payments, misstated balances or a close that slips. User acceptance testing is also finance's evidence-based sign-off.

Here's a pattern you'll meet often. A team tests postings thoroughly but never runs a full month-end close in the test system. The first real close finds that foreign currency revaluation posts to the wrong accounts and the accruals don't reverse. A close test traced to the backlog would have shown that those requirements had no test. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- Every requirement traced to a passed test

- Defects found and fixed before finance users see them

- Sign-off based on evidence, which auditors respect

- A regression pack you reuse after every release

**In your stream and sector.** Treasury needs payment and statement files tested with each bank. Tax needs e-invoices and statutory reports tested per country. Asset Accounting needs a depreciation run tested. Financial Services needs test evidence auditors accept.

**Your template.** Open the Test Script Pack and Defect Log below. Write one script per scenario with the expected posting, then log every defect with a severity and an owner.

**Take notes.** Write down one period-end step from your stream that you think most teams forget to test. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 6, Deploy and Run: Period-End Cutover, Go-Live and Hypercare.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Test Script Pack and Defect Log
**Closing CTA:** Share your notes below; next video.

---

### D3V3: Concept 6: Deploy and Run: Period-End Cutover, Go-Live and Hypercare
*Duration: 12-15 min · Purpose: Period-end cutover plan, go/no-go, hypercare through the first close, handover*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below (next video)

**Coach's script**

**Hook:** A calm go-live is planned, rehearsed and boring. Make it boring.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Deploy and Run: Period-End Cutover, Go-Live and Hypercare**. It covers SAP Activate's Deploy and Run phases. [show slide: concept map]

**1. What is the concept?**

Deploy is the controlled move to production, timed to a period end: close the legacy period, load and reconcile final balances, open the new posting period, switch interfaces and make a go/no-go decision. Run starts with hypercare, which in finance lasts at least through the first month-end close, and ends with a formal handover to support.

**2. Why is it important?**

Most finance go-live problems come from missed steps, not wrong configuration: a posting period not opened, a bank interface still on test, balances loaded before the legacy close was final. A rehearsed cutover protects the client and your reputation.

Here's a pattern you'll meet often. On cutover night the team realises the bank payment interface was never switched from the test connection. Because the cutover plan had a named owner and a check for every interface, it was caught that evening instead of on the first payment run. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- A predictable go-live with named owners for every step

- A first close on the new system that finishes on time

- A support team that can actually run the close

- A client who calls you for the next phase

**In your stream and sector.** Finance go-lives line up with period ends, often the start of a fiscal year. Global rollouts go live in waves by company code or country. Retail and Consumer sectors avoid peak trading periods.

**Your template.** Open the Period-End Cutover and Hypercare Plan below. List every cutover step with an owner and a check, rehearse it once, then plan hypercare through the first close and the handover.

**Take notes.** Write down the one cutover step you'd double-check on your next finance go-live. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Journey.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Period-End Cutover and Hypercare Plan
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

- **STARTER (Associate Consultant)** | Time: 0-6 months | Skills: Skills 1, 3, 4, 8 | Traits: Curious, careful, coachable. You'll know you're there when: you can configure one stream's core settings in a sandbox, write its workbook and post and explain test entries.

- **PRO (Finance Consultant)** | Time: 6-24 months | Skills: Skills 1-9 | Traits: Ownership, client-ready, calm under pressure. You'll know you're there when: you lead Fit-to-Standard workshops and own a stream from Explore to the first close after go-live.

- **STAR (Lead Finance Consultant)** | Time: 2-5 years | Skills: All 10 skills | Traits: Trusted advisor, commercial, a mentor to others. You'll know you're there when: you lead multi-stream delivery, handle escalations with the CFO's team, scope new phases and are ready for the Finance Architect path.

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

**Hook:** You started with a list of configuration steps. You're finishing with a way of delivering.

Congratulations! You've finished all three days. [pause]

**Connect the dots.** [show slide]

- Concept 1, **Discover and Prepare: Start Right**: agree what's in and out, and the go-live period, before anyone configures anything.

- Concept 2, **Explore: Fit-to-Standard and the Fit-Gap Backlog**: show the standard, record only real gaps, and decide each one.

- Concept 3, **Realize: Configure in Sprints, Record Every Decision**: build in small sprints, demo with real postings, and write every decision down.

- Concept 4, **Realize: Integrate and Migrate Data**: map, cleanse, load in mock cycles and tie out every balance.

- Concept 5, **Test: Prove It Works Before Anyone Depends on It**: trace every requirement to a test, run a full close, and let finance sign off on evidence.

- Concept 6, **Deploy and Run: Period-End Cutover, Go-Live and Hypercare**: rehearse the period-end cutover, stay close through the first close, and hand over cleanly.

Six moves, any of the 12 Finance streams, any of the 11 sectors. Every finance project you join from now on, you'll know which move it's in and what good looks like.

**Pause and share.** Post your single biggest learning below. [pause and share]

**Go deeper.** If you want me to guide you to Lead Finance Consultant level, I run an L3 certification and high-ticket coaching track. Join the waitlist or the Zoom showcase here: [L3 certification waitlist / Zoom showcase link: add]

**Next.** Go to Bonus 1: Client Mastery: Status, RAID and Change Requests with the Finance Office. See you there!

**On-screen / slide cues:** Six concepts on one page; Waitlist / Zoom showcase link; Bonus 1 card
**Closing CTA:** Join the L3 waitlist; start Bonus 1.

---

## Artifacts

- [Balance Load and Integration Plan](Artifacts/Balance_Load_and_Integration_Plan.md)
- [Test Script Pack and Defect Log](Artifacts/Test_Script_Pack_and_Defect_Log.md)
- [Period-End Cutover and Hypercare Plan](Artifacts/Period_End_Cutover_and_Hypercare_Plan.md)
- [Stage Tracker](Artifacts/Stage_Tracker.md)
- [Commitment Pledge](Artifacts/Commitment_Pledge.md)
- [Certification Waitlist Page](Artifacts/Certification_Waitlist_Page.md)

## Quiz

See [Day3_Quiz.md](Day3_Quiz.md) (8 questions).
