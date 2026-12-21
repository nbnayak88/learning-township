# Day 3: Concepts 4-6, Journey, Connect the Dots: student slides and timings

*CX Architect: Design the Connected Customer Enterprise*

Total running time: about 62:30. Times are suggested, from each video's planned length.

## Video 1 · D3V1 Concept 4: Subscriptions and Fulfilment: Promise, Deliver, Bill (13:30, starts at 00:00 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:40 | Opening | Trust is built when what you promised arrives and the bill is right. |
| 00:40-01:35 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:35-02:15 | Today's concept: Subscriptions and Fulfilment: Promise, Deliver, Bill | Design order fulfilment and recurring billing that keep the promise. |
| 02:15-04:15 | What is it? | Recurring Revenue covers subscriptions and usage-based offers, with SAP Subscription Billing. / Autonomous Customer Operations covers order to delivery to invoice, usually through S/4HANA order-to-cash. / Architecturally the key questions are where the contract or subscription is mastered, how orders are orchestrated, and how billing reaches finance. |
| 04:15-05:55 | Why is it important? | Customers forgive a slow sales process; they don't forgive a wrong invoice or a missed delivery. / Order and billing errors become disputes, churn and revenue leakage, and they show up in finance long after the customer has noticed. |
| 05:55-07:50 | A pattern you'll meet | A company moves from one-off sales to subscriptions but bills them through a process built for single orders. / Once subscriptions are mastered in one place and billing flows to finance in one consistent way, manual credit notes fall and renewals stop surprising sales. |
| 07:50-09:00 | Benefits of doing it right | Promises customers can rely on / Accurate, on-time invoices for one-off and recurring offers / Less revenue leakage and fewer disputes / Renewals and changes that don't need manual fixes |
| 09:00-10:05 | Sector lens | Communication Services and Information Technology live on subscriptions and usage. / Utilities bill on metered consumption. / Consumer Staples runs high-volume orders with tight delivery windows. |
| 10:05-11:00 | Your template: Architecture Decision Record: Subscriptions and Fulfilment | Design the three flows: order to fulfilment, subscription to bill, bill to finance. / Columns: Decision, Options, Choice, Why, Owner, Date |
| 11:00-12:20 | Reflect | Write down the weakest link in your organisation's chain from order to invoice. |
| 12:20-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 2 · D3V2 Concept 5: Insight and Digital Experience: Know the Customer, Shape the Journey (13:30, starts at 13:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:40 | Opening | Data tells you who the customer is; digital experience is where you prove you know. |
| 00:40-01:35 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:35-02:15 | Today's concept: Insight and Digital Experience: Know the Customer, Shape the Journey | Design unified customer insight and the digital journeys that use it. |
| 02:15-04:25 | What is it? | Customer Intelligence unifies customer data into profiles and insight, with tools such as SAP Customer Data Platform and analytics. / Digital Customer Experiences are the websites, apps and portals where customers serve themselves. / Architecturally you decide how identities are resolved, where insight lives, and how it reaches each digital touchpoint. |
| 04:25-05:50 | Why is it important? | Digital channels without insight treat every customer like a stranger. / Insight that never reaches a touchpoint is a report nobody acts on. / Designed together, they turn data into journeys customers notice. |
| 05:50-07:50 | A pattern you'll meet | A company has rich customer data in analytics but its portal shows every customer the same page. / Once profiles are unified and a few signals reach the portal, such as open cases and recent orders, self-service use rises and calls about simple questions fall. |
| 07:50-08:55 | Benefits of doing it right | Unified profiles across channels and brands / Digital journeys that recognise the customer / Insight that drives action, not just reports / Privacy designed in from the start |
| 08:55-09:50 | Sector lens | Consumer Discretionary needs real-time personalisation. / Financial Services needs strict identity and privacy controls. / Real Estate needs tenant and owner portals. |
| 09:50-10:55 | Your template: Architecture Decision Record: Insight and Digital Experience | Pick the few signals that matter, then decide where each is unified and which touchpoints use it. / Columns: Decision, Options, Choice, Why, Owner, Date |
| 10:55-12:15 | Reflect | Write down one digital touchpoint where your customers are treated like strangers. |
| 12:15-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 3 · D3V3 Concept 6: Intelligence and Integration: AI That Connects (13:30, starts at 27:00 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:35 | Opening | Intelligence without integration is a demo. Integration without intelligence is plumbing. |
| 00:35-01:25 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:25-02:00 | Today's concept: Intelligence and Integration: AI That Connects | Design governed AI on a trusted, integrated customer data backbone. |
| 02:00-04:25 | What is it? | AI-Powered Customer Enterprises bring Joule, SAP Business AI and AI agents into selling, service and marketing work: drafting replies, summarising cases, scoring leads. / Connected Customer Ecosystems link the front office with S/4HANA, partners, marketplaces and contact centres, through SAP Integration Suite and standard content, so data flows once, reliably. / Architecturally AI sits on top of the integrated, governed data. |
| 04:25-05:55 | Why is it important? | AI is only as good as the customer data it can reach and the governance around it. / Integration makes the data trustworthy; governance makes AI safe to use with customers who never agreed to be experimented on. |
| 05:55-08:00 | A pattern you'll meet | A service team launches an AI assistant that drafts replies, but agents stop trusting it when it quotes the wrong order status. / The fix isn't a bigger model. / It's integration that gives the assistant the current order from the back office and a rule that an agent reviews every reply. |
| 08:00-09:10 | Benefits of doing it right | Faster selling and service with guided, explainable AI / Automated handoffs between front office, back office and partners / Governed, auditable AI on customer data / A clean-core approach that stays upgrade-safe |
| 09:10-10:05 | Sector lens | Financial Services demands strict AI explainability. / Consumer sectors need integration with marketplaces and delivery partners. / Industrials needs dealer and distributor networks connected. |
| 10:05-11:00 | Your template: Architecture Decision Record: AI and Integration | Design the integration backbone first, then decide which AI use cases it can safely support. / Columns: Decision, Options, Choice, Why, Owner, Date |
| 11:00-12:15 | Reflect | Write down one AI use case in CX you'd only trust once the data underneath is integrated. |
| 12:15-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 4 · D3V4 Journey (11:00, starts at 40:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:55 | Opening | Knowing the map isn't the same as being trusted to draw it. Here's the road. |
| 00:55-02:10 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 02:10-04:05 | STARTER: CX Domain Analyst | Time: 0-6 months / Skills: Skills 1-3, 6 / Traits: Curious, structured, humble / You're there when you can draw the current-state map of the 12 CX streams for one company and explain it. |
| 04:05-06:05 | PRO: CX Solution Architect | Time: 6-24 months / Skills: Skills 1-8 / Traits: Ownership, clear writer, trusted by business and IT / You're there when you design a multi-stream target architecture with a decision log for a real programme. |
| 06:05-08:05 | STAR: CX Domain / Enterprise Architect | Time: 2-5 years / Skills: All 10 skills / Traits: Strategic, generous, accountable / You're there when you own the customer architecture and roadmap across brands, countries and sectors, chair design reviews and mentor others. |
| 08:05-09:15 | Your commitment | Focus. Effort. Dedication. Surrender to the system. / Follow the system even on the days you think you know better. |
| 09:15-11:00 | Share your commitment | Fill in the Commitment Pledge below. / Write your target stage and the date, and post it in the comments. |

## Video 5 · D3V5 Connect Dots (11:00, starts at 51:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:40 | Opening | You started with 132 courses. You're finishing with one picture. |
| 00:40-01:20 | Congratulations | You've finished all three days. |
| 01:20-06:25 | Connect the dots | 1. Customer Core and Engagement: One Customer, Every Conversation: one trusted customer record, with consent, under every conversation. / 2. Revenue and Commerce: From Lead to Cart to Order: one product, one price, one order flow, whoever the customer buys from. / 3. Service and Experience: Solve It, Then Ask How It Felt: solve it, ask how it felt, and close the loop. / 4. Subscriptions and Fulfilment: Promise, Deliver, Bill: promise, deliver and bill from one traceable flow. / 5. Insight and Digital Experience: Know the Customer, Shape the Journey: unify the customer, then use what you know at every touchpoint. / 6. Intelligence and Integration: AI That Connects: governed AI on one integrated, trusted customer data backbone. |
| 06:25-07:50 | The whole picture | Twelve streams, six design areas, four views, eleven sectors: 132 applied courses, one picture. / Every customer system you meet from now on, you'll know where it sits and what decisions it needs. |
| 07:50-09:10 | Pause and share | Post your single biggest learning below. |
| 09:10-10:20 | Go deeper | Want guidance to CX Domain / Enterprise Architect level? Join the L3 certification and coaching waitlist or the Zoom showcase. / The link is below this video. |
| 10:20-11:00 | Next | Bonus 1: Build the CX Transformation Business Case |

