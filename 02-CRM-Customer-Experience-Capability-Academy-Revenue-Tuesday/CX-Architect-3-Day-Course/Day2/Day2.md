# Day 2: Skills, Concepts 1-3, Acceleration
*CX Architect: Design the Connected Customer Enterprise: 12 streams. 6 design decisions. One architecture of the customer.*

## Outline

| Video | Title | Duration | Purpose | CTA |
|---|---|---|---|---|
| D2V1 | Skills | 10-12 min | Top 10 skills to reach the goal | Share your notes below; next video. |
| D2V2 | Concept 1: Customer Core and Engagement: One Customer, Every Conversation | 12-15 min | Design the single trusted customer record and the engagement built on it | Share your notes below; next video. |
| D2V3 | Concept 2: Revenue and Commerce: From Lead to Cart to Order | 12-15 min | Design sales and commerce on shared products, prices, quotes and orders | Share your notes below; next video. |
| D2V4 | Concept 3: Service and Experience: Solve It, Then Ask How It Felt | 12-15 min | Design service and experience feedback to work as one loop | Share your notes below; next video. |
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

**Hook:** Ten skills. That's what separates someone who configures a CRM from someone who designs the whole customer landscape.

Welcome to Day 2, and congratulations on finishing Day 1! [pause]

**Take notes.** Keep a page open as we go, and share your notes towards the end. [pause]

Your Goal Card needs skills. Here are the top ten. [show slide]

1. **Systems thinking for customer journeys**: See lead to cash and issue to resolution as connected flows, not twelve products.

2. **Capability mapping**: Describe what sales, service, marketing and commerce must be able to do, independent of tools.

3. **Customer data modelling**: Model accounts, contacts, consumers and consent once, correctly.

4. **Integration and data-flow design**: Decide what's mastered where and how it moves between front and back office.

5. **Clean core and extensibility**: Extend on SAP BTP without breaking upgrades.

6. **Order-to-cash and billing literacy**: Know where pricing, orders, subscriptions and billing constrain the design.

7. **Privacy, consent and security design**: Design consent, access and data protection into the architecture.

8. **Customer analytics and KPI design**: Choose the few measures that drive revenue and service decisions.

9. **AI architecture and governance for CX**: Use AI on customer data safely, explainably and with trusted data.

10. **Business case and roadmap storytelling**: Turn the design into value, waves and a story leaders fund.

Now open the Skills Scorecard below and rate yourself one to five on each. Circle your lowest two. The six concepts will build them.

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 1.

**On-screen / slide cues:** Top 10 skills slide; Skills Scorecard
**Closing CTA:** Share your notes below; next video.

---

### D2V2: Concept 1: Customer Core and Engagement: One Customer, Every Conversation
*Duration: 12-15 min · Purpose: Design the single trusted customer record and the engagement built on it*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below (next video)

**Coach's script**

**Hook:** One customer, one record, every conversation built on it.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Customer Core and Engagement: One Customer, Every Conversation**. It pairs two of the 12 CX streams, CRM01 Connected Customer Enterprises (ACM1) and CRM02 Autonomous Customer Engagement (AMK2). Across the 11 GICS sectors that's 22 of the 132 applied courses in the meta anchor file. We'll look at it through four architecture views: capability, data, integration and decisions. [show slide: concept map]

**1. What is the concept?**

The Customer Core is the single trusted view of each customer: accounts, contacts, consumers, relationships and consent, usually anchored on the business partner shared with S/4HANA. Engagement, with tools such as SAP Emarsys Customer Engagement, builds every campaign and conversation on that core. Architecturally it's the foundation slab: everything else reads from it.

**2. Why is it important?**

If the customer record is wrong, every downstream decision is wrong: the campaign goes to the wrong person, the quote goes to the wrong address, the opt-out gets ignored. Many CX programmes struggle not on clever features but because customer data and consent didn't agree across systems from day one.

Here's a pattern you'll meet often. A company has the same customer in its CRM, its ERP and its marketing tool, each with different details and different consent. Once one system masters the customer and consent flows from one place, marketing stops arguing with sales about lists and starts arguing about offers. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- One customer view across brands, channels and countries

- Consent that's respected everywhere it should be

- Engagement built on trusted data, not exported lists

- A stable base for commerce, service and AI without rework

**Sector lens.** In Consumer Staples the core is mostly consumers and loyalty. In Industrials it's accounts, dealers and buying centres. In Health Care consent rules shape the whole design. Same architecture, different data.

**Your template.** Open the Architecture Decision Record: Customer Core and Engagement below. For each decision, write the options, your choice and why, so nobody has to guess later.

**Take notes.** Write down one place in your landscape where the customer record isn't the single source of truth today. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 2, Revenue and Commerce: From Lead to Cart to Order.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Architecture Decision Record: Customer Core and Engagement
**Closing CTA:** Share your notes below; next video.

---

### D2V3: Concept 2: Revenue and Commerce: From Lead to Cart to Order
*Duration: 12-15 min · Purpose: Design sales and commerce on shared products, prices, quotes and orders*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below (next video)

**Coach's script**

**Hook:** Whether a customer buys from a rep or a website, it should be one price, one product and one order.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Revenue and Commerce: From Lead to Cart to Order**. It pairs two of the 12 CX streams, CRM03 Intelligent Revenue Organizations (ASL3) and CRM04 Digital Commerce Enterprises (ACO4). Across the 11 GICS sectors that's 22 of the 132 applied courses in the meta anchor file. We'll look at it through four architecture views: capability, data, integration and decisions. [show slide: concept map]

