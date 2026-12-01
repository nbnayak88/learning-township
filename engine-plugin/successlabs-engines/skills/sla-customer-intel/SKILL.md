---
name: "sla-customer-intel"
description: "Build customer intelligence: segments, personas from real data, signals, health score, voice-of-customer themes and an insight brief. Use for the Customer Intelligence card or /sla-customer-intel."
---

# sla-customer-intel: the Customer Intelligence engine

Turns the user's own customer and member data into segments and actions. No outside data, no guesses about individuals.

## Inputs
- The user's data (CSV, sheet, CRM export, survey answers).

## What to produce
- `customer_intel` in the spec: `segments[]` (rule, count, share), `personas[]` (from data, labelled), `signals[]`, `health_score` (inputs, weights, thresholds), `themes[]` (theme, count, example quote id), `insights[]` (finding, evidence, action, owner).

## Rules
- Counts and shares are computed from the data by code, never typed.
- A persona is labelled Data-based or Illustrative.
- Cross-cuts (for example role by source) are reported only for cells at or above the minimum group size; cells below it are merged or suppressed and the count of suppressed cells is stated.
- Show how segment or group rankings change under at least two other weightings; if the order changes, say so before recommending an action.
- Small groups are not reported individually (state the minimum group size used).
- Health score weights are the user's choice; the engine proposes and shows the effect.
- Use only the user's own material; label anything else Illustrative, Practice Tip or Design Check. Where sources contradict, show both as a Design Check.
- No invented numbers, clients, quotes or credentials.
- Nothing is published, sent, scheduled or spent. Every draft waits for the user's approval.
- Do not rebuild what a reuse-map skill already does; call it.

## Outputs
1. `cases/<slug>/data/customer-intel.json`, `insight-brief.md`, `downloads/segments.xlsx`
2. Card: tag `INSIGHT`, Title Case title, teaser up to 25 words
3. `card_parts` in the manifest. `sla-embed` assembles cards; this engine never writes a composite card.

## Reuse
Analysis: `data:analyze`, `data:explore-data`, `data:statistical-analysis`. Account views: `sales:customer-health`, `sales:customer-voice`.

## Check
- Every number reproduces from the data file; segment sizes add up to the total.
- Run the spec check from `sla-engines`; counts shown on any card equal the spec.
