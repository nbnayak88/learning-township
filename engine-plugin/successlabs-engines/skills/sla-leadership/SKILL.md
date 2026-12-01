---
name: "sla-leadership"
description: "Build the leadership layer: charter, decision rights, operating rhythm, OKRs and scorecard for a community or business. Use for the Leadership card or /sla-leadership."
---

# sla-leadership: the Leadership engine

Defines how the organisation is led: who decides what, when the team meets and how progress is judged.

## Inputs
- Mission, roles and goals the user states.

## What to produce
- `leadership` in the spec: `charter` (purpose, scope, principles), `decision_rights[]` (decision, decides, consulted, informed), `rhythm[]` (meeting, cadence, inputs, outputs), `okrs[]` (objective, key results with measures), `scorecard[]` (metric, owner, source, cadence).

## Rules
- Key results are measurable and owned; no vanity targets.
- Decision rights have one decider each.
- Mission wording is the user's own.
- Use only the user's own material; label anything else Illustrative, Practice Tip or Design Check. Where sources contradict, show both as a Design Check.
- No invented numbers, clients, quotes or credentials.
- Nothing is published, sent, scheduled or spent. Every draft waits for the user's approval.
- Do not rebuild what a reuse-map skill already does; call it.

## Outputs
1. `cases/<slug>/data/leadership.json`, `leadership-charter.md`
2. Card: tag `LEAD`, Title Case title, teaser up to 25 words
3. `card_parts` in the manifest. `sla-embed` assembles cards; this engine never writes a composite card.

## Reuse
Strategy support: `superme:choose-what-to-build`, `superme:evaluate-metrics`. Status: `operations:status-report`.

## Check
- Every key result has a measure and an owner; every decision has one decider.
- Run the spec check from `sla-engines`; counts shown on any card equal the spec.
