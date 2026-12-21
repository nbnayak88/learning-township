# Day 2: Skills, Concepts 1-3, Acceleration
*Supply Chain Architect: Design the Connected, Resilient Supply Chain: 12 streams. 6 design decisions. One architecture from demand to delivery.*

## Outline

| Video | Title | Duration | Purpose | CTA |
|---|---|---|---|---|
| D2V1 | Skills | 10-12 min | Top 10 skills to reach the goal | Share your notes below; next video. |
| D2V2 | Concept 1: Strategy and Demand: Sense the Market | 12-15 min | Design the operating model and one trusted demand signal | Share your notes below; next video. |
| D2V3 | Concept 2: Plan to Produce: Supply That Can Be Built | 12-15 min | Design the handshake between supply planning and the shop floor | Share your notes below; next video. |
| D2V4 | Concept 3: Move and Store: Logistics and Inventory in Balance | 12-15 min | Design transport, warehousing and stock policy together | Share your notes below; next video. |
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

**Hook:** Ten skills. That's what separates someone who configures modules from someone who designs the whole supply chain.

Welcome to Day 2, and congratulations on finishing Day 1! [pause]

**Take notes.** Keep a page open as we go, and share your notes towards the end. [pause]

Your Goal Card needs skills. Here are the top ten. [show slide]

1. **Systems thinking for supply chains**: See plan, source, make, deliver and return as one connected flow.

2. **Capability mapping**: Describe what the supply chain must be able to do, independent of tools.

3. **Supply chain master data modelling**: Model materials, locations, BOMs, routings and partners once, correctly.

4. **Integration and data-flow design**: Decide what's mastered where and how it moves between systems and partners.

5. **Clean core and extensibility**: Extend on SAP BTP without breaking upgrades.

6. **Planning and optimisation literacy**: Know how demand, supply, capacity and inventory constrain each other.

7. **Quality, traceability and compliance design**: Design batch, serial and inspection data in from the start.

8. **Supply chain analytics and KPI design**: Choose the few measures, like OTIF and inventory days, that drive decisions.

9. **AI architecture and governance for supply chains**: Use AI on plans and orders safely, explainably and with trusted data.

10. **Business case and roadmap storytelling**: Turn the design into value, waves and a story leaders fund.

Now open the Skills Scorecard below and rate yourself one to five on each. Circle your lowest two. The six concepts will build them.

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 1.

**On-screen / slide cues:** Top 10 skills slide; Skills Scorecard
**Closing CTA:** Share your notes below; next video.

---

### D2V2: Concept 1: Strategy and Demand: Sense the Market
*Duration: 12-15 min · Purpose: Design the operating model and one trusted demand signal*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below (next video)

**Coach's script**

**Hook:** Every plan downstream inherits the forecast. Get the signal right.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Strategy and Demand: Sense the Market**. It pairs two of the 12 Supply Chain streams, SCM01 Autonomous Supply Chain Strategy (ASC1) and SCM02 Intelligent Demand Planning (APS2). Across the 11 GICS sectors that's 22 of the 132 applied courses in the meta anchor file. We'll look at it through four architecture views: capability, data, integration and decisions. [show slide: concept map]

**1. What is the concept?**

Supply chain strategy sets the operating model: which customers you serve how fast, where you hold stock, what you make or buy, and how autonomous planning should become. Intelligent demand planning turns market signals into one forecast the business plans from, typically in SAP Integrated Business Planning for demand and for sales and operations planning. Architecturally they share one planning model: products, locations, customers and time buckets.

**2. Why is it important?**

If strategy and demand live apart, the forecast optimises the wrong thing and every supply, production and logistics plan inherits the error. One consensus demand signal is where every other supply chain decision starts.

Here's a pattern you'll meet often. A company runs separate forecasts in sales, finance and operations, and the monthly meeting argues about whose number is right. Once one consensus demand plan lives in one planning model, with an agreed override step, the meeting moves from arguing about numbers to deciding trade-offs. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- One demand signal the whole business plans from

- Service levels set on purpose, by customer segment

- A monthly planning cycle that ends in decisions

- A planning model ready for more automation later

**Sector lens.** Consumer Staples plans by customer and promotion. Health Care plans with long lead times and regulated product lifecycles. Same model, different planning levels.

**Your template.** Open the Architecture Decision Record: Strategy and Demand below. For each decision, write the options, your choice and why, so nobody has to guess later.

**Take notes.** Write down one place in your own landscape where two teams plan from different demand numbers today. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 2, Plan to Produce: Supply That Can Be Built.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Architecture Decision Record: Strategy and Demand
**Closing CTA:** Share your notes below; next video.

---

### D2V3: Concept 2: Plan to Produce: Supply That Can Be Built
*Duration: 12-15 min · Purpose: Design the handshake between supply planning and the shop floor*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below (next video)

**Coach's script**

**Hook:** A plan the plant can't build is a wish list.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Plan to Produce: Supply That Can Be Built**. It pairs two of the 12 Supply Chain streams, SCM03 Integrated Supply Planning (APN3) and SCM04 Smart Manufacturing (AMP4). Across the 11 GICS sectors that's 22 of the 132 applied courses in the meta anchor file. We'll look at it through four architecture views: capability, data, integration and decisions. [show slide: concept map]

**1. What is the concept?**

