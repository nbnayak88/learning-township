# D3V1: Concept 4: Realize: Integrate and Migrate Data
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
