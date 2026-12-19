# Sprint mastery quiz with model answers

Ten progressively harder questions. Each has a model answer, what a 10 looks like, common misses and a prompt to go deeper. Use the improve space to add what the model leaves out.

## Q1 (Recall and comprehension)

**Why do platforms separate development, test and production environments, and what goes wrong if you build straight in production?**

**Model answer**

- Each environment is a fenced space with its own data, users and settings.
- Development is for building and experimenting; test is for checking with realistic data and business users; production is what real people rely on.
- Building directly in production risks breaking live work, exposing half-finished changes, losing data and having no clean way to roll back.
- Moving a packaged solution between environments gives a repeatable, reviewable release.

**What a 10 looks like:** Names all three roles, gives one concrete risk of building in production, and mentions moving by package.

**Common misses:** Describing environments as only 'copies'. Forgetting that data and permissions differ between environments.

**Go deeper:** Think about what a safe environment strategy looks like when five makers work at once. That is an Essentials question.

**Your improvement:** (write here)

## Q2 (Recall and comprehension)

**In the Lease Renewal Tracker, what is a lookup, why is Lease Status a choice field, and what does a calculated field add?**

**Model answer**

- A lookup is a field on a Lease that points to a Unit record, so one unit can have many leases without retyping unit details.
- Lease Status is a choice because a fixed list prevents spelling variants and lets views and flows filter reliably.
- A calculated field, such as Days To End, is worked out from Lease End, so staff never maintain it by hand and flows can use it as a trigger.

**What a 10 looks like:** Ties each answer to a concrete benefit: consistency, filtering, automation.

**Common misses:** Defining the terms without saying why they matter.

**Go deeper:** When would a calculated field be too slow or too rigid? Look for limits in your platform's documentation.

**Your improvement:** (write here)

## Q3 (Recall and comprehension)

**Explain trigger, condition and action using the lease renewal flow, and say how an approval step differs from an automatic step.**

**Model answer**

- Trigger: Days To End reaches 60. Condition: Status is Active and no renewal is already in progress. Action: send an approval request to the property manager.
- An automatic step runs straight through. An approval step pauses the flow until a named person or group responds, and the flow continues only on their decision.
- A good flow also records the outcome and tells the right person.

**What a 10 looks like:** Applies all three terms to the scenario and explains the pause and the decision.

**Common misses:** Treating approval as a notification. Forgetting that a flow can wait for days.

**Go deeper:** What should happen if nobody approves within seven days? Explore escalation options.

**Your improvement:** (write here)

## Q4 (Application and analysis)

**Describe, in words, a three-table data model for the tracker. Name each table's key fields and the relationship between tables.**

**Model answer**

- Property: Name, Address, Region, Portfolio Owner.
- Unit: Unit Code, Floor, Area, Property (lookup).
- Lease: Lease ID, Unit (lookup), Tenant Name, Start, End, Rent Amount, Status (choice), Has Break Clause, Days To End (calculated).
- One Property has many Units. One Unit has many Leases over time, but at most one Active lease at a time.
- Fictional example fields only; real rent and tenant data must be protected.

**What a 10 looks like:** Clear keys, correct one-to-many relationships, sensible types, and a note on sensitive fields.

**Common misses:** Putting tenant and rent details on the Unit table, which breaks when a unit changes tenant.

**Go deeper:** What would you add for multiple currencies or for properties in different countries?

**Your improvement:** (write here)

## Q5 (Application and analysis)

**The renewal flow worked for a month, then silently stopped one night. Using run history and connection ownership, how would you diagnose it?**

**Model answer**

- Open run history and look at the last failed run: which step failed and what the error says.
- Check whether the connection the step uses belongs to a person whose password changed, who left, or whose licence changed.
- Check whether the connector hit a limit, or the target service changed.
- Fix: re-authenticate or move the flow to a service account, retest, and add a failure notification so it never fails silently again.
- Record the cause in the change log.

**What a 10 looks like:** Starts with run history, names connection ownership as the usual cause, and ends with prevention.

**Common misses:** Rebuilding the flow before reading the error. Not asking who owns the connection.

**Go deeper:** How would you monitor many flows at once instead of finding failures by accident?

**Your improvement:** (write here)

## Q6 (Application and analysis)

**A team wants a viewing scheduler. List the factors you would use to decide between building it on a low-code platform, buying a product, or asking for custom development.**

**Model answer**

- How standard is the need? Common needs often fit a bought product.
- How much unique business logic or branding is required?
- Who will maintain it and how fast must it change?
- Integration needs and data sensitivity.
- Cost over time: licences, build, support, limits.
- Skills available and time to first value.
- At Foundation, you list and explain these factors. A formal evaluation of platforms is an Essentials or Advanced task.

**What a 10 looks like:** Gives at least five factors, links them to the scenario, and states the Foundation boundary.

**Common misses:** Answering 'low-code is always cheaper'. Ignoring maintenance and support.

**Go deeper:** Try scoring the three options against your factors with fictional numbers.

**Your improvement:** (write here)

