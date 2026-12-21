# Day 3: Concepts 4-6, Journey, Connect the Dots: student slides and timings

*Transformation Architect: Design the Connected, Future-Ready Enterprise*

Total running time: about 62:30. Times are suggested, from each video's planned length.

## Video 1 · D3V1 Concept 4: Cloud and Connection: Clean Core, Connected Enterprise (13:30, starts at 00:00 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:35 | Opening | Move to the cloud without a clean core and you've moved the mess. |
| 00:35-01:25 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:25-02:00 | Today's concept: Cloud and Connection: Clean Core, Connected Enterprise | Design a clean-core cloud landscape and the integration that connects it. |
| 02:00-04:45 | What is it? | Digital Cloud-Enabled Enterprises designs the move to cloud ERP, often with RISE with SAP, keeping the core standard and putting extensions on SAP Business Technology Platform. / Connected Enterprise Ecosystems designs how the enterprise connects internally and with customers, suppliers and partners, typically through SAP Integration Suite with APIs and events. / Architecturally the question is what stays in the core, what sits beside it, and how it all talks. |
| 04:45-06:10 | Why is it important? | Custom code in the core makes every upgrade slow and risky. / Point-to-point interfaces make every change expensive. / A clean core with a governed integration layer keeps the landscape upgrade-safe and lets partners plug in without rebuilding. |
| 06:10-08:10 | A pattern you'll meet | A company plans to lift its heavily customised ERP into the cloud as it is. / The architecture review classifies each custom object: some go back to standard, some move to side-by-side extensions on SAP BTP and the rest are retired. / The move gets smaller and future upgrades get easier. |
| 08:10-09:15 | Benefits of doing it right | An ERP core that stays upgrade-safe / Extensions that don't break with each release / Partners and systems connected through one governed layer / Faster change because interfaces are reusable |
| 09:15-10:15 | Sector lens | Consumer Discretionary connects to marketplaces and logistics partners. / Utilities connect to metering and field systems. / The integration layer is the same pattern; the partners differ. |
| 10:15-11:05 | Your template: Architecture Decision Record: Cloud and Connection | Decide the deployment model and extension rules first, then the integration platform and patterns. / Columns: Decision, Options, Choice, Why, Owner, Date |
| 11:05-12:15 | Reflect | Write down one custom change in your landscape that you'd move out of the core. |
| 12:15-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 2 · D3V2 Concept 5: Trust and Intelligence: Resilient by Design, Steered by Evidence (13:30, starts at 13:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:35 | Opening | You can't steer a transformation you can't see, or trust one you can't control. |
| 00:35-01:25 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:25-02:00 | Today's concept: Trust and Intelligence: Resilient by Design, Steered by Evidence | Design controls and resilience in, and the intelligence that steers the change. |
| 02:00-04:35 | What is it? | Trust, Risk and Resilient Enterprises builds governance, risk, compliance and resilience into the architecture, for example access and process controls in SAP GRC and recovery targets for critical processes. / Transformation Intelligence gives leaders a live view of the change: KPIs, process conformance from SAP Signavio Process Intelligence and portfolio insight from SAP LeanIX. / Architecturally both read the same process and control data. |
| 04:35-06:00 | Why is it important? | Controls added after go-live are costly and leave gaps. / A transformation steered by quarterly slides finds problems too late. / Designed together, controls are monitored continuously and leaders see risk and progress in one view. |
| 06:00-08:05 | A pattern you'll meet | An audit finds that a new approval process lets the same person create and approve payments. / Because controls were never part of the design, the fix means rework. / In the next wave, segregation of duties is defined at design time and monitored continuously, and the audit finds nothing to report. |
| 08:05-09:10 | Benefits of doing it right | Controls designed in, not bolted on / Recovery targets for the processes that matter most / One live view of progress, risk and conformance / Faster, evidence-based steering decisions |
| 09:10-10:00 | Sector lens | Financial Services and Health Care face the strictest controls and audits. / Energy and Utilities focus on operational resilience of critical infrastructure. |
| 10:00-11:05 | Your template: Architecture Decision Record: Trust and Intelligence | Agree the control framework and resilience targets, then where transformation KPIs come from and how often leaders see them. / Columns: Decision, Options, Choice, Why, Owner, Date |
| 11:05-12:20 | Reflect | Write down one control in your organisation that's checked by hand after the fact. |
| 12:20-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 3 · D3V3 Concept 6: AI and Sustainability: Intelligent, Responsible, Future-Ready (13:30, starts at 27:00 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:40 | Opening | AI without trusted data is a demo. Sustainability without data is a promise. |
| 00:40-01:30 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 01:30-02:10 | Today's concept: AI and Sustainability: Intelligent, Responsible, Future-Ready | Design governed AI and measurable sustainability on the same data backbone. |
| 02:10-04:20 | What is it? | AI-Powered Enterprises brings SAP Business AI and Joule into everyday work, from assistance to automation and agents, with governance around them. / Sustainable Future-Ready Enterprises makes environmental, social and governance performance measurable and reportable, for example with SAP Sustainability Control Tower. / Architecturally both depend on the trusted, integrated data you designed earlier. |
| 04:20-06:00 | Why is it important? | AI is only as good as the data it can reach and the governance around it. / Sustainability reporting is only as credible as the data behind it. / Built on the same backbone, both become trustworthy and both can scale. |
| 06:00-07:45 | A pattern you'll meet | A company launches an AI assistant for procurement, but its answers vary because supplier data sits in several systems. / After the supplier record is consolidated and integrated, the assistant becomes reliable, and the same data now feeds supplier emissions reporting. |
| 07:45-09:05 | Benefits of doing it right | AI use cases that rest on trusted data / Clear human review, logging and data limits for AI / Sustainability metrics that stand up to scrutiny / One data backbone serving both AI and reporting |
| 09:05-09:55 | Sector lens | Materials and Energy face heavy emissions reporting. / Communication Services and Information Technology tend to lead on AI-driven service and automation. |
| 09:55-10:55 | Your template: Architecture Decision Record: AI and Sustainability | Agree the AI gate and governance first, then the platforms and where sustainability data comes from. / Columns: Decision, Options, Choice, Why, Owner, Date |
| 10:55-12:10 | Reflect | Write down one AI or sustainability goal in your organisation that would fail today because of the data underneath. |
| 12:10-13:30 | Your turn: share your notes | Write three lines: what you learned, what surprised you, what you'll do first. / Post them in the comments below. |

## Video 4 · D3V4 Journey (11:00, starts at 40:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:55 | Opening | Knowing the map isn't the same as being trusted to draw it. Here's the road. |
| 00:55-02:10 | Quick check | Did you share your notes from the last video? / If not, pause now, post three lines, then come back. |
| 02:10-04:00 | STARTER: Transformation Analyst | Time: 0-6 months / Skills: Skills 1-3, 8 / Traits: Curious, structured, humble / You're there when you can draw a capability map and a current-state landscape for one company and explain them. |
| 04:00-06:00 | PRO: Transformation Solution Architect | Time: 6-24 months / Skills: Skills 1-8 / Traits: Ownership, clear writer, trusted by business and IT / You're there when you design a multi-stream target architecture with a decision log for a real programme. |
| 06:00-07:55 | STAR: Enterprise Transformation Architect | Time: 2-5 years / Skills: All 10 skills / Traits: Strategic, generous, accountable / You're there when you own the transformation architecture and roadmap across units and sectors, chair design reviews and mentor others. |
| 07:55-09:05 | Your commitment | Focus. Effort. Dedication. Surrender to the system. / Follow the system even on the days you think you know better. |
| 09:05-11:00 | Share your commitment | Fill in the Commitment Pledge below. / Write your target stage and the date, and post it in the comments. |

## Video 5 · D3V5 Connect Dots (11:00, starts at 51:30 in this day)

| Time | Segment | On the slide |
|---|---|---|
| 00:00-00:40 | Opening | You started with 132 courses. You're finishing with one picture. |
| 00:40-01:20 | Congratulations | You've finished all three days. |
| 01:20-06:30 | Connect the dots | 1. Strategy and Architecture: From Ambition to Blueprint: link the strategy to capabilities before anyone funds a programme. / 2. Process and Change: Design How Work and People Move: one process hierarchy with owners, and roles designed to keep it alive. / 3. Value and Data: Prove It With Trusted Numbers: one definition, one owner, one trusted source for every value KPI. / 4. Cloud and Connection: Clean Core, Connected Enterprise: keep the core clean, extend beside it, connect through one governed layer. / 5. Trust and Intelligence: Resilient by Design, Steered by Evidence: design controls in, and steer with live evidence. / 6. AI and Sustainability: Intelligent, Responsible, Future-Ready: governed AI and credible sustainability on one trusted data backbone. |
| 06:30-07:55 | The whole picture | Twelve streams, six design areas, four views, eleven sectors: 132 applied courses, one picture. / Every transformation you meet from now on, you'll know where each part sits and what decisions it needs. |
| 07:55-09:15 | Pause and share | Post your single biggest learning below. |
| 09:15-10:20 | Go deeper | Want guidance to Enterprise Transformation Architect level? Join the L3 certification and coaching waitlist or the Zoom showcase. / The link is below this video. |
| 10:20-11:00 | Next | Bonus 1: Build the Transformation Business Case |

