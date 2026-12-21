# Day 3: Concepts 4-6, Journey, Connect the Dots
*CX Architect: Design the Connected Customer Enterprise: 12 streams. 6 design decisions. One architecture of the customer.*

## Outline

| Video | Title | Duration | Purpose | CTA |
|---|---|---|---|---|
| D3V1 | Concept 4: Subscriptions and Fulfilment: Promise, Deliver, Bill | 12-15 min | Design order fulfilment and recurring billing that keep the promise | Share your notes below; next video. |
| D3V2 | Concept 5: Insight and Digital Experience: Know the Customer, Shape the Journey | 12-15 min | Design unified customer insight and the digital journeys that use it | Share your notes below; next video. |
| D3V3 | Concept 6: Intelligence and Integration: AI That Connects | 12-15 min | Design governed AI on a trusted, integrated customer data backbone | Share your notes below; next video. |
| D3V4 | Journey | 10-12 min | Stages, commitment and the pledge | Share your Commitment Pledge below. |
| D3V5 | Connect Dots | 10-12 min | Recap, biggest learnings, L3 waitlist, Bonus 1 | Join the L3 waitlist; start Bonus 1. |

## Coach scripts

### D3V1: Concept 4: Subscriptions and Fulfilment: Promise, Deliver, Bill
*Duration: 12-15 min · Purpose: Design order fulfilment and recurring billing that keep the promise*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below (next video)

**Coach's script**

**Hook:** Trust is built when what you promised arrives and the bill is right.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Subscriptions and Fulfilment: Promise, Deliver, Bill**. It pairs two of the 12 CX streams, CRM07 Recurring Revenue Enterprises (APR7) and CRM08 Autonomous Customer Operations (AOF8). Across the 11 GICS sectors that's 22 of the 132 applied courses in the meta anchor file. We'll look at it through four architecture views: capability, data, integration and decisions. [show slide: concept map]

**1. What is the concept?**

Recurring Revenue covers subscriptions and usage-based offers, with SAP Subscription Billing. Autonomous Customer Operations covers order to delivery to invoice, usually through S/4HANA order-to-cash. Architecturally the key questions are where the contract or subscription is mastered, how orders are orchestrated, and how billing reaches finance.

**2. Why is it important?**

Customers forgive a slow sales process; they don't forgive a wrong invoice or a missed delivery. Order and billing errors become disputes, churn and revenue leakage, and they show up in finance long after the customer has noticed.

Here's a pattern you'll meet often. A company moves from one-off sales to subscriptions but bills them through a process built for single orders. Once subscriptions are mastered in one place and billing flows to finance in one consistent way, manual credit notes fall and renewals stop surprising sales. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- Promises customers can rely on

- Accurate, on-time invoices for one-off and recurring offers

- Less revenue leakage and fewer disputes

- Renewals and changes that don't need manual fixes

**Sector lens.** Communication Services and Information Technology live on subscriptions and usage. Utilities bill on metered consumption. Consumer Staples runs high-volume orders with tight delivery windows.

**Your template.** Open the Architecture Decision Record: Subscriptions and Fulfilment below. Design the three flows: order to fulfilment, subscription to bill, bill to finance.

**Take notes.** Write down the weakest link in your organisation's chain from order to invoice. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 5, Insight and Digital Experience: Know the Customer, Shape the Journey.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Architecture Decision Record: Subscriptions and Fulfilment
**Closing CTA:** Share your notes below; next video.

---

### D3V2: Concept 5: Insight and Digital Experience: Know the Customer, Shape the Journey
*Duration: 12-15 min · Purpose: Design unified customer insight and the digital journeys that use it*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below (next video)

**Coach's script**

**Hook:** Data tells you who the customer is; digital experience is where you prove you know.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Insight and Digital Experience: Know the Customer, Shape the Journey**. It pairs two of the 12 CX streams, CRM09 Customer Intelligence (ADI9) and CRM10 Digital Customer Experiences (AEX0). Across the 11 GICS sectors that's 22 of the 132 applied courses in the meta anchor file. We'll look at it through four architecture views: capability, data, integration and decisions. [show slide: concept map]

