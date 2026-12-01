---
name: "sla-learning"
description: "Build a learning journey: outcomes, path, modules, assessments, badges, LMS packaging and learner tracking. Use for the Learning card, LMS embed or /sla-learning."
---

# sla-learning: the Learning engine (learning journey and LMS)

Packages learning for a page or an LMS. For any course Niladri designs, the ILH Course Creation Challenge format wins and this engine wraps it.

## Inputs
- Topic, audience, outcomes; the course skill's output if a course already exists.

## What to produce
- `learning` in the spec: `outcomes[]`, `path[]` (module, minutes, prerequisite), `assessments[]` (question, answer, rationale, outcome id), `badges[]` (criteria), `tracking[]` (event, field), `lms` (package type, embed path).

## Rules
- For a course made with `ccc-ilh-nx-learning-township`, the path is its 24-module skeleton (15 core, 9 bonus) with its video names unchanged, and the quiz and day deliverables come from that skill, not from this one; this engine adds the outcome map, badges, tracking and the LMS page.
- Every assessment maps to an outcome; every outcome has at least one assessment, except an outcome marked Pending because its concept is not chosen yet. Pending outcomes are counted and listed on the page and in the card note; they never get invented concepts.
- Vary the position of the correct option across a quiz (no position used more than twice in four questions).
- Quiz questions are scenario-based, not definition recall.
- Badge criteria are observable.
- LMS embed uses relative paths and works offline from the page.
- Use only the user's own material; label anything else Illustrative, Practice Tip or Design Check. Where sources contradict, show both as a Design Check.
- No invented numbers, clients, quotes or credentials.
- Nothing is published, sent, scheduled or spent. Every draft waits for the user's approval.
- Do not rebuild what a reuse-map skill already does; call it.

## Outputs
1. `cases/<slug>/data/learning.json`, `quiz.json`, embed page `learn/index.html` (via `sla-site`)
2. Card: tag `LEARN`, Title Case title, teaser up to 25 words
3. `card_parts` in the manifest. `sla-embed` assembles cards; this engine never writes a composite card.

## Reuse
Course design: `ccc-ilh-nx-learning-township`. Curriculum by role: `scale-learning-curriculum`. Decks: `sla-ppt`. Simulations: `enable-now-sim-to-github-pages`.

## Check
- Outcome-to-assessment mapping is complete both ways.
- Run the spec check from `sla-engines`; counts shown on any card equal the spec.
