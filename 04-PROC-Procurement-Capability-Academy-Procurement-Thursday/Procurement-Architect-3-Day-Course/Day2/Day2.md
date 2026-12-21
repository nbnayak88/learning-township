# Day 2: Skills, Concepts 1-3, Acceleration
*Procurement Architect: Design the Connected Procurement Enterprise: 12 streams. 6 design areas. One architecture from source to pay.*

## Outline

| Video | Title | Duration | Purpose | CTA |
|---|---|---|---|---|
| D2V1 | Skills | 10-12 min | Top 10 skills to reach the goal | Share your notes below; next video. |
| D2V2 | Concept 1: Strategy and Sourcing: From Category Plan to Award | 12-15 min | Design the line from category strategy to a sourcing award | Share your notes below; next video. |
| D2V3 | Concept 2: Contracts and Suppliers: One Agreement, One Supplier Record | 12-15 min | Design the trusted supplier record and the contracts attached to it | Share your notes below; next video. |
| D2V4 | Concept 3: Procure-to-Pay and Supply: Order to Payment, Built to Hold | 12-15 min | Design the flow from requisition to payment and keep supply moving | Share your notes below; next video. |
| D2V5 | Acceleration | 10-12 min | Principles to make progress faster; Trustpilot; Day 3 teaser | Leave a 5.0-star review on Trustpilot. |

## Coach scripts

### D2V1: Skills
*Duration: 10-12 min · Purpose: Top 10 skills to reach the goal*

**Beats**

- Welcome / congratulate
- Take notes / share toward the end
- Top 10 skills to achieve the goal
- CTA: share your notes (next video)

**Coach's script**

**Hook:** Ten skills. That's what separates someone who configures a module from someone who designs the whole source-to-pay landscape.

Welcome to Day 2, and congratulations on finishing Day 1! [pause]

**Take notes.** Keep a page open as we go, and share your notes towards the end. [pause]

Your Goal Card needs skills. Here are the top ten. [show slide]

1. **Systems thinking for source-to-pay**: See strategy to payment as one connected flow, not twelve tools.

2. **Capability mapping**: Describe what procurement must be able to do, independent of tools.

3. **Supplier and material master data modelling**: Model suppliers, materials, categories and prices once, correctly.

4. **Integration and network design**: Decide what's mastered where and how documents reach suppliers.

5. **Clean core and extensibility**: Extend on SAP BTP without breaking upgrades.

6. **Commercial and contract literacy**: Know where terms, prices and obligations constrain the design.

7. **Risk, compliance and sustainability design**: Build supplier risk and responsible sourcing into the architecture.

8. **Spend analytics and KPI design**: Choose the few measures that drive decisions and that finance accepts.

9. **AI architecture and governance for procurement**: Use AI on commercial data safely, explainably and with trusted data.

10. **Business case and roadmap storytelling**: Turn the design into value, waves and a story leaders fund.

Now open the Skills Scorecard below and rate yourself one to five on each. Circle your lowest two. The six concepts will build them.

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 1.

**On-screen / slide cues:** Top 10 skills slide; Skills Scorecard
**Closing CTA:** Share your notes below; next video.

---

### D2V2: Concept 1: Strategy and Sourcing: From Category Plan to Award
*Duration: 12-15 min · Purpose: Design the line from category strategy to a sourcing award*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below (next video)

**Coach's script**

**Hook:** Strategy decides where to look. Sourcing decides who wins.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Strategy and Sourcing: From Category Plan to Award**. It pairs two of the 12 procurement streams, PROC01 Autonomous Procurement Strategy (APR1) and PROC02 Intelligent Supplier Sourcing (ASR2). Across the 11 GICS sectors that's 22 of the 132 applied courses in the meta anchor file. We'll look at it through four architecture views: capability, data, integration and decisions. [show slide: concept map]

**1. What is the concept?**

Procurement strategy sets the operating model, the category taxonomy and a plan for each category: where to consolidate, where to dual source, where to negotiate. Sourcing turns the plan into events, bids and awards, in SAP Ariba Sourcing or S/4HANA. Architecturally they share one taxonomy and one pipeline from plan to award.