**1. What is the concept?**

Customer Intelligence unifies customer data into profiles and insight, with tools such as SAP Customer Data Platform and analytics. Digital Customer Experiences are the websites, apps and portals where customers serve themselves. Architecturally you decide how identities are resolved, where insight lives, and how it reaches each digital touchpoint.

**2. Why is it important?**

Digital channels without insight treat every customer like a stranger. Insight that never reaches a touchpoint is a report nobody acts on. Designed together, they turn data into journeys customers notice.

Here's a pattern you'll meet often. A company has rich customer data in analytics but its portal shows every customer the same page. Once profiles are unified and a few signals reach the portal, such as open cases and recent orders, self-service use rises and calls about simple questions fall. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- Unified profiles across channels and brands

- Digital journeys that recognise the customer

- Insight that drives action, not just reports

- Privacy designed in from the start

**Sector lens.** Consumer Discretionary needs real-time personalisation. Financial Services needs strict identity and privacy controls. Real Estate needs tenant and owner portals.

**Your template.** Open the Architecture Decision Record: Insight and Digital Experience below. Pick the few signals that matter, then decide where each is unified and which touchpoints use it.

**Take notes.** Write down one digital touchpoint where your customers are treated like strangers. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 6, Intelligence and Integration: AI That Connects.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Architecture Decision Record: Insight and Digital Experience
**Closing CTA:** Share your notes below; next video.

---

### D3V3: Concept 6: Intelligence and Integration: AI That Connects
*Duration: 12-15 min · Purpose: Design governed AI on a trusted, integrated customer data backbone*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below (next video)

**Coach's script**

**Hook:** Intelligence without integration is a demo. Integration without intelligence is plumbing.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Intelligence and Integration: AI That Connects**. It pairs two of the 12 CX streams, CRM11 AI-Powered Customer Enterprises (AAI1) and CRM12 Connected Customer Ecosystems (AIG2). Across the 11 GICS sectors that's 22 of the 132 applied courses in the meta anchor file. We'll look at it through four architecture views: capability, data, integration and decisions. [show slide: concept map]

**1. What is the concept?**

AI-Powered Customer Enterprises bring Joule, SAP Business AI and AI agents into selling, service and marketing work: drafting replies, summarising cases, scoring leads. Connected Customer Ecosystems link the front office with S/4HANA, partners, marketplaces and contact centres, through SAP Integration Suite and standard content, so data flows once, reliably. Architecturally AI sits on top of the integrated, governed data.

**2. Why is it important?**

AI is only as good as the customer data it can reach and the governance around it. Integration makes the data trustworthy; governance makes AI safe to use with customers who never agreed to be experimented on.

Here's a pattern you'll meet often. A service team launches an AI assistant that drafts replies, but agents stop trusting it when it quotes the wrong order status. The fix isn't a bigger model. It's integration that gives the assistant the current order from the back office and a rule that an agent reviews every reply. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- Faster selling and service with guided, explainable AI

- Automated handoffs between front office, back office and partners

- Governed, auditable AI on customer data

- A clean-core approach that stays upgrade-safe

**Sector lens.** Financial Services demands strict AI explainability. Consumer sectors need integration with marketplaces and delivery partners. Industrials needs dealer and distributor networks connected.

**Your template.** Open the Architecture Decision Record: AI and Integration below. Design the integration backbone first, then decide which AI use cases it can safely support.

**Take notes.** Write down one AI use case in CX you'd only trust once the data underneath is integrated. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Journey.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Architecture Decision Record: AI and Integration
**Closing CTA:** Share your notes below; next video.

---

### D3V4: Journey
*Duration: 10-12 min · Purpose: Stages, commitment and the pledge*

**Beats**

- Did you share your notes in the previous video?
- What to expect: stages STARTER, PRO, STAR, each with Time, Skills, Traits
- Demand commitment: focus, effort, dedication, surrender to the system
- Share their commitment (next video)

**Coach's script**

**Hook:** Knowing the map isn't the same as being trusted to draw it. Here's the road.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Your journey has three stages. [show slide]

