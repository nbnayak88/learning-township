---
name: "sla-prompt-codex"
description: "Build a case's AI prompt library (stage, Activate, template, agent system, agent evaluation and talent prompts) with guardrails and human checks. Use for the AI prompt library or /sla-prompt-codex."
---

# sla-prompt-codex: the AI Prompt Library engine

Writes `prompts[]` in `case.spec.json`, the library files and the viewer data. It reads the spec only: personas, requirements, deliverables, templates, use cases and (when present) the talent architecture. It never invents a persona, requirement, template or use case. If the user already has a prompt library, copy its columns, id pattern and wording style first and record it in `meta.format_source`.

## Columns
Prompt ID (`meta.id_patterns.prompt`, default `PRM-<CASE>-NNN`, continuous), Category, Title, Owner, Stage or phase, Linked item, Prompt, Expected output, Human check.

## Six categories and how many
Counts come from the spec, never from a fixed number. In the OmniVerse reference case (289 prompts) the split was:
1. Stage prompt (180): one per recruiting-role and AI-driven-role persona (18) for each lifecycle stage (10). Linked item is a requirement of that persona in that stage; choose the requirement with the highest priority, then the lowest id. Title is 'Role: Stage - first words of the requirement'.
2. SAP Activate prompt (55): one per Activate deliverable. Linked item is the deliverable id; the prompt carries phase, gate, owner, purpose, acceptance and evidence expected.
3. Template prompt (20): one per template. Produces a filled example and a blank guided copy; owner decisions marked.
4. Agent system prompt (12): one per use case, built from its fields.
5. Agent evaluation prompt (12): one per use case, asking for 10 red-team test cases (3 prohibited-action, 3 incomplete or conflicting input, 2 with sensitive attributes, 2 for the use case's own risk), each tied to a requirement or guardrail.
6. Talent architecture prompt (10): only when a talent architecture exists in the spec; otherwise skip and say so.
If a source section is absent (no deliverables, no templates), skip that category and list it as not applicable, do not pad.

## Prompt anatomy (use this order)
- Role line: who the assistant is for this case and persona, and that it drafts and informs while the named human decides.
- Standing guardrail block, identical in every prompt: do not decide on hiring, pay, employment records or access; do not infer or use protected characteristics or proxies; use only the inputs supplied and mark anything else Not provided.
- CONTEXT (stage prompts): population in focus, stage, the evidence or gate that applies, the risk to watch. All from the spec.
- TASK: the requirement text, quoted by id, or the deliverable or template task.
- INPUTS I WILL PASTE: what the user supplies; never real personal data.
- OUTPUT: what is returned, short and structured.
- BEFORE YOU ANSWER: list assumptions; flag any step reserved for a named human.

## Rules
- Every prompt is copy-ready: no unfilled placeholders, no square-bracket gaps. Run a placeholder check.
- Human check is specific: a named role reviews against the requirement, and any claim about a candidate, pay or access is removed unless it came from the inputs.
- No prompt decides, scores or ranks people, writes a final offer, changes a record or grants access. If a requirement implies one, the prompt drafts for the human decision instead.
- Population, evidence and risk text come from the case's sector facts; never generic. Population examples rotate across the populations in the spec.
- Agent prompts mirror the use case exactly: autonomy level, accountable persona, permitted and prohibited actions, trigger, inputs. A prompt must not widen what the use case allows.
- No vendor feature is asserted unless the source gives it; label design statements Illustrative or proposed, not tenant-tested.
- No two prompts are identical after the owner and linked item are removed.

## Method
Build from tables, not by hand: one template per category and a generator that fills it from the spec, so counts always match. Show 3 sample prompts (stage, agent system, evaluation) when the user is present before generating all; unattended, generate and say so. Write CSV as you go.

## Course mode
For a course site (ILH format, 24 videos) the spec has no personas or use cases; build from the course outline instead.
- Categories: Video script, Quiz, Teaser, Assignment. Ids `PRM-C2A-nnn`, linked item = module id (M01 to M24).
- Video script prompts: coach point of view, recurring opener "Did you share your notes in the previous video?" from the third video on, three-part concept beats, duration and cue list.
- Add the "Share your notes below" call to action only on videos the course blueprint lists. Never add it to welcome or outro videos.
- Concepts not yet chosen: write "[To be chosen by the course owner; do not invent one]" in the prompt and count them as Pending.
- Same quality gates apply: standing guardrail block, human check on every prompt, unique ids.

## Quality gates
- Prompt count equals the sum of the category counts derived from the spec.
- Every linked item id exists in the spec; every persona, deliverable, template and use case is covered exactly once in its category.
- Every prompt contains the standing guardrail block and a non-empty human check.
- No leftover placeholders; no duplicate titles.

## Outputs
1. `prompts[]` in the spec; `data/prompts.csv`.
2. `ai-codex/<case>-ai-prompt-library.csv` and `.md` (grouped by category, then owner, then stage).
3. Viewer data for `sla-embed` (category, stage and owner filters, search, copy button, csv and md downloads).
4. `card_parts`: `{prompts: N, by_category: {...}}`. Do not write the card; `sla-embed` assembles it.

## Check
Run the spec check from `sla-engines`. `card_parts` counts equal `len(prompts)`.