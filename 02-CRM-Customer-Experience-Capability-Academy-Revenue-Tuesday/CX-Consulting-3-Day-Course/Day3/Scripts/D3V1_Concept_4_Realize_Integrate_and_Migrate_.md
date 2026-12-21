# D3V1: Concept 4: Realize: Integrate and Migrate Customer Data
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
