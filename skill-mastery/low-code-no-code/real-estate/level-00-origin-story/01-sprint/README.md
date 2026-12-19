# Two-hour Origin Story sprint

**Context:** General · Business Transformation Management · Applied Application Architecture (AA) · PIL (Discover) · Real Estate · OmniEstate Properties.

**Starting level:** The Origin Story. **Original destination:** Pre-Foundation awareness. **Expected outcome:** Gain awareness of the enterprise solution landscape.

*Archive note: The six mission topics and timings below were recovered from the original sprint. The explanatory text is an editorial reconstruction, not a verbatim transcript.*

## Sprint objectives

By the end of 120 minutes, explain why low-code/no-code (LCNC) emerged; trace the progression from programming abstractions and rapid application development to visual, cloud and AI-assisted development; distinguish LCNC from pro-code, workflow automation and AI-native development; identify the main architectural building blocks; and select a sensible solution approach for a real-estate problem.

## Six missions — exactly 120 minutes

| Mission | Time | Key question | Activity and evidence |
|---|---:|---|---|
| 1. Origin and evolution | 20 min | Where did LCNC come from? | Draw a timeline of abstraction and reuse. Read IBM (8 min) and Springer (7 min); use 5 min to explain the milestones. |
| 2. Purpose and motivation | 20 min | Why does the enterprise need it? | Read IBM's comparison (10 min); contrast waiting for IT with governed self-service, and identify two risks. |
| 3. Applied application architecture | 25 min | What happens behind a visual builder? | Microsoft overview (10 min); sketch UI, workflow, data, integrations, identity, lifecycle and monitoring. |
| 4. Solution landscape | 25 min | When should we choose which approach? | SAP Build (8 min), Mendix (7 min); map platform categories and trade-offs to OmniEstate. |
| 5. Real-estate experiment | 25 min | How does this work in practice? | Model a tenant maintenance request with roles, data, states and integration. Use synthetic data and identify one failure case. |
| 6. Rapid review | 5 min | Can I teach it without notes? | Explain the differences, lifecycle, guardrail and business outcome. |

## Mission 1 — The evolution of abstraction

| Era (approximate) | Shift | Why this matters |
|---|---|---|
| 1950s–1970s | High-level languages and increasingly abstract development tools | Express logic instead of directly managing machine details. |
| 1980s–1990s | Fourth-generation languages, database/forms tools and rapid application development (RAD) | Reusable visual building blocks and business-oriented models accelerated development well before LCNC was named. |
| 2000s | Model-driven development, workflow/BPM, service-oriented integration and hosted platforms | Separate design models, execution and reusable services. |
| 2010s | Low-code becomes an enterprise platform category; cloud and connectors expand access | A 2014 Forrester report documents low-code as a fast-delivery approach; this did not mark the invention of all underlying technology. |
| 2020s | No-code ecosystems, citizen development, fusion teams and AI-assisted building | More people can assemble solutions, with greater need for governance. |
| AI-native and agentic direction | Natural-language generation and agents that invoke tools at runtime | Generated applications still need testing, architecture, security and accountable execution. |

History is overlapping, not a sequence in which older approaches disappeared.

## Mission 2 — Why enterprises adopt LCNC

- Shorter feedback loops and less repetitive engineering.
- Greater business participation, experimentation and fit to real needs.
- Reusable connectors, workflows and templates.
- Opportunity to shift professional engineers toward differentiated capabilities.
- Risks: application duplication, poor processes digitized faster, data exposure, vendor dependence and unplanned lifetime costs.

No-code means configuring within platform constraints; low-code adds extensibility; pro-code provides greater engineering control; AI-native development generates software with AI assistance. None eliminates the software underneath or the need for appropriate testing.

## Mission 3 — Seven architectural building blocks

| Block | OmniEstate example |
|---|---|
| Presentation and experience | Tenant form, manager queue, technician mobile view |
| Workflow and process | Submit, triage, approve, assign, resolve, close |
| Data modelling | Property, unit, tenant, complaint, work order, cost entry |
| Integration and APIs | Property system and ERP, notification services |
| Identity and security | Tenant sees own requests; technician sees assigned work |
| Governance and lifecycle | Dev/test/prod, owner, approvals, rollback |
| Analytics and monitoring | SLA, repeat repairs, cost per unit, satisfaction |

Security and governance are cross-cutting responsibilities. The runtime executes configured or generated artifacts; not every platform exports editable source. The platform is not automatically the system of record.

## Mission 4 — Enterprise solution landscape

| Category | Illustrative examples | Best-fit pattern |
|---|---|---|
| Citizen development | Power Platform, form builders | Governed team tools |
| Enterprise low-code | Mendix, OutSystems | Multi-role applications with extension needs |
| ERP extensions | SAP Build | Extend existing enterprise capabilities without duplicating core business logic |
| Workflow and cases | Appian, Pega | Rules, cases and multi-step decisions |
| Integration automation | n8n, Pabbly, enterprise iPaaS | Connect applications and orchestrate actions |
| AI-native prototypes | Lovable, Bolt | Validate a new experience using sandbox data |
| Professional engineering | Conventional frameworks and services | Complex, specialized, high-control logic |

Examples are illustrative categories rather than verified platform-fit or production recommendations. In practice the categories overlap; test capability and TCO.

## Mission 5 — OmniEstate maintenance experiment

Scenario: a tenant reports a leak; the manager reviews it; the technician fixes it; costs go to ERP; the tenant is notified. Start with five synthetic requests. Sketch the screen and status transitions, define basic roles, identify where the authoritative property and financial data lives, and simulate a failed ERP posting followed by a retry. Ask what happens when a user is not authorized, a technician misses an SLA, or an integration is unavailable. Draw the seven blocks and name the human app owner.

**Evidence to save:** process sketch, schema, role matrix, API contract assumption, two happy-path and two negative test cases, and a measurable hypothesis (e.g., reduce approval delay).

## Mission 6 — Five-minute rapid review

- [ ] Explain LCNC origins and the role of abstraction in one sentence.
- [ ] Compare no-code, low-code, pro-code, workflow automation and AI-native development.
- [ ] Name seven architectural building blocks and why governance spans them.
- [ ] Sketch an end-to-end maintenance workflow and identify the system of record.
- [ ] Name a use case to avoid, one risk to mitigate and one outcome to measure.
- [ ] Make the no-code or low-code trade-off explicit for a simple inspection versus an ERP-integrated case.

## Guided resources (50 minutes within the sprint)

| Resource | Focused time |
|---|---:|
| [IBM — What is low-code?](https://www.ibm.com/think/topics/low-code) | 8 min |
| [Bock and Frank — Low-Code Platform, Springer](https://link.springer.com/article/10.1007/s12599-021-00726-8) | 7 min |
| [IBM — Low-code vs. no-code](https://www.ibm.com/think/topics/low-code-vs-no-code) | 10 min |
| [Microsoft Learn — Power Platform business value](https://learn.microsoft.com/training/modules/describe-business-value-microsoft-power-platform/) | 10 min |
| [SAP Build](https://www.sap.com/products/technology-platform/build.html) | 8 min |
| [Mendix — Low-code guide](https://www.mendix.com/low-code-guide/) | 7 min |

The focused minutes are reading/viewing allocations, not full course durations. See the curated resource stage for a deeper follow-up. Exact original resource URLs were not recoverable; these are verified matching resources.

**Memory anchor:** Configure before customizing; reuse before building; govern before scaling; measure outcomes, not app counts.
