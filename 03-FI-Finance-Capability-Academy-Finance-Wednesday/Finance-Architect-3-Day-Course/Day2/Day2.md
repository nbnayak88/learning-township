# Day 2: Skills, Concepts 1-3, Acceleration
*Finance Architect: Design the Connected Financial Enterprise: 12 streams. 6 design decisions. One architecture of money.*

## Outline

| Video | Title | Duration | Purpose | CTA |
|---|---|---|---|---|
| D2V1 | Skills | 10-12 min | Top 10 skills to reach the goal | Share your notes below; next video. |
| D2V2 | Concept 1: Close and Payables: Record to Report Meets Procure to Pay | 12-15 min | Design the ledger backbone and the payables flow that feeds it | Share your notes below; next video. |
| D2V3 | Concept 2: Revenue and Tax: Order to Cash, Invoice to Return | 12-15 min | Design receivables and tax so cash comes in and every country is compliant | Share your notes below; next video. |
| D2V4 | Concept 3: Treasury and Planning: Cash Today, Plan Tomorrow | 12-15 min | Design cash visibility, liquidity and planning to work from one set of numbers | Share your notes below; next video. |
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

**Hook:** Ten skills. That's what separates someone who configures a module from someone who designs the whole finance landscape.

Welcome to Day 2, and congratulations on finishing Day 1! [pause]

**Take notes.** Keep a page open as we go, and share your notes towards the end. [pause]

Your Goal Card needs skills. Here are the top ten. [show slide]

1. **Systems thinking for finance processes**: See record to report, procure to pay and order to cash as one connected flow.

2. **Capability mapping**: Describe what finance must be able to do, independent of tools.

3. **Ledger and financial data modelling**: Design company codes, ledgers, the chart of accounts and profit centres once, correctly.

4. **Integration and data-flow design**: Decide what's mastered where and how postings and payments move.

5. **Clean core and extensibility**: Extend on SAP BTP without breaking upgrades.

6. **Accounting, tax and regulatory literacy**: Know where accounting standards, tax and regulation constrain the design.

7. **Controls, security and audit design**: Design segregation of duties, controls and audit trails into the architecture.

8. **Financial analytics and KPI design**: Choose the few measures that drive decisions, from days to close to cash conversion.

9. **AI architecture and governance for finance**: Use AI on financial data safely, explainably and with trusted data.

10. **Business case and roadmap storytelling**: Turn the design into value, waves and a story a CFO funds.

Now open the Skills Scorecard below and rate yourself one to five on each. Circle your lowest two. The six concepts will build them.

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 1.

**On-screen / slide cues:** Top 10 skills slide; Skills Scorecard
**Closing CTA:** Share your notes below; next video.

---

### D2V2: Concept 1: Close and Payables: Record to Report Meets Procure to Pay
*Duration: 12-15 min · Purpose: Design the ledger backbone and the payables flow that feeds it*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below (next video)

**Coach's script**

**Hook:** A fast close starts with clean payables.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Close and Payables: Record to Report Meets Procure to Pay**. It pairs two of the 12 Finance streams, FI01 Autonomous Financial Close (AFR1) and FI02 Autonomous Payables (APT2). Across the 11 GICS sectors that's 22 of the 132 applied courses in the meta anchor file. We'll look at it through four architecture views: capability, data, integration and decisions. [show slide: concept map]

**1. What is the concept?**

The close is how the business turns a month of transactions into numbers it can sign. In SAP S/4HANA it runs on the Universal Journal, with Advanced Financial Closing to orchestrate the tasks and Group Reporting for consolidation. Payables is the largest daily feed into that ledger: invoices received, matched, approved and paid. Architecturally, the ledger design is the foundation slab and payables is the busiest door into it.

**2. Why is it important?**

Most slow closes aren't slow because of the close itself. They're slow because of what arrives late or dirty: unmatched invoices, missing accruals, manual journals to fix upstream errors. Design the ledger and the payables flow together and the close gets shorter without heroics.

Here's a pattern you'll meet often. A group closes in its ERP but keeps a large spreadsheet of manual accruals because invoices arrive and get approved late. Once invoice capture, matching and approval are designed as one flow into the ledger, the spreadsheet shrinks and the close conversation shifts from chasing numbers to explaining them. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- One ledger design every company code follows

- Fewer manual journals and accruals at period end

- A close orchestrated as a task list, not a memory

- Payables that pay on time and capture every discount the business negotiated

**Sector lens.** In Energy, joint venture accounting shapes the ledger. In Financial Services, parallel accounting for several standards is the norm. In Real Estate, lease accounting touches both the ledger and payables. Same architecture, different weight.

**Your template.** Open the Architecture Decision Record: Close and Payables below. For each decision, write the options, your choice and why, so nobody has to guess later.

**Take notes.** Write down the one manual step in your organisation's close that exists only because something upstream arrives late. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 2, Revenue and Tax: Order to Cash, Invoice to Return.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Architecture Decision Record: Close and Payables
**Closing CTA:** Share your notes below; next video.

---

### D2V3: Concept 2: Revenue and Tax: Order to Cash, Invoice to Return
*Duration: 12-15 min · Purpose: Design receivables and tax so cash comes in and every country is compliant*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below (next video)

**Coach's script**

**Hook:** Revenue isn't real until it's collected, and it isn't compliant until it's reported.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Revenue and Tax: Order to Cash, Invoice to Return**. It pairs two of the 12 Finance streams, FI03 Intelligent Revenue Operations (AOT3) and FI04 Digital Tax Enterprises (ATX4). Across the 11 GICS sectors that's 22 of the 132 applied courses in the meta anchor file. We'll look at it through four architecture views: capability, data, integration and decisions. [show slide: concept map]

