# D2V2: Concept 1: Close and Payables: Record to Report Meets Procure to Pay
*Duration: 12-15 min · Purpose: Design the ledger backbone and the payables flow that feeds it*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below (next video)

**Coach's script**

**Hook:** A fast close starts with clean payables.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Close and Payables: Record to Report Meets Procure to Pay**. It pairs two of the 12 Finance streams, FI01 Autonomous Financial Close (AFR1) and FI02 Autonomous Payables (APT2). Across the 11 GICS sectors that's 22 of the 132 applied courses in the meta anchor file. We'll look at it through four architecture views: capability, data, integration and decisions. [show slide: concept map]

**1. What is the concept?**

The close is how the business turns a month of transactions into numbers it can sign. In SAP S/4HANA it runs on the Universal Journal, with Advanced Financial Closing to orchestrate the tasks and Group Reporting for consolidation. Payables is the largest daily feed into that ledger: invoices received, matched, approved and paid. Architecturally, the ledger design is the foundation slab and payables is the busiest door into it.

**2. Why is it important?**

Most slow closes aren't slow because of the close itself. They're slow because of what arrives late or dirty: unmatched invoices, missing accruals, manual journals to fix upstream errors. Design the ledger and the payables flow together and the close gets shorter without heroics.

Here's a pattern you'll meet often. A group closes in its ERP but keeps a large spreadsheet of manual accruals because invoices arrive and get approved late. Once invoice capture, matching and approval are designed as one flow into the ledger, the spreadsheet shrinks and the close conversation shifts from chasing numbers to explaining them. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- One ledger design every company code follows

- Fewer manual journals and accruals at period end

- A close orchestrated as a task list, not a memory

- Payables that pay on time and capture every discount the business negotiated

**Sector lens.** In Energy, joint venture accounting shapes the ledger. In Financial Services, parallel accounting for several standards is the norm. In Real Estate, lease accounting touches both the ledger and payables. Same architecture, different weight.

**Your template.** Open the Architecture Decision Record: Close and Payables below. For each decision, write the options, your choice and why, so nobody has to guess later.

**Take notes.** Write down the one manual step in your organisation's close that exists only because something upstream arrives late. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 2, Revenue and Tax: Order to Cash, Invoice to Return.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Architecture Decision Record: Close and Payables
**Closing CTA:** Share your notes below; next video.

---
