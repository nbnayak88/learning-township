# D2V4: Concept 3: Procure-to-Pay and Supply: Order to Payment, Built to Hold
*Duration: 12-15 min · Purpose: Design the flow from requisition to payment and keep supply moving*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below

**Coach's script**

**Hook:** The best strategy is worthless if the order never arrives.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Procure-to-Pay and Supply: Order to Payment, Built to Hold**. It pairs two of the 12 procurement streams, PROC05 Autonomous Procure-to-Pay (APO5) and PROC06 Resilient Supply Operations (ARI6). Across the 11 GICS sectors that's 22 of the 132 applied courses in the meta anchor file. We'll look at it through four architecture views: capability, data, integration and decisions. [show slide: concept map]

**1. What is the concept?**

Procure-to-Pay covers requisition, approval, order, receipt, invoice and payment, across SAP Ariba Buying and Invoicing, SAP S/4HANA Sourcing and Procurement and SAP Business Network, with services and external workforce often in SAP Fieldglass. Resilient Supply Operations keeps that flow working when suppliers, routes or demand change. Architecturally the questions are where each document is created, how it reaches the supplier and how exceptions are handled.

**2. Why is it important?**

This is where most of the money and most of the people touch procurement. A messy design means off-contract buying, stuck invoices, late payments and suppliers who stop prioritising you. Resilience adds the question nobody asks until it hurts: what happens when the only supplier for a critical item can't deliver?

Here's a pattern you'll meet often. A manufacturer runs indirect buying in one system and direct materials in another, with suppliers getting orders by email, portal and phone. Splitting cleanly by spend type and moving suppliers to one network channel cuts invoice exceptions and warns planners early when a confirmation comes back late. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- Buying that follows contracts and catalogues by default

- Fewer invoice exceptions and on-time payment

- One channel to suppliers for orders, confirmations and invoices

- Early warning when supply is at risk

**Sector lens.** Industrials and Materials depend on direct materials and planning-driven orders. Information Technology leans on services and contingent labour. Utilities needs emergency buying that still stays compliant.

**Your template.** Open the Architecture Decision Record: Procure-to-Pay and Supply below. Decide where each document is created and how it reaches the supplier, then plan the exceptions.

**Take notes.** Write down the critical item in your organisation with only one supplier, and what happens if it can't deliver. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Acceleration.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Architecture Decision Record: Procure-to-Pay and Supply
**Closing CTA:** Share your notes below; next video.

---