**1. What is the concept?**

Intelligent Revenue covers the sales side: leads, opportunities, forecasting and quoting, with SAP Sales Cloud and SAP CPQ. Digital Commerce covers buying online, B2B or B2C, with SAP Commerce Cloud. Architecturally both depend on the same product, price and order data, and both hand orders to the back office.

**2. Why is it important?**

When sales and commerce run on different catalogues and prices, customers see two companies. Reps undercut the website, the website promises what the ERP can't deliver, and finance reconciles the difference by hand.

Here's a pattern you'll meet often. A manufacturer's distributors order online while reps quote large deals offline, from a different price list. Once both read prices and products from one source and the rep can see the customer's online cart, the arguments about who owns the deal fade and quote errors drop. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- One price and product truth across reps and web

- Faster, more accurate quotes

- Orders that land in the back office cleanly

- A sales and commerce experience customers recognise as one company

**Sector lens.** Consumer Discretionary runs high-volume B2C commerce with peaks. Industrials and Materials run complex B2B quoting and configuration. Information Technology often sells through partners and marketplaces.

**Your template.** Open the Architecture Decision Record: Revenue and Commerce below. Agree where products, prices, quotes and orders are mastered before you design either channel.

**Take notes.** Write down one place where your sales team and your website disagree on price, product or stock. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 3, Service and Experience: Solve It, Then Ask How It Felt.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Architecture Decision Record: Revenue and Commerce
**Closing CTA:** Share your notes below; next video.

---

### D2V4: Concept 3: Service and Experience: Solve It, Then Ask How It Felt
*Duration: 12-15 min · Purpose: Design service and experience feedback to work as one loop*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below

**Coach's script**

**Hook:** Service tells you what happened; experience tells you how it felt.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Service and Experience: Solve It, Then Ask How It Felt**. It pairs two of the 12 CX streams, CRM05 Autonomous Customer Service (ACS5) and CRM06 Exceptional Customer Experiences (ACX6). Across the 11 GICS sectors that's 22 of the 132 applied courses in the meta anchor file. We'll look at it through four architecture views: capability, data, integration and decisions. [show slide: concept map]

**1. What is the concept?**

Autonomous Customer Service resolves customer issues across channels with cases, knowledge, routing and self-service, for example in SAP Service Cloud. Exceptional Customer Experiences measures how customers feel at the moments that matter, with tools such as Qualtrics CX, and acts on it. Architecturally you join operational data (what happened) with experience data (how it felt) and close the loop.

**2. Why is it important?**

A fast case closure means nothing if the customer still leaves. Experience data explains what service numbers can't, and closing the loop turns a bad score into a callback instead of a lost customer.

Here's a pattern you'll meet often. A service team hits its resolution targets, yet complaints keep rising. Linking post-case feedback to case data shows the real issue: customers had to repeat themselves after every transfer. One routing and knowledge change does more than any new target. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- Faster resolution across channels

- Customers who don't have to repeat themselves

- Experience insight tied to real cases

- Closed-loop follow-up that keeps customers

**Sector lens.** Utilities and Energy need outage and field service patterns. Financial Services needs complaint handling that meets regulators' rules. Health Care needs sensitive data kept to the right people.

**Your template.** Open the Architecture Decision Record: Service and Experience below. Design the case flow first, then decide where feedback is captured and how the loop closes.

**Take notes.** Write down one service number your leaders watch without knowing how customers actually felt. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Acceleration.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Architecture Decision Record: Service and Experience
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

1. **Start with the customer record**: Fix the customer data before you add features.

2. **Draw before you decide**: Put the landscape on one page before any debate.

3. **Write the decision down**: Every significant choice gets an architecture decision record.

4. **Go vertical first**: Design one area in one sector fully before spreading.

5. **Reuse across sectors**: One design, eleven lenses.

6. **Teach in public**: Share your notes and diagrams within 24 hours.

**What it is.** Acceleration is compounding: small, shared, repeated actions that build architectural judgement.

**Why it matters.** Motivation fades; habits don't. Architects grow through many small, visible decisions, not one big course.

**Benefits of doing it right.** You finish sooner, retain more and build a portfolio of diagrams and decisions as you go.

**Trustpilot.** If this course is helping you, please leave us a 5.0-star review on Trustpilot. It helps other professionals find us. [Trustpilot review link: add]

**Day 3 teaser.** Tomorrow: subscriptions and fulfilment, insight and digital experience, AI and integration, then your journey and the whole picture. Honestly, you may not want to see how connected all 132 courses really are. If you're brave, come back.

Congratulations on finishing Day 2!

**On-screen / slide cues:** Six acceleration principles; Trustpilot link
**Closing CTA:** Leave a 5.0-star review on Trustpilot.

---

## Artifacts

- [Top 10 Skills Scorecard](Artifacts/Top_10_Skills_Scorecard.md)
- [Architecture Decision Record: Customer Core and Engagement](Artifacts/Architecture_Decision_Record_Customer_Core_and_Engagement.md)
- [Architecture Decision Record: Revenue and Commerce](Artifacts/Architecture_Decision_Record_Revenue_and_Commerce.md)
- [Architecture Decision Record: Service and Experience](Artifacts/Architecture_Decision_Record_Service_and_Experience.md)
- [Acceleration Plan](Artifacts/Acceleration_Plan.md)

## Quiz

See [Day2_Quiz.md](Day2_Quiz.md) (8 questions).