- **STARTER (CX Domain Analyst)** | Time: 0-6 months | Skills: Skills 1-3, 6 | Traits: Curious, structured, humble. You'll know you're there when: you can draw the current-state map of the 12 CX streams for one company and explain it.

- **PRO (CX Solution Architect)** | Time: 6-24 months | Skills: Skills 1-8 | Traits: Ownership, clear writer, trusted by business and IT. You'll know you're there when: you design a multi-stream target architecture with a decision log for a real programme.

- **STAR (CX Domain / Enterprise Architect)** | Time: 2-5 years | Skills: All 10 skills | Traits: Strategic, generous, accountable. You'll know you're there when: you own the customer architecture and roadmap across brands, countries and sectors, chair design reviews and mentor others.

**Commitment.** I need four things from you: focus, effort, dedication, and surrender to the system. Follow the system even on the days you think you know better. [pause]

**Share your commitment.** Fill in the Commitment Pledge below, write the stage you're aiming for and the date, and post it in the comments. Next video: Connect the Dots.

**On-screen / slide cues:** Three stages slide; Commitment Pledge (Day 3 artifact)
**Closing CTA:** Share your Commitment Pledge below.

---

### D3V5: Connect Dots
*Duration: 10-12 min · Purpose: Recap, biggest learnings, L3 waitlist, Bonus 1*

**Beats**

- Congratulate learners
- Ask them to share their biggest learnings (pause and share)
- Talk about your L3 certification / high-ticket coaching: link to the waitlist / Zoom showcase
- Go to the next course: Bonus 1

**Coach's script**

**Hook:** You started with 132 courses. You're finishing with one picture.

Congratulations! You've finished all three days. [pause]

**Connect the dots.** [show slide]

- Concept 1, **Customer Core and Engagement: One Customer, Every Conversation**: one trusted customer record, with consent, under every conversation.

- Concept 2, **Revenue and Commerce: From Lead to Cart to Order**: one product, one price, one order flow, whoever the customer buys from.

- Concept 3, **Service and Experience: Solve It, Then Ask How It Felt**: solve it, ask how it felt, and close the loop.

- Concept 4, **Subscriptions and Fulfilment: Promise, Deliver, Bill**: promise, deliver and bill from one traceable flow.

- Concept 5, **Insight and Digital Experience: Know the Customer, Shape the Journey**: unify the customer, then use what you know at every touchpoint.

- Concept 6, **Intelligence and Integration: AI That Connects**: governed AI on one integrated, trusted customer data backbone.

Twelve streams, six design areas, four views, eleven sectors: 132 applied courses, one picture. Every customer system you meet from now on, you'll know where it sits and what decisions it needs.

**Pause and share.** Post your single biggest learning below. [pause and share]

**Go deeper.** If you want me to guide you to CX Domain / Enterprise Architect level, I run an L3 certification and high-ticket coaching track. Join the waitlist or the Zoom showcase here: [L3 certification waitlist / Zoom showcase link: add]

**Next.** Go to Bonus 1: Build the CX Transformation Business Case. See you there!

**On-screen / slide cues:** Six concepts on one page; Waitlist / Zoom showcase link; Bonus 1 card
**Closing CTA:** Join the L3 waitlist; start Bonus 1.

---

## Artifacts

- [Architecture Decision Record: Subscriptions and Fulfilment](Artifacts/Architecture_Decision_Record_Subscriptions_and_Fulfilment.md)
- [Architecture Decision Record: Insight and Digital Experience](Artifacts/Architecture_Decision_Record_Insight_and_Digital_Experience.md)
- [Architecture Decision Record: AI and Integration](Artifacts/Architecture_Decision_Record_AI_and_Integration.md)
- [Stage Tracker](Artifacts/Stage_Tracker.md)
- [Commitment Pledge](Artifacts/Commitment_Pledge.md)
- [Certification Waitlist Page](Artifacts/Certification_Waitlist_Page.md)

## Quiz

See [Day3_Quiz.md](Day3_Quiz.md) (8 questions).
