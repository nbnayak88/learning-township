# Day 2: Skills, Concepts 1-3, Acceleration: student slides and timings

*Finance Architect: Design the Connected Financial Enterprise*

Total running time: about 62:30. Times are suggested, from each video's planned length.

## Video 1 · D2V1 Skills (11:00, starts at 00:00 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:45 | Opening | Ten skills. That's what separates someone who configures a module from someone who designs the whole finance landscape. |
| 00:45-01:30 | Welcome to Day 2 | Congratulations on finishing Day 1. / Keep a page open for notes. |
| 01:30-04:40 | Top 10 skills (1 to 5) | 1. Systems thinking for finance processes: See record to report, procure to pay and order to cash as one connected flow. / 2. Capability mapping: Describe what finance must be able to do, independent of tools. / 3. Ledger and financial data modelling: Design company codes, ledgers, the chart of accounts and profit centres once, correctly. / 4. Integration and data-flow design: Decide what's mastered where and how postings and payments move. / 5. Clean core and extensibility: Extend on SAP BTP without breaking upgrades. |
| 04:40-08:10 | Top 10 skills (6 to 10) | 6. Accounting, tax and regulatory literacy: Know where accounting standards, tax and regulation constrain the design. / 7. Controls, security and audit design: Design segregation of duties, controls and audit trails into the architecture. / 8. Financial analytics and KPI design: Choose the few measures that drive decisions, from days to close to cash conversion. / 9. AI architecture and governance for finance: Use AI on financial data safely, explainably and with trusted data. / 10. Business case and roadmap storytelling: Turn the design into value, waves and a story a CFO funds. |
| 08:10-09:45 | Rate yourself | Open the Skills Scorecard. / Rate each skill from 1 to 5. / Circle your lowest two. The six concepts will build them. |
| 09:45-11:00 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 2 · D2V2 Concept 1: Close and Payables: Record to Report Meets Procure to Pay (13:30, starts at 11:00 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:35 | Opening | A fast close starts with clean payables. |
| 00:35-01:20 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:20-01:55 | Today's concept: Close and Payables: Record to Report Meets Procure to Pay | Design the ledger backbone and the payables flow that feeds it. |
| 01:55-04:30 | What is it? | The close is how the business turns a month of transactions into numbers it can sign. / In SAP S/4HANA it runs on the Universal Journal, with Advanced Financial Closing to orchestrate the tasks and Group Reporting for consolidation. / Payables is the largest daily feed into that ledger: invoices received, matched, approved and paid. / Architecturally, the ledger design is the foundation slab and payables is the busiest door into it. |
| 04:30-06:05 | Why is it important? | Most slow closes aren't slow because of the close itself. / They're slow because of what arrives late or dirty: unmatched invoices, missing accruals, manual journals to fix upstream errors. / Design the ledger and the payables flow together and the close gets shorter without heroics. |
| 06:05-07:55 | A pattern you'll meet | A group closes in its ERP but keeps a large spreadsheet of manual accruals because invoices arrive and get approved late. / Once invoice capture, matching and approval are designed as one flow into the ledger, the spreadsheet shrinks and the close conversation shifts from chasing numbers to explaining them. |
| 07:55-09:15 | Benefits of doing it right | One ledger design every company code follows / Fewer manual journals and accruals at period end / A close orchestrated as a task list, not a memory / Payables that pay on time and capture every discount the business negotiated |
| 09:15-10:30 | Sector lens | In Energy, joint venture accounting shapes the ledger. / In Financial Services, parallel accounting for several standards is the norm. / In Real Estate, lease accounting touches both the ledger and payables. / Same architecture, different weight. |
| 10:30-11:20 | Your template: Architecture Decision Record: Close and Payables | For each decision, write the options, your choice and why, so nobody has to guess later. / Columns: Decision, Options, Choice, Why, Owner, Date |
| 11:20-12:25 | Reflect | Write down the one manual step in your organisation's close that exists only because something upstream arrives late. |
| 12:25-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 3 · D2V3 Concept 2: Revenue and Tax: Order to Cash, Invoice to Return (13:30, starts at 24:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:35 | Opening | Revenue isn't real until it's collected, and it isn't compliant until it's reported. |
| 00:35-01:20 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:20-01:55 | Today's concept: Revenue and Tax: Order to Cash, Invoice to Return | Design receivables and tax so cash comes in and every country is compliant. |
| 01:55-04:05 | What is it? | Intelligent Revenue Operations covers the finance side of order to cash: credit management, receivables, dunning, disputes and cash application. / Digital Tax covers indirect tax determination, e-invoicing and statutory reporting, with SAP Document and Reporting Compliance for the country obligations. / Architecturally they share the customer invoice: the same document that creates a receivable creates a tax obligation. |
| 04:05-05:45 | Why is it important? | Cash tied up in receivables is cash the business can't use, and a tax error on an invoice multiplies across every invoice that follows. / As more countries require real-time e-invoicing, tax is no longer a month-end report; it's part of the billing flow. |
| 05:45-07:50 | A pattern you'll meet | A company rolls out a new billing process and only then learns that one country requires invoices to be cleared by the tax authority before they reach the customer. / Once tax requirements are designed into the invoice flow from the start, each new country becomes a configuration and compliance task, not an emergency project. |
| 07:50-09:05 | Benefits of doing it right | Faster cash collection with automated cash application / Credit risk managed before orders ship, not after / Tax determined once, correctly, on every invoice / A repeatable pattern for each new country's e-invoicing rules |
| 09:05-10:15 | Sector lens | Consumer Staples and Consumer Discretionary deal with high invoice volumes and deductions. / Industrials deal with milestone and project billing. / Health Care and Utilities face sector-specific tax and billing rules. |
| 10:15-11:05 | Your template: Architecture Decision Record: Revenue and Tax | Design the customer invoice once, then decide where credit, cash and tax read from it. / Columns: Decision, Options, Choice, Why, Owner, Date |
| 11:05-12:15 | Reflect | Write down one country or customer segment where your invoices create tax or collection problems today. |
| 12:15-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 4 · D2V4 Concept 3: Treasury and Planning: Cash Today, Plan Tomorrow (13:30, starts at 38:00 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:35 | Opening | Know your cash today. Plan your cash tomorrow. |
| 00:35-01:25 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:25-02:00 | Today's concept: Treasury and Planning: Cash Today, Plan Tomorrow | Design cash visibility, liquidity and planning to work from one set of numbers. |
| 02:00-04:15 | What is it? | Treasury Operations covers bank connectivity, cash positioning, liquidity forecasting, payments and financial risk, with Cash Management and SAP Treasury and Risk Management. / Enterprise Financial Planning covers budgets, forecasts and scenarios, typically with SAP Analytics Cloud planning. / Architecturally both need the same actuals, the same organisational structure and a clear line from today's cash to tomorrow's plan. |
| 04:15-05:55 | Why is it important? | When treasury and planning work from different numbers, the business finds out about a cash gap late and argues about which forecast is right. / Connected, the liquidity forecast and the financial plan inform each other and leaders decide from one picture. |
| 05:55-08:00 | A pattern you'll meet | A group runs its liquidity forecast in one spreadsheet and its rolling financial forecast in another, owned by different teams. / Once both read actuals from the same ledger and planning shares the treasury view of cash, the monthly debate about whose number is right turns into a decision about what to do. |
| 08:00-09:05 | Benefits of doing it right | Daily cash visibility across banks and entities / Liquidity forecasts tied to the financial plan / Faster scenario planning on trusted actuals / Payments and bank connections secured and standardised |
| 09:05-10:00 | Sector lens | Energy and Materials manage commodity and currency exposure. / Financial Services has regulatory liquidity requirements. / Information Technology plans around subscription revenue and fast growth. |
| 10:00-10:55 | Your template: Architecture Decision Record: Treasury and Planning | Agree where actuals and cash come from first, then decide how treasury and planning share them. / Columns: Decision, Options, Choice, Why, Owner, Date |
| 10:55-12:10 | Reflect | Write down one decision in your organisation that waits because cash and plan numbers don't agree. |
| 12:10-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 5 · D2V5 Acceleration (11:00, starts at 51:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:45 | Opening | The architects who grow fastest aren't the smartest. They follow six habits. |
| 00:45-01:45 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:45-05:20 | Six acceleration principles | 1. Start with the ledger: Fix the financial data model before you add features. / 2. Draw before you decide: Put the landscape on one page before any debate. / 3. Write the decision down: Every significant choice gets an architecture decision record. / 4. Go vertical first: Design one area in one sector fully before spreading. / 5. Reuse across sectors: One design, eleven lenses. / 6. Teach in public: Share your notes and diagrams within 24 hours. |
| 05:20-07:20 | Why it works | Acceleration is compounding: small, shared, repeated actions that build architectural judgement. / Motivation fades; habits don't. Architects grow through many small, visible decisions, not one big course. / You finish sooner, retain more and build a portfolio of diagrams and decisions as you go. |
| 07:20-08:35 | Help others find this course | If this course is helping you, please leave a 5.0-star review on Trustpilot. / The link is below this video. |
| 08:35-10:20 | Tomorrow | Tomorrow: cost and assets, governance and intelligence, AI and integration, then your journey and the whole picture. / Honestly, you may not want to see how connected all 132 courses really are. / If you're brave, come back. |
| 10:20-11:00 | Day 2 done | Congratulations on finishing Day 2! |