**2. Why is it important?**

If strategy lives in slides and sourcing lives in a tool, nobody can tell whether events deliver the plan. A shared taxonomy and a clean hand-off from award to contract make savings visible, and later let analytics and AI make sense of the data.

Here's a pattern you'll meet often. A procurement team runs many sourcing events a year but can't say which categories they cover, because each buyer names categories differently. Once one taxonomy sits under both the category plans and the events, coverage shows on one page. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- Category plans linked to real sourcing events

- Awards that trace back to strategy and forward to contracts

- One taxonomy that spend, risk and AI can all use

- Faster, more consistent sourcing cycles

**Sector lens.** In Energy, strategy is shaped by capital projects and long service contracts. In Consumer Staples, it's shaped by commodities and packaging. Same architecture, different categories.

**Your template.** Open the Architecture Decision Record: Strategy and Sourcing below. For each decision, write the options, your choice and why, so nobody has to guess later.

**Take notes.** Write down one category in your organisation where nobody can trace the last award back to a strategy. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 2, Contracts and Suppliers: One Agreement, One Supplier Record.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Architecture Decision Record: Strategy and Sourcing
**Closing CTA:** Share your notes below; next video.

---

### D2V3: Concept 2: Contracts and Suppliers: One Agreement, One Supplier Record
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

### D2V4: Concept 3: Procure-to-Pay and Supply: Order to Payment, Built to Hold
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

### D2V5: Acceleration
*Duration: 10-12 min · Purpose: Principles to make progress faster; Trustpilot; Day 3 teaser*

**Beats**

- Did you share your notes in the previous video?
- In-depth concept: principles to make progress faster
- CTA: ask for a 5.0-star review on Trustpilot
- What will be covered in Day 3; congratulate learners

**Coach's script**

**Hook:** The architects who grow fastest aren't the smartest. They follow six habits.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Three concepts down. Here's how to move faster. [show slide]

1. **Start with the supplier record**: Fix the master data before you add features.

2. **Draw before you decide**: Put the landscape on one page before any debate.

3. **Write the decision down**: Every significant choice gets an architecture decision record.

4. **Go vertical first**: Design one area in one sector fully before spreading.

5. **Reuse across sectors**: One design, eleven lenses.

6. **Teach in public**: Share your notes and diagrams within 24 hours.

**What it is.** Acceleration is compounding: small, shared, repeated actions that build architectural judgement.

**Why it matters.** Motivation fades; habits don't. Architects grow through many small, visible decisions, not one big course.

**Benefits of doing it right.** You finish sooner, retain more and build a portfolio of diagrams and decisions as you go.

**Trustpilot.** If this course is helping you, please leave us a 5.0-star review on Trustpilot. It helps other professionals find us. [Trustpilot review link: add]

**Day 3 teaser.** Tomorrow: quality and spend, risk and intelligence, AI and integration, then your journey and the whole picture. Honestly, you may not want to see how connected all 132 courses really are. If you're brave, come back.

Congratulations on finishing Day 2!

**On-screen / slide cues:** Six acceleration principles; Trustpilot link
**Closing CTA:** Leave a 5.0-star review on Trustpilot.

---

## Artifacts

- [Top 10 Skills Scorecard](Artifacts/Top_10_Skills_Scorecard.md)
- [Architecture Decision Record: Strategy and Sourcing](Artifacts/Architecture_Decision_Record_Strategy_and_Sourcing.md)
- [Architecture Decision Record: Contracts and Suppliers](Artifacts/Architecture_Decision_Record_Contracts_and_Suppliers.md)
- [Architecture Decision Record: Procure-to-Pay and Supply](Artifacts/Architecture_Decision_Record_Procure_to_Pay_and_Supply.md)
- [Acceleration Plan](Artifacts/Acceleration_Plan.md)

## Quiz

See [Day2_Quiz.md](Day2_Quiz.md) (8 questions).
