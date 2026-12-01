---
name: "sla-webinar"
description: "Build a webinar kit: title and promise, registration page copy, run-of-show, slide outline, chat prompts, follow-up emails and replay page. Use for the Webinar card or /sla-webinar."
---

# sla-webinar: the Webinar engine

Plans and writes one webinar end to end so it can be run and followed up. If the user has their own webinar format (for example a series formula), that format wins.

## Inputs
- Topic, audience, date and length. The user's webinar format if they have one; otherwise the default below, labelled Illustrative.

## What to produce
- `webinar` in the spec: `promise`, `registration` (headline, bullets, form fields, consent line), `run_of_show[]` (minute, segment, owner, slide), `slide_outline[]`, `chat_prompts[]`, `sequence[]` (invite, reminder, replay, follow-up) and `replay_page`.

## Rules
- If the user's own webinar format is not supplied, ask for it, build the default run-of-show labelled Illustrative, and list date, time, platform and the format as open questions in the kit.
- Run-of-show minutes add up to the stated length.
- Registration collects only fields the follow-up needs, with a consent line.
- Every claim in copy traces to the source or `authority`.
- Emails are drafts; nothing is sent or scheduled without approval.
- Use only the user's own material; label anything else Illustrative, Practice Tip or Design Check. Where sources contradict, show both as a Design Check.
- No invented numbers, clients, quotes or credentials.
- Nothing is published, sent, scheduled or spent. Every draft waits for the user's approval.
- Do not rebuild what a reuse-map skill already does; call it.

## Outputs
1. `cases/<slug>/data/webinar.json`, `webinar-kit.md`, optional deck via `sla-ppt`
2. Card: tag `WEBINAR`, Title Case title, teaser up to 25 words
3. `card_parts` in the manifest. `sla-embed` assembles cards; this engine never writes a composite card.

## Reuse
Deck: `sla-ppt`. Emails: `marketing:email-sequence`. Registration sync, if the user wants it automated: Pabbly connector.

## Check
- Minutes sum to the length; every follow-up email has a purpose and an unsubscribe line.
- Run the spec check from `sla-engines`; counts shown on any card equal the spec.
