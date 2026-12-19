# Sprint mastery quiz with model answers

Ten progressively harder questions. Each has a model answer, what a 10 looks like, common misses and a prompt to go deeper. Use the improve space to add what the model leaves out.

## Q1 (Recall and comprehension)

**What is an architecture decision record, and why does it matter more as the platform grows?**

**Model answer**

- An ADR is a short note of one decision: the context, the options considered, the choice, the reasons and the consequences.
- As a platform grows, many people make decisions over years. Without records, nobody remembers why a choice was made, so decisions are repeated, reversed or ignored.
- ADRs let reviewers challenge reasoning, help new team members and show when a principle was knowingly broken.

**What a 10 looks like:** Defines the contents, explains why scale increases the value and names reviewer and onboarding uses.

**Common misses:** Describing an ADR as documentation of the finished design instead of a record of the decision.

**Go deeper:** How would you decide which decisions need an ADR and which do not?

**Your improvement:** (write here)

## Q2 (Recall and comprehension)

**Explain a source of truth and a canonical model using Property, Unit and Lease.**

**Model answer**

- A source of truth is the one system accountable for a data item. For example, the lease system might own Lease terms, while a property system owns Property and Unit.
- Other systems may hold copies, but changes are made at the source and flow outward.
- A canonical model is a common definition of Property, Unit and Lease (names, identifiers, key fields) that systems map to, so integration does not need a unique translation between every pair.
- Together they reduce conflicting versions and the cost of each new connection.

**What a 10 looks like:** Uses the example, distinguishes ownership from copies and explains the integration benefit.

**Common misses:** Treating the canonical model as a new database to be built for everything.

**Go deeper:** What would you do when two systems both claim to own the same field?

**Your improvement:** (write here)

## Q3 (Recall and comprehension)

**Compare synchronous and asynchronous integration, and give a lease-platform example of each.**

**Model answer**

- Synchronous: the caller waits for the answer. Example: checking in real time whether a unit is free before offering a lease.
- Asynchronous: the caller sends a message and continues. Example: publishing a 'lease renewed' event that finance, reporting and notification services handle in their own time.
- Synchronous gives immediate answers but couples availability. Asynchronous improves resilience and scale but needs status tracking and handling of duplicates and order.

**What a 10 looks like:** Defines both, gives accurate examples and states trade-offs.

**Common misses:** Calling asynchronous 'faster'. It is more resilient and decoupled, not necessarily quicker for the user.

**Go deeper:** How would you show an asynchronous result to a user who expects instant feedback?

**Your improvement:** (write here)

## Q4 (Application and analysis)

**Three business units each want their own low-code platform. Set out the decision approach and what you would recommend, with the evidence you need.**

**Model answer**

- Clarify the workloads and non-negotiables: data, integration, security, skills and budgets per unit.
- Agree weighted criteria first, then score each platform without brand bias, with sensitivity checks.
- Compare single-platform against multi-platform on cost, skills, integration and risk, including exit costs.
- Run time-boxed proofs of value with agreed measures.
- Likely recommendation: a primary platform for most workloads, a governed exception route for workloads with a clear fit gap, shared standards for identity, data and integration regardless of platform.
- Record the decision and review date in an ADR.

**What a 10 looks like:** Starts with workloads and weights, includes proof of value and exit and gives a defendable position.

**Common misses:** Picking a vendor by popularity or by who shouted loudest.

**Go deeper:** How would you handle a platform acquired through a merger?

**Your improvement:** (write here)

## Q5 (Application and analysis)

**A finance auditor says one person can create a lease and approve its rent change in your platform. Analyse the problem and propose a fix.**

**Model answer**

- This is a segregation of duties failure: the same identity can initiate and approve a financially significant change.
- Check the role model, group memberships and flow approvals to find how the overlap arose (for example a combined role or the creator being an approver).
- Fix: split roles, enforce that the approver cannot be the initiator, require a second approver above a value band (placeholder), log approvals and review role assignments regularly.
- Test the fix with negative test cases and produce audit evidence.
- Add the rule to the SoD matrix and the platform's policy checks.

**What a 10 looks like:** Names the SoD issue, finds causes, fixes with rules and evidence and prevents recurrence.

**Common misses:** Fixing only the one user. The design allowed it.

**Go deeper:** How would you detect SoD conflicts automatically across hundreds of apps?

**Your improvement:** (write here)

## Q6 (Application and analysis)

**The finance system changes a field format and three integrations break overnight. Analyse why it happened and how the architecture should prevent it.**

**Model answer**

- Likely causes: point-to-point integrations, no published contract or versioning, no notification of change, no contract tests and no monitoring.
- Prevention: define contracts per interface and version them, route through a managed integration layer, add automated contract tests in the pipeline and subscribe owners to change notices.
- Add resilience: dead-letter parking, alerts and a runbook so failures are seen and handled quickly.
- Process: a change calendar and a named owner for every interface.
- Record the lessons in a blameless review.

**What a 10 looks like:** Finds root causes in design and process, and proposes contracts, tests, monitoring and ownership.

**Common misses:** Blaming the finance team. The design should tolerate change.

**Go deeper:** How would you phase out an old version of an interface without breaking consumers?

