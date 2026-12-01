---
name: "sla-conversion"
description: "Build the conversion path: lead magnet, landing page copy, CTA and form design, nurture sequence and funnel metrics. Use for the Conversion card or /sla-conversion."
---

# sla-conversion: the Conversion engine

Designs the path from a visitor to a registered lead to a buyer or member. It plans and drafts; it does not send.

## Inputs
- The offer, audience and the one action the page should drive.
- The tools the user already uses for forms and email.

## What to produce
- `conversion` in the spec: `funnel[]` (stage, entry, exit, metric), `lead_magnet`, `landing` (headline, sub, proof ids, CTA), `forms[]` (fields, why each field), `nurture[]` (day, channel, message, goal), `metrics[]` (name, definition, source).

## Rules
- One primary action per page.
- Each form field has a stated use; fields without one are removed.
- Consent and unsubscribe are part of every capture and sequence.
- Metrics are defined before targets; targets are the user's.
- Use only the user's own material; label anything else Illustrative, Practice Tip or Design Check. Where sources contradict, show both as a Design Check.
- No invented numbers, clients, quotes or credentials.
- Nothing is published, sent, scheduled or spent. Every draft waits for the user's approval.
- Do not rebuild what a reuse-map skill already does; call it.

## Outputs
1. `cases/<slug>/data/conversion.json`, `conversion.md`
2. Card: tag `CONVERSION`, Title Case title, teaser up to 25 words
3. `card_parts` in the manifest. `sla-embed` assembles cards; this engine never writes a composite card.

## Reuse
Sequences: `sales-autopilot:multichannel-sequence-builder` and `marketing:email-sequence`. Lead magnets and funnels: `social-media-skills:lead-magnets-and-funnels`. Funnel QA: `supermetrics-marketing:funnel-audit`.

## Check
- Every funnel stage has a metric; every form field has a use; consent present.
- Run the spec check from `sla-engines`; counts shown on any card equal the spec.
