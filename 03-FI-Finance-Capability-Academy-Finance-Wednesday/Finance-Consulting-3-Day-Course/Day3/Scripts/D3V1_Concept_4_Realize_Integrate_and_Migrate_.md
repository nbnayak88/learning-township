# D3V1: Concept 4: Realize: Integrate and Migrate Data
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
