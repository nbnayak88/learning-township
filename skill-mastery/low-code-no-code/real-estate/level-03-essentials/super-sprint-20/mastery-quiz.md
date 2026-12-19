# Sprint mastery quiz with model answers

Ten progressively harder questions. Each has a model answer, what a 10 looks like, common misses and a prompt to go deeper. Use the improve space to add what the model leaves out.

## Q1 (Recall and comprehension)

**What is the difference between configuration and customisation, and why does the difference matter for the long-term cost of a solution?**

**Model answer**

- Configuration changes settings the platform expects, such as a parameter, a view or a role. Customisation adds logic, components or code the platform does not provide.
- Configuration is usually supported by upgrades and understood by many people. Customisation adds things that someone must maintain, test and rework when the platform changes.
- So the sensible order is: check fit to standard, then configure, and only then customise where the value justifies the upkeep.

**What a 10 looks like:** Defines both, links customisation to maintenance and upgrade effort, and gives the order of choices.

**Common misses:** Describing customisation as 'bad'. It is useful when the value justifies the upkeep.

**Go deeper:** How would you decide whether a customisation is worth its upkeep? Try a simple cost and benefit table.

**Your improvement:** (write here)

## Q2 (Recall and comprehension)

**Why is a baseline captured before the build, and what makes a good benefit measure?**

**Model answer**

- Without a baseline you cannot show improvement, only describe the situation afterwards.
- A good measure is specific, measurable with data you already can collect, tied to a business outcome and has an owner and a review date.
- Example: share of leases whose renewal action was started 60 days or more before the end date, measured today by a manual sample. Any figure is a placeholder until measured.

**What a 10 looks like:** Explains the evidence problem, gives measure qualities and a lease example with no invented numbers.

**Common misses:** Choosing measures like 'user satisfaction' with no way to collect them.

**Go deeper:** How would you measure benefits that are hard to count, such as fewer missed renewals?

**Your improvement:** (write here)

## Q3 (Recall and comprehension)

**Describe a parameter table and give two examples from the three-portfolio tracker.**

**Model answer**

- A parameter table holds settings that rules and screens read, so differences between business units live in data, not in code or copied apps.
- Example 1: required notice period in days per portfolio, read by the renewal flow.
- Example 2: approval level and approver group per portfolio and lease value band.
- Benefit: a property team can change a setting without a developer, and one app serves all portfolios.

**What a 10 looks like:** Defines it, gives two accurate examples and says who can change them.

**Common misses:** Forgetting to say who owns the table and how changes are reviewed.

**Go deeper:** What controls should surround who can edit the parameter table?

**Your improvement:** (write here)

## Q4 (Application and analysis)

**A stakeholder asks for 'a dashboard like the one in our other system'. Show how you turn this into requirements and decide whether to configure or customise.**

**Model answer**

- Ask what decision the dashboard supports, who uses it, how often and with what data.
- Write stories with acceptance criteria, for example: As a portfolio manager, I want to see leases ending in 30, 60 and 90 days by portfolio so that I can plan renewals.
- Check the platform's standard charts and views against each story and mark Fit or Gap.
- Configure where it fits. Use a reusable component only for repeated gaps. Customise only where the value justifies upkeep.
- Record the decisions and who accepted them.

**What a 10 looks like:** Moves from a request to a decision-focused story, uses fit to standard and records decisions.

**Common misses:** Copying the other system's layout without checking the need.

**Go deeper:** How would you handle a stakeholder who insists on an exact copy?

**Your improvement:** (write here)

## Q5 (Application and analysis)

**You load 5,000 leases from a spreadsheet and the counts do not match. Describe how you find and fix the problem and how you stop it happening again.**

**Model answer**

- Reconcile counts by key fields: total rows in, rows loaded, rows rejected, rows duplicated.
- Profile the source for blanks, duplicates and format problems; read the platform's rejection log.
- Write cleansing rules for each problem class and rerun a rehearsal on a copy.
- Agree who owns each decision, for example which duplicate wins.
- Prevent recurrence with validation at entry, a cleansing checklist and a reconciliation step in every load.

**What a 10 looks like:** Uses reconciliation, root causes, rules and prevention, with named owners.

**Common misses:** Fixing rows by hand in production.

**Go deeper:** How would you handle a record that exists in two source systems with different values?

**Your improvement:** (write here)

## Q6 (Application and analysis)

**The renewal tracker must read lease data from another system through an API. What do you need to know, and what could go wrong?**

**Model answer**

- Know the API's endpoints, data fields, sign-in method, rate limits, availability and who owns it.
- Create a field mapping and decide which system is the source of truth for each field.
- Risks: sign-in expiry, rate limits, system downtime, duplicate records, data changes at the source, unclear ownership.
- Plan: retries with limits, a parking list for items that keep failing, idempotent requests, alerts and an owner who responds.
- Test with fictional data and a deliberate outage.

**What a 10 looks like:** Covers API facts, mapping, ownership, specific risks and a response plan.

