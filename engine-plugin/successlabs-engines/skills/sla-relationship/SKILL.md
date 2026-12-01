---
name: "sla-relationship"
description: "Build the relationship layer for a community: member segments, touchpoints, follow-up cadences, handoffs and a contact record template. Use for the Relationship card or /sla-relationship."
---

# sla-relationship: the Relationship engine

Turns community activity into follow-ups that a person can actually keep. Needs `community` first.

## Inputs
- `community` section of the spec. The CRM or sheet the user already uses.

## What to produce
- `relationship` in the spec: `segments[]` (rule, size if known), `touchpoints[]` (trigger, message draft, owner, within days), `cadences[]`, `handoffs[]` (when a member moves to sales or support), `record_fields[]`, `dormant_plan`.

## Rules
- Every touchpoint has a trigger, an owner and a time limit.
- Segment thresholds (for example replies per period) are proposals marked Illustrative until the user sets them.
- Only fields with a stated use are stored; sensitive categories are not recorded.
- Messages are drafts; nothing is sent without approval.
- Use only the user's own material; label anything else Illustrative, Practice Tip or Design Check. Where sources contradict, show both as a Design Check.
- No invented numbers, clients, quotes or credentials.
- Nothing is published, sent, scheduled or spent. Every draft waits for the user's approval.
- Do not rebuild what a reuse-map skill already does; call it.

## Outputs
1. `cases/<slug>/data/relationship.json`, `relationship-playbook.md`
2. Card: tag `RELATIONSHIP`, Title Case title, teaser up to 25 words
3. `card_parts` in the manifest. `sla-embed` assembles cards; this engine never writes a composite card.

## Reuse
CRM hygiene: `sales:crm-hygiene-check`, `small-business:crm-autopilot`. Reactivation: `small-business:reactivate`.

## Check
- No touchpoint without owner and time limit; every segment has a rule.
- Run the spec check from `sla-engines`; counts shown on any card equal the spec.
