---
name: "sla-authority"
description: "Build a site's authority layer: proof points, bio and credentials, case citations, testimonials from real sources, and an authority post calendar. Use for the Authority card or /sla-authority."
---

# sla-authority: the Authority engine

Turns what the user can honestly prove into trust assets for a page or a campaign. It never invents credentials, clients or numbers.

## Inputs
- `meta` and the source material the user supplies (profile, CV, case pages, results, quotes with permission).
- For a case site: the case Story, so proof points tie to the case.

## What to produce
- `authority` in the spec: `proof_points[]` (claim, evidence, source_ref, label), `credentials[]`, `citations[]`, `testimonials[]` (only real, with permission and source), `positioning` (one sentence), `post_calendar[]` (date, channel, angle, proof_point id).

## Rules
- Every proof point needs evidence the user supplied. A claim with no evidence is dropped and listed under Gaps. Where two source figures disagree (for example years of experience), keep neither in copy, show both as a Design Check and ask which to use.
- Testimonials are quoted exactly with name, role and permission status; none are written for a person.
- No Diamond, Gold or Silver promotion on case or course sites.
- Posts are drafts for the user to approve; nothing is published.
- Use only the user's own material; label anything else Illustrative, Practice Tip or Design Check. Where sources contradict, show both as a Design Check.
- No invented numbers, clients, quotes or credentials.
- Nothing is published, sent, scheduled or spent. Every draft waits for the user's approval.
- Do not rebuild what a reuse-map skill already does; call it.

## Outputs
1. `cases/<slug>/data/authority.json`, `authority.md`
2. Card: tag `AUTHORITY`, title 2 to 6 words in Title Case, teaser up to 25 words
3. `card_parts` in the manifest. `sla-embed` assembles cards; this engine never writes a composite card.

## Reuse
LinkedIn and post drafting: `social-media-skills:linkedin-post-writer`, `social-media-skills:social-proof-and-testimonials`; tone: `brand-voice:enforce-voice`. CV pages: `sla-cv-maker`.

## Check
- Each proof point has evidence and a source; Gaps lists every dropped claim.
- Run the spec check from `sla-engines`; counts shown on any card equal the spec.