**1. What is the concept?**

Intelligent Revenue Operations covers the finance side of order to cash: credit management, receivables, dunning, disputes and cash application. Digital Tax covers indirect tax determination, e-invoicing and statutory reporting, with SAP Document and Reporting Compliance for the country obligations. Architecturally they share the customer invoice: the same document that creates a receivable creates a tax obligation.

**2. Why is it important?**

Cash tied up in receivables is cash the business can't use, and a tax error on an invoice multiplies across every invoice that follows. As more countries require real-time e-invoicing, tax is no longer a month-end report; it's part of the billing flow.

Here's a pattern you'll meet often. A company rolls out a new billing process and only then learns that one country requires invoices to be cleared by the tax authority before they reach the customer. Once tax requirements are designed into the invoice flow from the start, each new country becomes a configuration and compliance task, not an emergency project. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- Faster cash collection with automated cash application

- Credit risk managed before orders ship, not after

- Tax determined once, correctly, on every invoice

- A repeatable pattern for each new country's e-invoicing rules

**Sector lens.** Consumer Staples and Consumer Discretionary deal with high invoice volumes and deductions. Industrials deal with milestone and project billing. Health Care and Utilities face sector-specific tax and billing rules.

**Your template.** Open the Architecture Decision Record: Revenue and Tax below. Design the customer invoice once, then decide where credit, cash and tax read from it.

**Take notes.** Write down one country or customer segment where your invoices create tax or collection problems today. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 3, Treasury and Planning: Cash Today, Plan Tomorrow.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Architecture Decision Record: Revenue and Tax
**Closing CTA:** Share your notes below; next video.

---

### D2V4: Concept 3: Treasury and Planning: Cash Today, Plan Tomorrow
*Duration: 12-15 min · Purpose: Design cash visibility, liquidity and planning to work from one set of numbers*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below

**Coach's script**

**Hook:** Know your cash today. Plan your cash tomorrow.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Treasury and Planning: Cash Today, Plan Tomorrow**. It pairs two of the 12 Finance streams, FI05 Autonomous Treasury Operations (ATR5) and FI06 Enterprise Financial Planning (AFP6). Across the 11 GICS sectors that's 22 of the 132 applied courses in the meta anchor file. We'll look at it through four architecture views: capability, data, integration and decisions. [show slide: concept map]

**1. What is the concept?**

Treasury Operations covers bank connectivity, cash positioning, liquidity forecasting, payments and financial risk, with Cash Management and SAP Treasury and Risk Management. Enterprise Financial Planning covers budgets, forecasts and scenarios, typically with SAP Analytics Cloud planning. Architecturally both need the same actuals, the same organisational structure and a clear line from today's cash to tomorrow's plan.

**2. Why is it important?**

When treasury and planning work from different numbers, the business finds out about a cash gap late and argues about which forecast is right. Connected, the liquidity forecast and the financial plan inform each other and leaders decide from one picture.

Here's a pattern you'll meet often. A group runs its liquidity forecast in one spreadsheet and its rolling financial forecast in another, owned by different teams. Once both read actuals from the same ledger and planning shares the treasury view of cash, the monthly debate about whose number is right turns into a decision about what to do. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- Daily cash visibility across banks and entities

- Liquidity forecasts tied to the financial plan

- Faster scenario planning on trusted actuals

- Payments and bank connections secured and standardised

**Sector lens.** Energy and Materials manage commodity and currency exposure. Financial Services has regulatory liquidity requirements. Information Technology plans around subscription revenue and fast growth.

**Your template.** Open the Architecture Decision Record: Treasury and Planning below. Agree where actuals and cash come from first, then decide how treasury and planning share them.

**Take notes.** Write down one decision in your organisation that waits because cash and plan numbers don't agree. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Acceleration.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Architecture Decision Record: Treasury and Planning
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

1. **Start with the ledger**: Fix the financial data model before you add features.

2. **Draw before you decide**: Put the landscape on one page before any debate.

3. **Write the decision down**: Every significant choice gets an architecture decision record.

4. **Go vertical first**: Design one area in one sector fully before spreading.

5. **Reuse across sectors**: One design, eleven lenses.

6. **Teach in public**: Share your notes and diagrams within 24 hours.

**What it is.** Acceleration is compounding: small, shared, repeated actions that build architectural judgement.

**Why it matters.** Motivation fades; habits don't. Architects grow through many small, visible decisions, not one big course.

**Benefits of doing it right.** You finish sooner, retain more and build a portfolio of diagrams and decisions as you go.

**Trustpilot.** If this course is helping you, please leave us a 5.0-star review on Trustpilot. It helps other professionals find us. [Trustpilot review link: add]

**Day 3 teaser.** Tomorrow: cost and assets, governance and intelligence, AI and integration, then your journey and the whole picture. Honestly, you may not want to see how connected all 132 courses really are. If you're brave, come back.

Congratulations on finishing Day 2!

**On-screen / slide cues:** Six acceleration principles; Trustpilot link
**Closing CTA:** Leave a 5.0-star review on Trustpilot.

---

## Artifacts

- [Top 10 Skills Scorecard](Artifacts/Top_10_Skills_Scorecard.md)
- [Architecture Decision Record: Close and Payables](Artifacts/Architecture_Decision_Record_Close_and_Payables.md)
- [Architecture Decision Record: Revenue and Tax](Artifacts/Architecture_Decision_Record_Revenue_and_Tax.md)
- [Architecture Decision Record: Treasury and Planning](Artifacts/Architecture_Decision_Record_Treasury_and_Planning.md)
- [Acceleration Plan](Artifacts/Acceleration_Plan.md)

## Quiz

See [Day2_Quiz.md](Day2_Quiz.md) (8 questions).
