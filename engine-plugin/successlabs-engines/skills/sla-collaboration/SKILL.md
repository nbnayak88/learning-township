---
name: "sla-collaboration"
description: "Build a collaboration model: contribution guide, working groups, review flow, decision log and shared workspace map. Use for the Collaboration card or /sla-collaboration."
---

# sla-collaboration: the Collaboration engine

Sets how several people contribute to the same work without confusion. Builds on the user's existing contribution guide if there is one.

## Inputs
- The existing contribution guide, repo structure or workspace, if any; the people or groups involved.

## What to produce
- `collaboration` in the spec: `groups[]` (purpose, members, cadence), `contribution_flow[]` (step, owner, tool), `review_rules[]`, `decision_log` (fields), `workspace_map[]`, `raci[]`.

## Rules
- Keep the user's existing guide wording; add, do not rewrite.
- Each step has one owner.
- Review rules state what blocks a merge or publish.
- Use only the user's own material; label anything else Illustrative, Practice Tip or Design Check. Where sources contradict, show both as a Design Check.
- No invented numbers, clients, quotes or credentials.
- Nothing is published, sent, scheduled or spent. Every draft waits for the user's approval.
- Do not rebuild what a reuse-map skill already does; call it.

## Outputs
1. `cases/<slug>/data/collaboration.json`, `CONTRIBUTING.md` draft, `raci.csv`
2. Card: tag `COLLABORATION`, Title Case title, teaser up to 25 words
3. `card_parts` in the manifest. `sla-embed` assembles cards; this engine never writes a composite card.

## Reuse
Process docs: `operations:process-doc`. Status: `operations:status-report`.

## Check
- Every step has exactly one owner; RACI has one accountable per row.
- Run the spec check from `sla-engines`; counts shown on any card equal the spec.
