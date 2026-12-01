---
name: "sla-community"
description: "Design a community: purpose, spaces, roles, onboarding, rituals, calendar, moderation rules and engagement automation plan. Use for the Community card or /sla-community."
---

# sla-community: the Community engine

Designs how a community runs day to day, including the daily engagement routine for groups with low activity.

## Inputs
- Audience, platforms in use (for example WhatsApp groups), size and current activity if known.

## What to produce
- `community` in the spec: `purpose`, `spaces[]` (platform, audience, rule), `roles[]`, `onboarding[]` (step, message, owner), `rituals[]` (cadence, format, owner), `calendar[]` (date, post type, prompt), `moderation[]`, `automation[]` (trigger, action, tool, approval needed), `health_metrics[]`.

## Rules
- Each space has a rule and an owner.
- In the calendar, no post type and no theme repeats on consecutive days.
- Daily posts rotate formats (poll, question, curiosity hook) and are drafts until approved.
- Automation never posts to members' private channels or messages individuals without consent.
- Group rules and platform policies are stated; the engine does not circumvent them.
- Use only the user's own material; label anything else Illustrative, Practice Tip or Design Check. Where sources contradict, show both as a Design Check.
- No invented numbers, clients, quotes or credentials.
- Nothing is published, sent, scheduled or spent. Every draft waits for the user's approval.
- Do not rebuild what a reuse-map skill already does; call it.

## Outputs
1. `cases/<slug>/data/community.json`, `community-playbook.md`, 30-day post calendar CSV
2. Card: tag `COMMUNITY`, Title Case title, teaser up to 25 words
3. `card_parts` in the manifest. `sla-embed` assembles cards; this engine never writes a composite card.

## Reuse
Posts and routines: `social-media-skills:community-management`, `engagement-routine`, `batch-content-plan`. Automation: Pabbly connector.

## Check
- Every ritual has an owner and a cadence; calendar has no more than one post type per slot.
- Run the spec check from `sla-engines`; counts shown on any card equal the spec.