## Q7 (Synthesis and design)

**Walk the lease renewal from the first trigger to the final dashboard update. Include one exception path and say who does what.**

**Model answer**

- Trigger: Days To End hits 60. Flow checks Status and whether a renewal is already open.
- Flow asks the property manager to approve a renewal offer. The leasing agent is notified.
- Approved: Status becomes Renewal Offered, the dashboard tile moves, finance is notified. Rejected: Status becomes Not Renewing and the agent is told why.
- Exception: the approver does not respond in seven days, so the flow reminds them and then escalates to their manager.
- Exception: a step fails, so a failure notification goes to the solution owner and the run history keeps the details.
- Every step has an owner, and every change is visible on the dashboard.

**What a 10 looks like:** Complete path, a named owner for every step, at least one real exception, and a visible outcome.

**Common misses:** Happy path only. Not naming who owns each step.

**Go deeper:** What would you change if the portfolio doubled? Note it for Essentials.

**Your improvement:** (write here)

## Q8 (Synthesis and design)

**Leasing agents must see only their own portfolio and no rent amounts, finance must see everything read-only, and administrators manage the app. Describe the roles and sharing you would configure.**

**Model answer**

- Leasing Agent role: read and edit leases owned by their team; rent amount column hidden.
- Finance Reviewer role: read all leases including rent; no edit or delete.
- App Administrator role: manage configuration, no routine access to lease content.
- Share the app with three groups, not individuals.
- Apply least privilege and test each role by signing in as a test user.
- Turn on audit logging for changes to Lease End and Status.
- Document the role matrix and review it each quarter.

**What a 10 looks like:** Matches each need to a role setting, uses groups, tests with real roles, and mentions audit.

**Common misses:** Hiding fields only in the app screen while the data stays readable through other routes.

**Go deeper:** How would you handle a leasing agent who covers two portfolios during a holiday?

**Your improvement:** (write here)

## Q9 (Synthesis and design)

**You have changed the tracker and must release it. Describe the test evidence you need, the move from development to production, and how you would roll back.**

**Model answer**

- Test plan with unit, integration and user acceptance cases, with expected and actual results recorded.
- Business users sign off in the test environment with realistic fictional data.
- Export the solution from development, import to test, then to production as a managed package with a new version number.
- Release checklist: backups, connection references set, environment variables set, owners informed, support route ready.
- Rollback: keep the previous version available and re-import it if monitoring shows serious failures. Communicate to users.
- Update the change log.

**What a 10 looks like:** Includes evidence, sign-off, package move, checklist and a real rollback.

**Common misses:** Testing only in development. Forgetting to set connection references and environment variables in the new environment.

**Go deeper:** How would you automate this release so it is repeatable? That is for later levels.

**Your improvement:** (write here)

## Q10 (Synthesis and design)

**Design an AI summary feature for tenant emails inside the tracker. State its data, limits, human review and how you would judge whether it is good enough to roll out.**

**Model answer**

- Purpose: summarise the email thread and propose a reply for the leasing agent. It never sends on its own.
- Data: only the thread and the lease record the agent already has access to; nothing from other portfolios.
- Instructions: stay factual, quote dates and amounts exactly, say when unsure, never promise terms.
- Human review: the agent edits and sends; every sent message is the agent's.
- Evaluation: a fixed set of 30 fictional threads with known good summaries; measure accuracy, tone and unsafe cases before rollout.
- Monitor after rollout, check usage limits, collect agent feedback, and keep an off switch.
- State known limits and what it must not be used for.

**What a 10 looks like:** Clear purpose, limited data, written guardrails, human review, a measurable evaluation and a stop switch.

**Common misses:** Treating the AI as a decision-maker. Having no way to measure quality.

**Go deeper:** What cost, privacy and legal questions would you raise before scaling? List them for Essentials.

**Your improvement:** (write here)

## Scoring

Score each answer 1 to 10 on four criteria and average them.

- **Accuracy:** Are the facts and terms right?
- **Application:** Is it tied to the lease scenario?
- **Completeness:** Does it cover the exceptions and owners?
- **Judgement:** Does it name limits and risks?

| Score | Meaning |
|---|---|
| 90-100 | Foundation secure. You are ready for Essentials. |
| 75-89 | Foundation mostly secure. Repeat the sessions behind your weakest questions. |
| 60-74 | Foundation partly secure. Repeat sessions 1 to 6 before moving on. |
| Below 60 | Return to Level 1 vocabulary and repeat the sprint. |

## If you scored low

| Question | Repeat |
|---|---|
| Q1, Q2 | Sessions 1 and 2 |
| Q3, Q7 | Session 5 |
| Q4 | Sessions 2 and 3 |
| Q5 | Sessions 5 and 6 |
| Q6 | Session 10 and the Level 1 landscape |
| Q8 | Session 7 |
| Q9 | Session 8 |
| Q10 | Session 9 |

**Recommended next sprint:** Essentials sprint: applied scenarios, customisation and business alignment. Bring your known-limits list from session 10 as the starting agenda.
