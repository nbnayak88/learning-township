# D2V3: Concept 2: Contracts and Suppliers: One Agreement, One Supplier Record
*Duration: 12-15 min · Purpose: Design the trusted supplier record and the contracts attached to it*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below (next video)

**Coach's script**

**Hook:** Know who you buy from, and on what terms.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Contracts and Suppliers: One Agreement, One Supplier Record**. It pairs two of the 12 procurement streams, PROC03 Contract Excellence (ASN3) and PROC04 Supplier Relationship Excellence (ASU4). Across the 11 GICS sectors that's 22 of the 132 applied courses in the meta anchor file. We'll look at it through four architecture views: capability, data, integration and decisions. [show slide: concept map]

**1. What is the concept?**

Contract Excellence covers authoring, negotiating, storing and using contracts, in SAP Ariba Contracts or S/4HANA. Supplier Relationship Excellence covers registering, qualifying, segmenting and developing suppliers, typically in SAP Ariba Supplier Lifecycle and Performance. Architecturally the key question is the supplier master: one trusted record, with its contracts attached, that every other process reads.

**2. Why is it important?**

If the supplier record is wrong, everything downstream is wrong: orders to the wrong address, payments to the wrong account, risk checks on the wrong company. And contracts nobody can find are contracts nobody follows, so negotiated prices leak away in everyday buying.

Here's a pattern you'll meet often. A company finds the same supplier registered several times across business units, each with different terms. Once registration runs through one front door and the supplier master is owned in one place, duplicates stop and buyers see one set of agreed terms. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- One trusted supplier record across every company code

- Contract terms that actually reach the purchase order

- Risk-based qualification instead of one-size-fits-all onboarding

- A base for performance, risk and AI without rework

**Sector lens.** Health Care needs supplier qualification for regulated products. Financial Services needs third-party risk controls on key contracts.

**Your template.** Open the Architecture Decision Record: Contracts and Suppliers below. Decide where the supplier record and contracts are mastered, then how every process reads them.

**Take notes.** Write down one place in your landscape where the supplier record isn't the single source of truth today. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 3, Procure-to-Pay and Supply: Order to Payment, Built to Hold.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Architecture Decision Record: Contracts and Suppliers
**Closing CTA:** Share your notes below; next video.

---
