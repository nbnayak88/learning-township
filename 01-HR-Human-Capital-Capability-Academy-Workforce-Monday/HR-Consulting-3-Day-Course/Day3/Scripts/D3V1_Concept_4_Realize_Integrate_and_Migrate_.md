# D3V1: Concept 4: Realize: Integrate and Migrate Data
*Duration: 12-15 min · Purpose: Plan integrations and data loads, run mock loads and reconcile*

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

Integration connects SuccessFactors to the systems around it: payroll, finance, identity, time clocks and partners, using standard integrations, Integration Center or SAP Integration Suite. Data migration moves the client's history into the new system: you map fields, cleanse data, load it with import templates in mock cycles, and reconcile counts and values after every load.

**2. Why is it important?**

Bad data breaks everything downstream: wrong pay, wrong reports, wrong access. Integrations that aren't tested end to end fail on the first payroll run. Mock loads and reconciliation are how you find problems in month three instead of go-live week.

Here's a pattern you'll meet often. A first mock load shows 400 employees without a manager. The cause is a legacy system that stored managers by name, not by ID. Because it surfaced in mock load one, the client had six weeks to fix the source data instead of fixing it live. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- Clean, reconciled data on day one

- Integrations proven end to end before go-live

- Fewer payroll and access errors after go-live

- A repeatable load plan for future waves or countries

**In your stream and sector.** Employee Central to Employee Central Payroll replication, Recruiting to Onboarding to Employee Central, and HR to finance cost postings are the classic integration paths in HR. Manufacturing and Energy often add time clocks; Financial Services adds identity and compliance feeds.

**Your template.** Open the Data Load and Integration Plan below. List every data object and interface, then track each mock cycle and its reconciliation result.

**Take notes.** Write down one data quality problem you'd look for in your client's source data before the first load. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 5, Test: Prove It Works Before Anyone Depends on It.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Data Load and Integration Plan
**Closing CTA:** Share your notes below; next video.

---
