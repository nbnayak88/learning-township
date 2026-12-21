# Day 2: Skills, Concepts 1-3, Acceleration: student slides and timings

*Supply Chain Architect: Design the Connected, Resilient Supply Chain*

Total running time: about 62:30. Times are suggested, from each video's planned length.

## Video 1 · D2V1 Skills (11:00, starts at 00:00 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:40 | Opening | Ten skills. That's what separates someone who configures modules from someone who designs the whole supply chain. |
| 00:40-01:30 | Welcome to Day 2 | Congratulations on finishing Day 1. / Keep a page open for notes. |
| 01:30-04:40 | Top 10 skills (1 to 5) | 1. Systems thinking for supply chains: See plan, source, make, deliver and return as one connected flow. / 2. Capability mapping: Describe what the supply chain must be able to do, independent of tools. / 3. Supply chain master data modelling: Model materials, locations, BOMs, routings and partners once, correctly. / 4. Integration and data-flow design: Decide what's mastered where and how it moves between systems and partners. / 5. Clean core and extensibility: Extend on SAP BTP without breaking upgrades. |
| 04:40-08:10 | Top 10 skills (6 to 10) | 6. Planning and optimisation literacy: Know how demand, supply, capacity and inventory constrain each other. / 7. Quality, traceability and compliance design: Design batch, serial and inspection data in from the start. / 8. Supply chain analytics and KPI design: Choose the few measures, like OTIF and inventory days, that drive decisions. / 9. AI architecture and governance for supply chains: Use AI on plans and orders safely, explainably and with trusted data. / 10. Business case and roadmap storytelling: Turn the design into value, waves and a story leaders fund. |
| 08:10-09:45 | Rate yourself | Open the Skills Scorecard. / Rate each skill from 1 to 5. / Circle your lowest two. The six concepts will build them. |
| 09:45-11:00 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 2 · D2V2 Concept 1: Strategy and Demand: Sense the Market (13:30, starts at 11:00 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:35 | Opening | Every plan downstream inherits the forecast. Get the signal right. |
| 00:35-01:25 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:25-02:00 | Today's concept: Strategy and Demand: Sense the Market | Design the operating model and one trusted demand signal. |
| 02:00-04:40 | What is it? | Supply chain strategy sets the operating model: which customers you serve how fast, where you hold stock, what you make or buy, and how autonomous planning should become. / Intelligent demand planning turns market signals into one forecast the business plans from, typically in SAP Integrated Business Planning for demand and for sales and operations planning. / Architecturally they share one planning model: products, locations, customers and time buckets. |
| 04:40-06:00 | Why is it important? | If strategy and demand live apart, the forecast optimises the wrong thing and every supply, production and logistics plan inherits the error. / One consensus demand signal is where every other supply chain decision starts. |
| 06:00-07:50 | A pattern you'll meet | A company runs separate forecasts in sales, finance and operations, and the monthly meeting argues about whose number is right. / Once one consensus demand plan lives in one planning model, with an agreed override step, the meeting moves from arguing about numbers to deciding trade-offs. |
| 07:50-09:10 | Benefits of doing it right | One demand signal the whole business plans from / Service levels set on purpose, by customer segment / A monthly planning cycle that ends in decisions / A planning model ready for more automation later |
| 09:10-10:05 | Sector lens | Consumer Staples plans by customer and promotion. / Health Care plans with long lead times and regulated product lifecycles. / Same model, different planning levels. |
| 10:05-11:00 | Your template: Architecture Decision Record: Strategy and Demand | For each decision, write the options, your choice and why, so nobody has to guess later. / Columns: Decision, Options, Choice, Why, Owner, Date |
| 11:00-12:15 | Reflect | Write down one place in your own landscape where two teams plan from different demand numbers today. |
| 12:15-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 3 · D2V3 Concept 2: Plan to Produce: Supply That Can Be Built (13:30, starts at 24:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:40 | Opening | A plan the plant can't build is a wish list. |
| 00:40-01:35 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:35-02:15 | Today's concept: Plan to Produce: Supply That Can Be Built | Design the handshake between supply planning and the shop floor. |
| 02:15-04:55 | What is it? | Integrated supply planning turns demand into a feasible supply plan across plants, suppliers and distribution, in SAP Integrated Business Planning for supply or in S/4HANA MRP. / Smart manufacturing executes that plan on the shop floor, with S/4HANA production orders and SAP Digital Manufacturing connecting operators, machines and quality checks. / Architecturally the key question is where planning stops and execution starts. |
| 04:55-06:20 | Why is it important? | A plan that ignores capacity becomes a wish list, and a shop floor that doesn't report back leaves planners blind. / The handshake between plan and production decides whether promises to customers are real. |
| 06:20-08:15 | A pattern you'll meet | A manufacturer plans in one tool, schedules in a spreadsheet and confirms production on paper. / Once the supply plan, the production order and the operator's confirmation share one flow, planners see shortages while there's still time to act instead of at month end. |
| 08:15-09:20 | Benefits of doing it right | Supply plans that respect real capacity / Shop-floor status visible to planners the same day / Fewer expedites and schedule changes / Reliable order promises to customers |
| 09:20-10:10 | Sector lens | Industrials often runs discrete and engineer-to-order flows. / Materials and Energy run process manufacturing with batches and continuous lines. |
| 10:10-11:00 | Your template: Architecture Decision Record: Plan to Produce | Decide where planning stops, where execution starts and what flows back. / Columns: Decision, Options, Choice, Why, Owner, Date |
| 11:00-12:20 | Reflect | Write down one place where your plan and your shop floor disagree, and who finds out first. |
| 12:20-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 4 · D2V4 Concept 3: Move and Store: Logistics and Inventory in Balance (13:30, starts at 38:00 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:40 | Opening | Inventory pays for every weakness you didn't design out. |
| 00:40-01:30 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:30-02:10 | Today's concept: Move and Store: Logistics and Inventory in Balance | Design transport, warehousing and stock policy together. |
| 02:10-04:35 | What is it? | Logistics and transportation plan and execute how goods move: freight planning, carrier selection, tendering and freight settlement in SAP Transportation Management. / Resilient inventory management decides where and how much stock to hold and runs the warehouse with SAP Extended Warehouse Management. / Architecturally they share deliveries, locations and stock: what's in the bin and what's on the truck. |
| 04:35-06:05 | Why is it important? | Inventory is the buffer that pays for every planning and logistics weakness. / Design transport and stock apart and you either hold too much or miss deliveries; design them together and you buy resilience on purpose. |
| 06:05-07:55 | A pattern you'll meet | A distributor keeps adding safety stock because deliveries keep arriving late. / When transport planning and inventory policy are reviewed together, the real cause shows up: a consolidation rule that held shipments back for full loads. / The rule changes and the extra stock stops growing. |
| 07:55-09:10 | Benefits of doing it right | Stock held where it protects service, not everywhere / Transport plans that match warehouse capacity / Faster, more accurate picking and shipping / Resilience designed on purpose instead of bought with stock |
| 09:10-10:00 | Sector lens | Consumer Discretionary needs peak-season capacity and heavy returns flows. / Health Care needs temperature-controlled storage and transport with full batch traceability. |
| 10:00-10:55 | Your template: Architecture Decision Record: Move and Store | Agree the stock policy and the visibility level first, then where warehouse and transport run. / Columns: Decision, Options, Choice, Why, Owner, Date |
| 10:55-12:10 | Reflect | Write down one place where your organisation holds stock to cover a problem nobody has fixed. |
| 12:10-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 5 · D2V5 Acceleration (11:00, starts at 51:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:45 | Opening | The architects who grow fastest aren't the smartest. They follow six habits. |
| 00:45-01:45 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:45-05:20 | Six acceleration principles | 1. Start with master data: Fix materials, locations and partners before you add features. / 2. Draw before you decide: Put the landscape on one page before any debate. / 3. Write the decision down: Every significant choice gets an architecture decision record. / 4. Go vertical first: Design one area in one sector fully before spreading. / 5. Reuse across sectors: One design, eleven lenses. / 6. Teach in public: Share your notes and diagrams within 24 hours. |
| 05:20-07:20 | Why it works | Acceleration is compounding: small, shared, repeated actions that build architectural judgement. / Motivation fades; habits don't. Architects grow through many small, visible decisions, not one big course. / You finish sooner, retain more and build a portfolio of diagrams and decisions as you go. |
| 07:20-08:35 | Help others find this course | If this course is helping you, please leave a 5.0-star review on Trustpilot. / The link is below this video. |
| 08:35-10:20 | Tomorrow | Tomorrow: quality and suppliers, sustainability and insight, AI and integration, then your journey and the whole picture. / Honestly, you may not want to see how connected all 132 courses really are. / If you're brave, come back. |
| 10:20-11:00 | Day 2 done | Congratulations on finishing Day 2! |

