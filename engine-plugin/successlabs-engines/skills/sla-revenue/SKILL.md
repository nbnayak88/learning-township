---
name: "sla-revenue"
description: "Build the revenue model: offer ladder, pricing and packaging, revenue streams, and an optimization backlog of tests and levers. Use for the Revenue card or /sla-revenue."
---

# sla-revenue: the Revenue engine (revenue and revenue optimization)

Describes how the work earns money and how to improve it. Prices and volumes are the user's; the engine structures and tests them.

## Inputs
- Offers, prices and membership levels the user states. Sales results, if any.

## What to produce
- `revenue` in the spec: `offers[]` (name, audience, price, what is included, label), `ladder` (order and upgrade path), `streams[]`, `assumptions[]` (each with owner and how to validate), `optimization[]` (lever, hypothesis, test, metric, expected direction, status).

## Rules
- No price, volume or growth figure that the user did not give. Anything else is an assumption marked Illustrative.
- While any input is empty, model results show 'Fill inputs', never 0. Test the workbook once with sample inputs in a scratch copy, then deliver it with the inputs blank.
- Optimization items are tests with a metric and a stop rule, not predictions.
- Promotion of membership tiers appears only on launch, community and BizOS sites, never on case or course pages.
- Use only the user's own material; label anything else Illustrative, Practice Tip or Design Check. Where sources contradict, show both as a Design Check.
- No invented numbers, clients, quotes or credentials.
- Nothing is published, sent, scheduled or spent. Every draft waits for the user's approval.
- Do not rebuild what a reuse-map skill already does; call it.

## Outputs
1. `cases/<slug>/data/revenue.json`, `downloads/revenue-model.xlsx` (via `xlsx`, formulas live)
2. Card: tag `REVENUE`, Title Case title, teaser up to 25 words
3. `card_parts` in the manifest. `sla-embed` assembles cards; this engine never writes a composite card.

## Reuse
Pricing questions: `superme:set-pricing`. Pipeline and forecast: `sales:forecast`. Financial detail: `sla-finance`.

## Check
- Totals recalculate; every assumption has an owner; no unsourced figure.
- Run the spec check from `sla-engines`; counts shown on any card equal the spec.
