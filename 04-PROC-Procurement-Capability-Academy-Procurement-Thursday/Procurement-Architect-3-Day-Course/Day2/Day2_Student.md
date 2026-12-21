# Day 2: Skills, Concepts 1-3, Acceleration: student slides and timings

*Procurement Architect: Design the Connected Procurement Enterprise*

Total running time: about 62:30. Times are suggested, from each video's planned length.

## Video 1 · D2V1 Skills (11:00, starts at 00:00 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:45 | Opening | Ten skills. That's what separates someone who configures a module from someone who designs the whole source-to-pay landscape. |
| 00:45-01:35 | Welcome to Day 2 | Congratulations on finishing Day 1. / Keep a page open for notes. |
| 01:35-04:35 | Top 10 skills (1 to 5) | 1. Systems thinking for source-to-pay: See strategy to payment as one connected flow, not twelve tools. / 2. Capability mapping: Describe what procurement must be able to do, independent of tools. / 3. Supplier and material master data modelling: Model suppliers, materials, categories and prices once, correctly. / 4. Integration and network design: Decide what's mastered where and how documents reach suppliers. / 5. Clean core and extensibility: Extend on SAP BTP without breaking upgrades. |
| 04:35-08:00 | Top 10 skills (6 to 10) | 6. Commercial and contract literacy: Know where terms, prices and obligations constrain the design. / 7. Risk, compliance and sustainability design: Build supplier risk and responsible sourcing into the architecture. / 8. Spend analytics and KPI design: Choose the few measures that drive decisions and that finance accepts. / 9. AI architecture and governance for procurement: Use AI on commercial data safely, explainably and with trusted data. / 10. Business case and roadmap storytelling: Turn the design into value, waves and a story leaders fund. |
| 08:00-09:40 | Rate yourself | Open the Skills Scorecard. / Rate each skill from 1 to 5. / Circle your lowest two. The six concepts will build them. |
| 09:40-11:00 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 2 · D2V2 Concept 1: Strategy and Sourcing: From Category Plan to Award (13:30, starts at 11:00 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:35 | Opening | Strategy decides where to look. Sourcing decides who wins. |
| 00:35-01:25 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:25-02:00 | Today's concept: Strategy and Sourcing: From Category Plan to Award | Design the line from category strategy to a sourcing award. |
| 02:00-04:10 | What is it? | Procurement strategy sets the operating model, the category taxonomy and a plan for each category: where to consolidate, where to dual source, where to negotiate. / Sourcing turns the plan into events, bids and awards, in SAP Ariba Sourcing or S/4HANA. / Architecturally they share one taxonomy and one pipeline from plan to award. |
| 04:10-06:00 | Why is it important? | If strategy lives in slides and sourcing lives in a tool, nobody can tell whether events deliver the plan. / A shared taxonomy and a clean hand-off from award to contract make savings visible, and later let analytics and AI make sense of the data. |
| 06:00-07:35 | A pattern you'll meet | A procurement team runs many sourcing events a year but can't say which categories they cover, because each buyer names categories differently. / Once one taxonomy sits under both the category plans and the events, coverage shows on one page. |
| 07:35-08:55 | Benefits of doing it right | Category plans linked to real sourcing events / Awards that trace back to strategy and forward to contracts / One taxonomy that spend, risk and AI can all use / Faster, more consistent sourcing cycles |
| 08:55-09:55 | Sector lens | In Energy, strategy is shaped by capital projects and long service contracts. / In Consumer Staples, it's shaped by commodities and packaging. / Same architecture, different categories. |
| 09:55-10:50 | Your template: Architecture Decision Record: Strategy and Sourcing | For each decision, write the options, your choice and why, so nobody has to guess later. / Columns: Decision, Options, Choice, Why, Owner, Date |
| 10:50-12:05 | Reflect | Write down one category in your organisation where nobody can trace the last award back to a strategy. |
| 12:05-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 3 · D2V3 Concept 2: Contracts and Suppliers: One Agreement, One Supplier Record (13:30, starts at 24:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:40 | Opening | Know who you buy from, and on what terms. |
| 00:40-01:30 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:30-02:10 | Today's concept: Contracts and Suppliers: One Agreement, One Supplier Record | Design the trusted supplier record and the contracts attached to it. |
| 02:10-04:25 | What is it? | Contract Excellence covers authoring, negotiating, storing and using contracts, in SAP Ariba Contracts or S/4HANA. / Supplier Relationship Excellence covers registering, qualifying, segmenting and developing suppliers, typically in SAP Ariba Supplier Lifecycle and Performance. / Architecturally the key question is the supplier master: one trusted record, with its contracts attached, that every other process reads. |
| 04:25-06:15 | Why is it important? | If the supplier record is wrong, everything downstream is wrong: orders to the wrong address, payments to the wrong account, risk checks on the wrong company. / And contracts nobody can find are contracts nobody follows, so negotiated prices leak away in everyday buying. |
| 06:15-08:00 | A pattern you'll meet | A company finds the same supplier registered several times across business units, each with different terms. / Once registration runs through one front door and the supplier master is owned in one place, duplicates stop and buyers see one set of agreed terms. |
| 08:00-09:20 | Benefits of doing it right | One trusted supplier record across every company code / Contract terms that actually reach the purchase order / Risk-based qualification instead of one-size-fits-all onboarding / A base for performance, risk and AI without rework |
| 09:20-10:05 | Sector lens | Health Care needs supplier qualification for regulated products. / Financial Services needs third-party risk controls on key contracts. |
| 10:05-11:00 | Your template: Architecture Decision Record: Contracts and Suppliers | Decide where the supplier record and contracts are mastered, then how every process reads them. / Columns: Decision, Options, Choice, Why, Owner, Date |
| 11:00-12:15 | Reflect | Write down one place in your landscape where the supplier record isn't the single source of truth today. |
| 12:15-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 4 · D2V4 Concept 3: Procure-to-Pay and Supply: Order to Payment, Built to Hold (13:30, starts at 38:00 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:35 | Opening | The best strategy is worthless if the order never arrives. |
| 00:35-01:20 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:20-01:55 | Today's concept: Procure-to-Pay and Supply: Order to Payment, Built to Hold | Design the flow from requisition to payment and keep supply moving. |
| 01:55-04:25 | What is it? | Procure-to-Pay covers requisition, approval, order, receipt, invoice and payment, across SAP Ariba Buying and Invoicing, SAP S/4HANA Sourcing and Procurement and SAP Business Network, with services and external workforce often in SAP Fieldglass. / Resilient Supply Operations keeps that flow working when suppliers, routes or demand change. / Architecturally the questions are where each document is created, how it reaches the supplier and how exceptions are handled. |
| 04:25-06:20 | Why is it important? | This is where most of the money and most of the people touch procurement. / A messy design means off-contract buying, stuck invoices, late payments and suppliers who stop prioritising you. / Resilience adds the question nobody asks until it hurts: what happens when the only supplier for a critical item can't deliver? |
| 06:20-08:10 | A pattern you'll meet | A manufacturer runs indirect buying in one system and direct materials in another, with suppliers getting orders by email, portal and phone. / Splitting cleanly by spend type and moving suppliers to one network channel cuts invoice exceptions and warns planners early when a confirmation comes back late. |
| 08:10-09:20 | Benefits of doing it right | Buying that follows contracts and catalogues by default / Fewer invoice exceptions and on-time payment / One channel to suppliers for orders, confirmations and invoices / Early warning when supply is at risk |
| 09:20-10:20 | Sector lens | Industrials and Materials depend on direct materials and planning-driven orders. / Information Technology leans on services and contingent labour. / Utilities needs emergency buying that still stays compliant. |
| 10:20-11:15 | Your template: Architecture Decision Record: Procure-to-Pay and Supply | Decide where each document is created and how it reaches the supplier, then plan the exceptions. / Columns: Decision, Options, Choice, Why, Owner, Date |
| 11:15-12:25 | Reflect | Write down the critical item in your organisation with only one supplier, and what happens if it can't deliver. |
| 12:25-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 5 · D2V5 Acceleration (11:00, starts at 51:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:45 | Opening | The architects who grow fastest aren't the smartest. They follow six habits. |
| 00:45-01:45 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:45-05:20 | Six acceleration principles | 1. Start with the supplier record: Fix the master data before you add features. / 2. Draw before you decide: Put the landscape on one page before any debate. / 3. Write the decision down: Every significant choice gets an architecture decision record. / 4. Go vertical first: Design one area in one sector fully before spreading. / 5. Reuse across sectors: One design, eleven lenses. / 6. Teach in public: Share your notes and diagrams within 24 hours. |
| 05:20-07:20 | Why it works | Acceleration is compounding: small, shared, repeated actions that build architectural judgement. / Motivation fades; habits don't. Architects grow through many small, visible decisions, not one big course. / You finish sooner, retain more and build a portfolio of diagrams and decisions as you go. |
| 07:20-08:35 | Help others find this course | If this course is helping you, please leave a 5.0-star review on Trustpilot. / The link is below this video. |
| 08:35-10:20 | Tomorrow | Tomorrow: quality and spend, risk and intelligence, AI and integration, then your journey and the whole picture. / Honestly, you may not want to see how connected all 132 courses really are. / If you're brave, come back. |
| 10:20-11:00 | Day 2 done | Congratulations on finishing Day 2! |