**Your improvement:** (write here)

## Q7 (Synthesis and design)

**Design the target architecture for the lease platform across three countries. State principles, platform strategy, data, integration, security, delivery and operating model, and the first release.**

**Model answer**

- Principles: standard before custom; one source of truth per data item; least privilege; design for failure; measure before optimising.
- Platform: primary low-code platform for most workloads, governed exceptions, proof of value for new workloads.
- Data: lease and property systems remain systems of record; the platform reads in place where possible and keeps only what it needs; a shared model; classification and residency per country.
- Integration: API-led layers and events for lease changes, with contracts, versioning and monitored retries.
- Security: federated identity, role catalogue, SoD for financial changes, audit evidence retained per country rules.
- Delivery: separate environments, pipeline with automated tests and a monthly release train plus emergency route.
- Operating model: federated with a CoE and three solution tiers.
- First release: one country, one portfolio, the common core and the renewal flow, measured against a baseline, then extend by configuration.
- State risks and unknowns.

**What a 10 looks like:** Covers every area coherently, ties it to principles and a thin first release, and names risks.

**Common misses:** A list of technologies with no reasoning.

**Go deeper:** Which decision here is hardest to reverse, and how would you de-risk it?

**Your improvement:** (write here)

## Q8 (Synthesis and design)

**The platform's monthly cost has tripled in a quarter with no matching rise in value. Diagnose and design a response.**

**Model answer**

- Gather data: usage by solution, connector, capacity consumption, premium licences and AI usage.
- Find drivers: unused or duplicate apps, heavy flows, inefficient queries, over-licensing, AI usage without limits.
- Quick wins: retire unused solutions, tune the heaviest flows, right-size licences, add usage caps and alerts.
- Structural: show cost by owner, tie to value measures, require business justification above thresholds and review tiers.
- Communicate: a transparent report and a review cycle; protect the value-making solutions.
- Placeholders only for any figures until measured.

**What a 10 looks like:** Starts with measurement, finds drivers, separates quick wins from structural fixes and links cost to value.

**Common misses:** Cutting licences blindly and breaking valuable solutions.

**Go deeper:** How would you forecast cost for the next four quarters?

**Your improvement:** (write here)

## Q9 (Synthesis and design)

**Design the resilience plan for the renewal process when the low-code platform is unavailable for two days.**

**Model answer**

- Classify the renewal process by criticality and set recovery targets (placeholders), for example how long renewals can wait and how much recent data can be lost.
- Backups and tested restore; clear status page and alerts.
- Business continuity: a manual fallback with a simple form or sheet, a priority list of leases ending soon and a named coordinator.
- Data catch-up: a procedure to re-enter and reconcile data when the platform returns.
- Communications: who tells tenants, agents and the board and when.
- After the outage: blameless review, update the plan and test again.

**What a 10 looks like:** Combines technical recovery with a working fallback, communication and learning.

**Common misses:** Describing only restore of the platform.

**Go deeper:** How would you decide which processes justify the cost of faster recovery?

**Your improvement:** (write here)

## Q10 (Synthesis and design)

**Tell the board what could make your architecture fail in three years, and what you would do now to reduce the risk.**

**Model answer**

- Platform direction changes: pricing, roadmap or an acquisition. Reduce risk with open standards, portable data, ADR-recorded exit plans and a second option kept warm.
- Uncontrolled growth: thousands of unmanaged solutions. Reduce risk with tiers, inventory automation, retirement rules and a funded CoE.
- Skills shortage: knowledge sits with a few people. Reduce risk with training, documentation and a capability ladder.
- AI features outpace controls. Reduce risk with AI use rules, evaluation sets, human review and an off switch.
- Data and regulation shift across countries. Reduce risk with classification, residency design and a compliance watch.
- Measure leading indicators and review the architecture yearly.

**What a 10 looks like:** Names specific risks, gives actions now, and sets review cadence and indicators.

**Common misses:** Naming generic risks with no action.

**Go deeper:** Which of these would you test first with a small exercise?

**Your improvement:** (write here)

## Scoring

Score each answer 1 to 10 on four criteria and average them.

- **Accuracy:** Are the facts and terms right?
- **Design quality:** Is it coherent, with options and trade-offs?
- **Evidence:** Does it name tests, measures or sources?
- **Judgement:** Does it name risks, limits and what it does not know?

| Score | Meaning |
|---|---|
| 90-100 | Advanced secure. You are ready to start Ultimate. |
| 75-89 | Advanced mostly secure. Repeat the sessions behind your weakest questions. |
| 60-74 | Advanced partly secure. Repeat sessions 1 to 6 before moving on. |
| Below 60 | Return to the Essentials sprint and repeat it. |

## If you scored low

| Question | Repeat |
|---|---|
| Q1, Q7 | Sessions 1 and 10 |
| Q2 | Session 3 |
| Q3, Q6 | Session 4 |
| Q4 | Session 2 |
| Q5 | Session 5 |
| Q8 | Session 7 |
| Q9 | Session 9 |
| Q10 | Sessions 8 and 9 |

**Recommended next sprint:** Ultimate sprint: strategic transformation, thought leadership and innovation. Bring your risk and unknowns list from session 10 as the starting agenda.
