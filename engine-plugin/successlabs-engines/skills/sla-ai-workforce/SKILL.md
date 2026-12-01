---
name: "sla-ai-workforce"
description: "Build an AI workforce plan: agent roster, roles, autonomy levels, supervision, handoffs, runbooks and KPIs, from the skill library. Use for the AI Workforce card or /sla-ai-workforce."
---

# sla-ai-workforce: the AI Workforce engine

Treats the skills from `sla-skill-foundry` as a team: who does what, who supervises, and how work moves between agents and people.

## Inputs
- `skills[]` and `usecases[]` from the spec.

## What to produce
- `ai_workforce` in the spec: `roster[]` (agent, skill id, role, autonomy), `supervision[]` (agent, human owner, review cadence), `handoffs[]` (from, to, trigger, payload), `runbooks[]` (incident, action, owner), `kpis[]`, `capacity` (volume assumptions, labelled).

## Rules
- Every agent maps to a skill id; every skill used has a human supervisor.
- Handoffs name the payload fields only where the source gives them. A trigger that is a human event is listed as person-to-agent, and its payload is Not provided; agent-to-agent handoffs are not invented.
- Report how many agents each supervisor holds. Flag any supervisor holding more than the limit the user sets (propose 3 as Illustrative).
- Runbooks include a stop switch and who may use it.
- Volumes are the user's or marked Illustrative.
- Use only the user's own material; label anything else Illustrative, Practice Tip or Design Check. Where sources contradict, show both as a Design Check.
- No invented numbers, clients, quotes or credentials.
- Nothing is published, sent, scheduled or spent. Every draft waits for the user's approval.
- Do not rebuild what a reuse-map skill already does; call it.

## Outputs
1. `cases/<slug>/data/ai-workforce.json`, `workforce-plan.md`, `downloads/roster.xlsx`
2. Card: tag `WORKFORCE`, Title Case title, teaser up to 25 words
3. `card_parts` in the manifest. `sla-embed` assembles cards; this engine never writes a composite card.

## Reuse
Agent skills: `sla-skill-foundry`. Capacity: `operations:capacity-plan`. Risks: `operations:risk-assessment`.

## Check
- No agent without a skill id and a human supervisor.
- Run the spec check from `sla-engines`; counts shown on any card equal the spec.
