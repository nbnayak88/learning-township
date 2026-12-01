---
name: "sla-ai-integration"
description: "Plan where and how AI fits a site or product: use cases, tool and model choices, data boundaries, human checks and an evaluation plan. Use for the AI Integration card or /sla-ai-integration."
---

# sla-ai-integration: the AI Integration engine

For sites and products that are not case packs, decides what AI does, what it never does and how that is checked.

## Inputs
- The site or product, its users and the data it holds.

## What to produce
- `ai_integration` in the spec: `use_cases[]` (id, user job, autonomy L1/L2/L3, data used, human check), `boundaries[]`, `tools[]` (purpose, options, chosen by the user), `eval[]` (test set, metric, pass bar), `risks[]` (risk, control, owner).

## Rules
- Autonomy levels follow the case use-case scale: L1 Assist, L2 Recommend, L3 Act with approval; no L4.
- Every use case has a named human check and prohibited actions.
- Tools are options with trade-offs; the user chooses. No vendor claims without a source.
- Nothing is described as tested unless it was.
- Use only the user's own material; label anything else Illustrative, Practice Tip or Design Check. Where sources contradict, show both as a Design Check.
- No invented numbers, clients, quotes or credentials.
- Nothing is published, sent, scheduled or spent. Every draft waits for the user's approval.
- Do not rebuild what a reuse-map skill already does; call it.

## Outputs
1. `cases/<slug>/data/ai-integration.json`, `ai-integration.md`
2. Card: tag `AI`, Title Case title, teaser up to 25 words
3. `card_parts` in the manifest. `sla-embed` assembles cards; this engine never writes a composite card.

## Reuse
Same structure as `sla-case-usecases` for the use-case rows; architecture detail: `engineering:system-design`. Security: `design-access-governance`.

## Check
- Each use case has owner, human check and prohibited actions.
- Run the spec check from `sla-engines`; counts shown on any card equal the spec.
