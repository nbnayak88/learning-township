# D3V1: Concept 4: Realize: Integrate and Migrate Data
*Duration: 12-15 min · Purpose: Plan integrations, master data, stock and open-order loads, and reconcile*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below (next video)

**Coach's script**

**Hook:** Your configuration is only as good as the data you load into it.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Realize: Integrate and Migrate Data**. It's the connect-and-load half of Realize, and it's where most supply chain surprises hide. [show slide: concept map]

**1. What is the concept?**

Integration connects S/4HANA with the systems around it, using standard integrations and SAP Integration Suite. Data migration moves the client's master data, stock balances and open orders into the new system: you map fields, cleanse data, load it with the SAP S/4HANA Migration Cockpit in mock cycles, and reconcile quantities and values after every load.

**2. Why is it important?**

Bad master data breaks everything downstream: wrong plans, wrong picks, wrong shipments. Open orders that don't migrate cleanly mean missed receipts and deliveries in week one. Mock loads and reconciliation find problems in month three instead of go-live week.

Here's a pattern you'll meet often. A first mock load of stock doesn't match the legacy totals. The cause is units of measure: the old system counted some materials in pallets, the new one in pieces, with no conversion maintained. Because it surfaced in mock load one, the client fixed it calmly over several weeks instead of during the stock count. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- Clean, reconciled stock and open orders on day one

- Integrations proven end to end before go-live

- Fewer planning, picking and shipping errors after go-live

- A repeatable load plan for the next plant or warehouse wave

**In your stream and sector.** The classic paths are S/4HANA to Integrated Business Planning for master data and orders, to Extended Warehouse Management for deliveries, to Transportation Management for freight, to SAP Digital Manufacturing for production orders, and purchase orders out to SAP Business Network. Industrials adds machine data; Consumer Staples adds retailer EDI.

**Your template.** Open the Data Load and Integration Plan below. List every data object and interface, then track each mock cycle and its reconciliation result.

**Take notes.** Write down one master data problem you'd look for in your client's source data before the first load. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 5, Test: Prove It Works Before Anyone Depends on It.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Data Load and Integration Plan
**Closing CTA:** Share your notes below; next video.

---