Integrated supply planning turns demand into a feasible supply plan across plants, suppliers and distribution, in SAP Integrated Business Planning for supply or in S/4HANA MRP. Smart manufacturing executes that plan on the shop floor, with S/4HANA production orders and SAP Digital Manufacturing connecting operators, machines and quality checks. Architecturally the key question is where planning stops and execution starts.

**2. Why is it important?**

A plan that ignores capacity becomes a wish list, and a shop floor that doesn't report back leaves planners blind. The handshake between plan and production decides whether promises to customers are real.

Here's a pattern you'll meet often. A manufacturer plans in one tool, schedules in a spreadsheet and confirms production on paper. Once the supply plan, the production order and the operator's confirmation share one flow, planners see shortages while there's still time to act instead of at month end. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- Supply plans that respect real capacity

- Shop-floor status visible to planners the same day

- Fewer expedites and schedule changes

- Reliable order promises to customers

**Sector lens.** Industrials often runs discrete and engineer-to-order flows. Materials and Energy run process manufacturing with batches and continuous lines.

**Your template.** Open the Architecture Decision Record: Plan to Produce below. Decide where planning stops, where execution starts and what flows back.

**Take notes.** Write down one place where your plan and your shop floor disagree, and who finds out first. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 3, Move and Store: Logistics and Inventory in Balance.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Architecture Decision Record: Plan to Produce
**Closing CTA:** Share your notes below; next video.

---

### D2V4: Concept 3: Move and Store: Logistics and Inventory in Balance
*Duration: 12-15 min · Purpose: Design transport, warehousing and stock policy together*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below

**Coach's script**

**Hook:** Inventory pays for every weakness you didn't design out.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Move and Store: Logistics and Inventory in Balance**. It pairs two of the 12 Supply Chain streams, SCM05 Autonomous Logistics and Transportation (ADL5) and SCM06 Resilient Inventory Management (AIN6). Across the 11 GICS sectors that's 22 of the 132 applied courses in the meta anchor file. We'll look at it through four architecture views: capability, data, integration and decisions. [show slide: concept map]

**1. What is the concept?**

Logistics and transportation plan and execute how goods move: freight planning, carrier selection, tendering and freight settlement in SAP Transportation Management. Resilient inventory management decides where and how much stock to hold and runs the warehouse with SAP Extended Warehouse Management. Architecturally they share deliveries, locations and stock: what's in the bin and what's on the truck.

**2. Why is it important?**

Inventory is the buffer that pays for every planning and logistics weakness. Design transport and stock apart and you either hold too much or miss deliveries; design them together and you buy resilience on purpose.

Here's a pattern you'll meet often. A distributor keeps adding safety stock because deliveries keep arriving late. When transport planning and inventory policy are reviewed together, the real cause shows up: a consolidation rule that held shipments back for full loads. The rule changes and the extra stock stops growing. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- Stock held where it protects service, not everywhere

- Transport plans that match warehouse capacity

- Faster, more accurate picking and shipping

- Resilience designed on purpose instead of bought with stock

**Sector lens.** Consumer Discretionary needs peak-season capacity and heavy returns flows. Health Care needs temperature-controlled storage and transport with full batch traceability.

**Your template.** Open the Architecture Decision Record: Move and Store below. Agree the stock policy and the visibility level first, then where warehouse and transport run.

**Take notes.** Write down one place where your organisation holds stock to cover a problem nobody has fixed. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Acceleration.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Architecture Decision Record: Move and Store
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

1. **Start with master data**: Fix materials, locations and partners before you add features.

2. **Draw before you decide**: Put the landscape on one page before any debate.

3. **Write the decision down**: Every significant choice gets an architecture decision record.

4. **Go vertical first**: Design one area in one sector fully before spreading.

5. **Reuse across sectors**: One design, eleven lenses.

6. **Teach in public**: Share your notes and diagrams within 24 hours.

**What it is.** Acceleration is compounding: small, shared, repeated actions that build architectural judgement.

**Why it matters.** Motivation fades; habits don't. Architects grow through many small, visible decisions, not one big course.

**Benefits of doing it right.** You finish sooner, retain more and build a portfolio of diagrams and decisions as you go.

**Trustpilot.** If this course is helping you, please leave us a 5.0-star review on Trustpilot. It helps other professionals find us. [Trustpilot review link: add]

**Day 3 teaser.** Tomorrow: quality and suppliers, sustainability and insight, AI and integration, then your journey and the whole picture. Honestly, you may not want to see how connected all 132 courses really are. If you're brave, come back.

Congratulations on finishing Day 2!

**On-screen / slide cues:** Six acceleration principles; Trustpilot link
**Closing CTA:** Leave a 5.0-star review on Trustpilot.

---

## Artifacts

- [Top 10 Skills Scorecard](Artifacts/Top_10_Skills_Scorecard.md)
- [Architecture Decision Record: Strategy and Demand](Artifacts/Architecture_Decision_Record_Strategy_and_Demand.md)
- [Architecture Decision Record: Plan to Produce](Artifacts/Architecture_Decision_Record_Plan_to_Produce.md)
- [Architecture Decision Record: Move and Store](Artifacts/Architecture_Decision_Record_Move_and_Store.md)
- [Acceleration Plan](Artifacts/Acceleration_Plan.md)

## Quiz

See [Day2_Quiz.md](Day2_Quiz.md) (8 questions).