**Common misses:** Assuming the happy path.

**Go deeper:** Which fields should never be copied between systems for privacy reasons?

**Your improvement:** (write here)

## Q7 (Synthesis and design)

**Design the rollout for the tracker across three portfolios. Include requirements, value, data, integration, adoption, operations and governance, and say what you would deliver first.**

**Model answer**

- First: a thin slice for one portfolio with the common core, parameter table, data load and the renewal flow, so value shows early.
- Requirements: ranked stories with acceptance criteria. Value: baseline and three measures with owners.
- Data: profile, cleanse, rehearse, reconcile. Integration: a mapping sheet and a failure plan.
- Adoption: impact table, training, champions, a support route. Operations: run book, alerts, restore test.
- Governance: owner, inventory entry, risk register, AI rules and a review date.
- Then add the second and third portfolios by changing parameters, not copying the app. Measure against the baseline after each.
- State the known unknowns.

**What a 10 looks like:** Starts with a thin slice, covers every discipline, uses parameters and names unknowns.

**Common misses:** Big-bang rollout.

**Go deeper:** What would you change if portfolios were in different countries?

**Your improvement:** (write here)

## Q8 (Synthesis and design)

**A maker has built a popular app that now handles tenant personal data with no owner and no documentation. Describe how you would bring it under control without punishing the maker.**

**Model answer**

- Add it to the inventory and find an owner, ideally the maker with a sponsor.
- Assess the risk: what data, who has access, what flows run, what happens if the maker leaves.
- Agree a short remediation plan: document, restrict access, move to a shared connection, add monitoring and a review date.
- Recognise the maker's initiative and offer help and templates so future work starts compliant.
- Update the maker guide so the next maker knows the rules.

**What a 10 looks like:** Combines risk control, an owner, a plan and respect for the maker.

**Common misses:** Shutting the app down first. Ignoring the privacy exposure.

**Go deeper:** What signals would help you find such apps early?

**Your improvement:** (write here)

## Q9 (Synthesis and design)

**Build a short business case for the tracker without inventing figures. State the options, measures, costs, risks and your recommendation.**

**Model answer**

- Options: continue with spreadsheets, buy a lease-management product, build on the low-code platform.
- Measures with baselines to be captured: renewals started on time, time spent per renewal, number of missed notices, user adoption.
- Costs: licences, build, integration, training, support and usage fees, shown as placeholders to be confirmed.
- Risks: data quality, adoption, platform limits, dependency on one vendor.
- Recommendation: pilot the build on one portfolio with success criteria and a stop-or-scale review, because it gives evidence before a larger commitment.
- State clearly that figures are placeholders until measured.

**What a 10 looks like:** Compares options, defines measures and costs without invented numbers, and recommends a pilot with exit criteria.

**Common misses:** Presenting unmeasured numbers as fact.

**Go deeper:** How would you present uncertainty to a sponsor who wants one number?

**Your improvement:** (write here)

## Q10 (Synthesis and design)

**Tell a sponsor what you are not yet ready to do, and what you would need to learn for Advanced work on this platform.**

**Model answer**

- I have not designed the architecture for several countries, shared data, security zones or high volumes.
- I have not optimised cost and performance at scale or built a governance model for hundreds of makers.
- I have not compared platforms formally against a business strategy or negotiated licensing.
- To get there I need architecture patterns, integration design, capacity and cost modelling, governance design and experience from at least one larger programme.
- Meanwhile I can deliver pilots well, measure results and say where I need senior review.

**What a 10 looks like:** Honest, specific and linked to a learning plan.

**Common misses:** Overclaiming readiness or being vague about gaps.

**Go deeper:** Which two gaps would you close first, and how will you prove it?

**Your improvement:** (write here)

## Scoring

Score each answer 1 to 10 on four criteria and average them.

- **Accuracy:** Are the facts and terms right?
- **Application:** Is it tied to the three-portfolio scenario?
- **Business alignment:** Does it name stakeholders, value and evidence?
- **Judgement:** Does it name limits, risks and trade-offs?

| Score | Meaning |
|---|---|
| 90-100 | Essentials secure. You are ready to start Advanced. |
| 75-89 | Essentials mostly secure. Repeat the sessions behind your weakest questions. |
| 60-74 | Essentials partly secure. Repeat sessions 1 to 6 before moving on. |
| Below 60 | Return to the Foundation sprint and repeat it. |

## If you scored low

| Question | Repeat |
|---|---|
| Q1, Q3 | Session 3 |
| Q2, Q9 | Session 2 |
| Q4 | Sessions 1 and 4 |
| Q5 | Session 5 |
| Q6 | Session 6 |
| Q7 | Sessions 3 to 10 |
| Q8 | Session 9 |
| Q10 | Session 10 |

**Recommended next sprint:** Advanced sprint: architecture design, complex problem-solving and optimisation. Bring your known-unknowns list from session 10 as the starting agenda.
