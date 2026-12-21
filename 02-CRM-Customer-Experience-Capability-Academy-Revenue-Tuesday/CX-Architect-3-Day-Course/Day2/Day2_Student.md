# Day 2: Skills, Concepts 1-3, Acceleration: student slides and timings

*CX Architect: Design the Connected Customer Enterprise*

Total running time: about 62:30. Times are suggested, from each video's planned length.

## Video 1 · D2V1 Skills (11:00, starts at 00:00 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:45 | Opening | Ten skills. That's what separates someone who configures a CRM from someone who designs the whole customer landscape. |
| 00:45-01:35 | Welcome to Day 2 | Congratulations on finishing Day 1. / Keep a page open for notes. |
| 01:35-04:50 | Top 10 skills (1 to 5) | 1. Systems thinking for customer journeys: See lead to cash and issue to resolution as connected flows, not twelve products. / 2. Capability mapping: Describe what sales, service, marketing and commerce must be able to do, independent of tools. / 3. Customer data modelling: Model accounts, contacts, consumers and consent once, correctly. / 4. Integration and data-flow design: Decide what's mastered where and how it moves between front and back office. / 5. Clean core and extensibility: Extend on SAP BTP without breaking upgrades. |
| 04:50-08:10 | Top 10 skills (6 to 10) | 6. Order-to-cash and billing literacy: Know where pricing, orders, subscriptions and billing constrain the design. / 7. Privacy, consent and security design: Design consent, access and data protection into the architecture. / 8. Customer analytics and KPI design: Choose the few measures that drive revenue and service decisions. / 9. AI architecture and governance for CX: Use AI on customer data safely, explainably and with trusted data. / 10. Business case and roadmap storytelling: Turn the design into value, waves and a story leaders fund. |
| 08:10-09:50 | Rate yourself | Open the Skills Scorecard. / Rate each skill from 1 to 5. / Circle your lowest two. The six concepts will build them. |
| 09:50-11:00 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 2 · D2V2 Concept 1: Customer Core and Engagement: One Customer, Every Conversation (13:30, starts at 11:00 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:35 | Opening | One customer, one record, every conversation built on it. |
| 00:35-01:20 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:20-01:55 | Today's concept: Customer Core and Engagement: One Customer, Every Conversation | Design the single trusted customer record and the engagement built on it. |
| 01:55-04:00 | What is it? | The Customer Core is the single trusted view of each customer: accounts, contacts, consumers, relationships and consent, usually anchored on the business partner shared with S/4HANA. / Engagement, with tools such as SAP Emarsys Customer Engagement, builds every campaign and conversation on that core. / Architecturally it's the foundation slab: everything else reads from it. |
| 04:00-05:55 | Why is it important? | If the customer record is wrong, every downstream decision is wrong: the campaign goes to the wrong person, the quote goes to the wrong address, the opt-out gets ignored. / Many CX programmes struggle not on clever features but because customer data and consent didn't agree across systems from day one. |
| 05:55-07:45 | A pattern you'll meet | A company has the same customer in its CRM, its ERP and its marketing tool, each with different details and different consent. / Once one system masters the customer and consent flows from one place, marketing stops arguing with sales about lists and starts arguing about offers. |
| 07:45-09:00 | Benefits of doing it right | One customer view across brands, channels and countries / Consent that's respected everywhere it should be / Engagement built on trusted data, not exported lists / A stable base for commerce, service and AI without rework |
| 09:00-10:15 | Sector lens | In Consumer Staples the core is mostly consumers and loyalty. / In Industrials it's accounts, dealers and buying centres. / In Health Care consent rules shape the whole design. / Same architecture, different data. |
| 10:15-11:10 | Your template: Architecture Decision Record: Customer Core and Engagement | For each decision, write the options, your choice and why, so nobody has to guess later. / Columns: Decision, Options, Choice, Why, Owner, Date |
| 11:10-12:20 | Reflect | Write down one place in your landscape where the customer record isn't the single source of truth today. |
| 12:20-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 3 · D2V3 Concept 2: Revenue and Commerce: From Lead to Cart to Order (13:30, starts at 24:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:50 | Opening | Whether a customer buys from a rep or a website, it should be one price, one product and one order. |
| 00:50-01:40 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:40-02:20 | Today's concept: Revenue and Commerce: From Lead to Cart to Order | Design sales and commerce on shared products, prices, quotes and orders. |
| 02:20-04:25 | What is it? | Intelligent Revenue covers the sales side: leads, opportunities, forecasting and quoting, with SAP Sales Cloud and SAP CPQ. / Digital Commerce covers buying online, B2B or B2C, with SAP Commerce Cloud. / Architecturally both depend on the same product, price and order data, and both hand orders to the back office. |
| 04:25-05:50 | Why is it important? | When sales and commerce run on different catalogues and prices, customers see two companies. / Reps undercut the website, the website promises what the ERP can't deliver, and finance reconciles the difference by hand. |
| 05:50-07:45 | A pattern you'll meet | A manufacturer's distributors order online while reps quote large deals offline, from a different price list. / Once both read prices and products from one source and the rep can see the customer's online cart, the arguments about who owns the deal fade and quote errors drop. |
| 07:45-09:05 | Benefits of doing it right | One price and product truth across reps and web / Faster, more accurate quotes / Orders that land in the back office cleanly / A sales and commerce experience customers recognise as one company |
| 09:05-10:10 | Sector lens | Consumer Discretionary runs high-volume B2C commerce with peaks. / Industrials and Materials run complex B2B quoting and configuration. / Information Technology often sells through partners and marketplaces. |
| 10:10-11:05 | Your template: Architecture Decision Record: Revenue and Commerce | Agree where products, prices, quotes and orders are mastered before you design either channel. / Columns: Decision, Options, Choice, Why, Owner, Date |
| 11:05-12:20 | Reflect | Write down one place where your sales team and your website disagree on price, product or stock. |
| 12:20-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 4 · D2V4 Concept 3: Service and Experience: Solve It, Then Ask How It Felt (13:30, starts at 38:00 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:40 | Opening | Service tells you what happened; experience tells you how it felt. |
| 00:40-01:30 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:30-02:10 | Today's concept: Service and Experience: Solve It, Then Ask How It Felt | Design service and experience feedback to work as one loop. |
| 02:10-04:40 | What is it? | Autonomous Customer Service resolves customer issues across channels with cases, knowledge, routing and self-service, for example in SAP Service Cloud. / Exceptional Customer Experiences measures how customers feel at the moments that matter, with tools such as Qualtrics CX, and acts on it. / Architecturally you join operational data (what happened) with experience data (how it felt) and close the loop. |
| 04:40-06:05 | Why is it important? | A fast case closure means nothing if the customer still leaves. / Experience data explains what service numbers can't, and closing the loop turns a bad score into a callback instead of a lost customer. |
| 06:05-07:50 | A pattern you'll meet | A service team hits its resolution targets, yet complaints keep rising. / Linking post-case feedback to case data shows the real issue: customers had to repeat themselves after every transfer. / One routing and knowledge change does more than any new target. |
| 07:50-08:45 | Benefits of doing it right | Faster resolution across channels / Customers who don't have to repeat themselves / Experience insight tied to real cases / Closed-loop follow-up that keeps customers |
| 08:45-09:55 | Sector lens | Utilities and Energy need outage and field service patterns. / Financial Services needs complaint handling that meets regulators' rules. / Health Care needs sensitive data kept to the right people. |
| 09:55-10:55 | Your template: Architecture Decision Record: Service and Experience | Design the case flow first, then decide where feedback is captured and how the loop closes. / Columns: Decision, Options, Choice, Why, Owner, Date |
| 10:55-12:10 | Reflect | Write down one service number your leaders watch without knowing how customers actually felt. |
| 12:10-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 5 · D2V5 Acceleration (11:00, starts at 51:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:45 | Opening | The architects who grow fastest aren't the smartest. They follow six habits. |
| 00:45-01:45 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:45-05:20 | Six acceleration principles | 1. Start with the customer record: Fix the customer data before you add features. / 2. Draw before you decide: Put the landscape on one page before any debate. / 3. Write the decision down: Every significant choice gets an architecture decision record. / 4. Go vertical first: Design one area in one sector fully before spreading. / 5. Reuse across sectors: One design, eleven lenses. / 6. Teach in public: Share your notes and diagrams within 24 hours. |
| 05:20-07:20 | Why it works | Acceleration is compounding: small, shared, repeated actions that build architectural judgement. / Motivation fades; habits don't. Architects grow through many small, visible decisions, not one big course. / You finish sooner, retain more and build a portfolio of diagrams and decisions as you go. |
| 07:20-08:30 | Help others find this course | If this course is helping you, please leave a 5.0-star review on Trustpilot. / The link is below this video. |
| 08:30-10:15 | Tomorrow | Tomorrow: subscriptions and fulfilment, insight and digital experience, AI and integration, then your journey and the whole picture. / Honestly, you may not want to see how connected all 132 courses really are. / If you're brave, come back. |
| 10:15-11:00 | Day 2 done | Congratulations on finishing Day 2! |

