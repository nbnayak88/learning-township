---
name: "sla-ads"
description: "Build a paid-promotion pack: audience, angles, hooks, ad copy variants, creative briefs, UTM and tracking plan, test plan and budget caps. Use for the Ads card or /sla-ads."
---

# sla-ads: the Ads engine

Plans paid promotion as drafts and a test design. It does not spend, publish or change accounts.

## Inputs
- The offer and audience from `meta` and `sla-conversion` (if built).
- Platform and budget ceiling stated by the user.

## What to produce
- `ads` in the spec: `audiences[]`, `angles[]` (pain, promise, proof id from `authority`), `variants[]` (platform, hook, body, CTA, character counts), `creative_briefs[]`, `tracking` (UTM pattern, events), `test_plan[]` (one variable per test, success metric, stop rule), `budget` (cap, split).

## Rules
- One variable per test; each test has a metric, a minimum sample and a stop rule.
- Every claim in copy traces to a `proof_points` item; no income, result or health claims the source does not support.
- Budget figures are the user's caps; the engine proposes splits but never commits spend.
- Platform character limits come from the platform's current help page, cited by name and date in the pack. If they could not be checked, say so and mark every variant length Unchecked.
- Claim scan for income, guarantee or result wording matches whole words only, so words such as learner do not trigger it.
- Use only the user's own material; label anything else Illustrative, Practice Tip or Design Check. Where sources contradict, show both as a Design Check.
- No invented numbers, clients, quotes or credentials.
- Nothing is published, sent, scheduled or spent. Every draft waits for the user's approval.
- Do not rebuild what a reuse-map skill already does; call it.

## Outputs
1. `cases/<slug>/data/ads.json`, `downloads/ads-pack.xlsx` (via `xlsx`), `ads.md`
2. Card: tag `ADS`, Title Case title, teaser up to 25 words
3. `card_parts` in the manifest. `sla-embed` assembles cards; this engine never writes a composite card.

## Reuse
Hooks and copy: `social-media-skills:hook-writer`, `social-media-skills:caption-writer`; launch QA: `supermetrics-marketing:launch-check` and `tracking-check`; fatigue and waste review after launch: `supermetrics-marketing:ad-fatigue`, `wasted-spend`.

## Check
- No variant exceeds its platform limit; every angle cites a proof point; budget totals equal the cap.
- Run the spec check from `sla-engines`; counts shown on any card equal the spec.
