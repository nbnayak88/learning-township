# Rapid reference card: Essentials

Review in five minutes before a session.

## Essential terms

- **User story:** One need written as role, want, result.
- **Acceptance criteria:** What must be true for a story to be done.
- **Fit to standard:** Check the standard features before customising.
- **Baseline:** Today's measured position, captured before change.
- **Benefit owner:** The named person accountable for a benefit.
- **Configuration:** Changing settings the platform expects.
- **Customisation:** Adding logic or components the platform lacks.
- **Parameter table:** Settings kept in a table, not hard-coded.
- **Reusable component:** A piece built once and used many times.
- **Reconciliation:** Matching counts before and after a load.
- **Idempotency:** Repeating a request gives the same result.
- **Run book:** A short guide to operate and fix the solution.
- **Inventory:** A list of every solution with owner and status.
- **Known unknowns:** Open questions listed honestly.

## Process flow

```
[Business need]
      |
      v
 Discover: stakeholders, stories, ranking
      |
      v
 Fit to standard? --yes--> Configure
      |
      no
      v
 Customise within limits (component / connector / code)
      |
      v
 Value case: baseline, measures, costs
      |
      v
 Build, load data, connect, test
      |
      v
 Adopt: train, support, champions
      |
      v
 Operate: monitor, run book, inventory, review
      |
      v
 Measure against baseline --> improve or retire
```

## Decision matrix

| Need | Use | Note |
|---|---|---|
| The need matches a standard feature | Configure | Cheapest and easiest to keep |
| Differences only in values or limits | Parameter table | Avoid copies of the app |
| A repeated piece of screen or logic | Reusable component | Edit once, update everywhere |
| A special screen or algorithm the platform lacks | Customise or extend with code | Needs a professional developer and a clear boundary |
| Another system must send or receive data | Custom connector or integration | Plan errors, limits and owners |
| Complex scale, multi-country or deep integration | Escalate to Advanced | Architecture, not an Essentials task |

## Common pitfalls

- Starting to build before the need is a testable requirement.
- Claiming benefits without a baseline.
- Copying one app per team instead of using parameters.
- Customising where a standard feature already fits.
- Loading data once without a rehearsal or reconciliation.
- Integrations with no plan for failures, limits or duplicates.
- Treating adoption as a launch email.
- No run book, owner or retirement date.
- Using AI on data it should not see.

## Quick reference

| Area | Standard | Best practice |
|---|---|---|
| Requirements | Stories with acceptance criteria | Rank with MoSCoW; mark fit or gap |
| Value | Baseline, measures, owner | Placeholders marked clearly |
| Design | Common core plus variants | Settings in a parameter table |
| Customisation | Components, themes, code extension | Respect the extension boundary |
| Data | Profile, cleanse, rehearse | Reconcile; name owners |
| Integration | Custom connector, mapping | Plan errors and limits |
| Adoption | Impact, training, champions | Support route and response times |
| Operations | Run book, alerts, restore test | Service levels in plain words |
| Governance | Maker guide, inventory, risks | Owner and review date for every item |
