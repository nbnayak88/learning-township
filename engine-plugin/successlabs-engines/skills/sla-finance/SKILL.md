---
name: "sla-finance"
description: "Build financial planning and intelligence: budget, forecast, unit economics, scenarios and a KPI view, with live formulas. Use for the Finance card or /sla-finance."
---

# sla-finance: the Finance engine (financial planning and financial intelligence)

Structures the money side of a plan from the user's own figures. It is not financial advice.

## Inputs
- Revenue and cost figures the user supplies; `revenue` section if built.

## What to produce
- `finance` in the spec: `budget[]` (line, owner, amount, period), `forecast[]` (driver, formula, assumption), `unit_economics` (inputs, outputs), `scenarios[]` (name, changed drivers), `kpis[]` (name, definition, source, cadence).

## Rules
- Every number is the user's or marked Assumption with an owner.
- Formulas are live in the workbook; no pasted totals.
- Scenarios change drivers, not outputs.
- Every input is used by at least one formula; delete unused inputs. Divisions are guarded with a plain message (for example price not above cost per sale). While inputs are empty, results show 'Fill inputs', never 0. Test once with sample inputs in a scratch copy and deliver with inputs blank.
- States once that this is planning support, not financial advice.
- Use only the user's own material; label anything else Illustrative, Practice Tip or Design Check. Where sources contradict, show both as a Design Check.
- No invented numbers, clients, quotes or credentials.
- Nothing is published, sent, scheduled or spent. Every draft waits for the user's approval.
- Do not rebuild what a reuse-map skill already does; call it.

## Outputs
1. `cases/<slug>/data/finance.json`, `downloads/finance-model.xlsx` (via `xlsx`, recalculated)
2. Card: tag `FINANCE`, Title Case title, teaser up to 25 words
3. `card_parts` in the manifest. `sla-embed` assembles cards; this engine never writes a composite card.

## Reuse
Variance and close views: `finance:variance-analysis`, `finance:financial-statements`. Pricing inputs: `sla-revenue`.

## Check
- Workbook recalculates with no errors; every driver traces to an input.
- Run the spec check from `sla-engines`; counts shown on any card equal the spec.
