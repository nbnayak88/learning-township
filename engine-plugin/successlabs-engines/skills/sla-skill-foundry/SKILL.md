---
name: "sla-skill-foundry"
description: "Build a case's AI skill library: one SKILL.md per use case plus utility skills, zipped with an index. Use for the AI skill library or /sla-skill-foundry."
---

# sla-skill-foundry: the AI Skill Library engine

Writes `skills[]` in `case.spec.json` and the skill folders. It reads `use_cases[]` (from `sla-case-usecases`, or `ai_integration.use_cases` on a site that has no case pack), the case meta and the sector populations; it adds nothing else. If the user already has a skill library, read its INDEX and one SKILL.md and copy the format, then record it in `meta.format_source`.

## What to produce
One folder per skill, each with a `SKILL.md`, plus `INDEX.md`, zipped as `<case>-ai-skill-library.zip`.
- Agent skills: exactly one per use case (12 in the OmniVerse reference case). Folder name `<case-prefix>-<kebab-case-name>`, for example `ove-sourcing-and-matching-agent`.
- Utility skills: the six that carry the case's own method (OmniVerse reference): requirement writer, user story writer, test script writer, fit-gap classifier, Activate deliverable drafter, talent architecture mapper. Each wraps the matching engine's rules (`sla-case-requirements`, `sla-case-stories-tests`, `sl-solution-fitgap`, the Activate deliverable list, `sla-talent-architecture`) at the level of one request. Include only those whose source section exists in the spec.

## SKILL.md anatomy (agent skill)
Front matter: `name` (the folder name) and `description` (one sentence: 'Use for the <name> at <Company>: <permitted action>. Never <prohibited actions>.').
Body headings in this order, all filled from the use case: title with the use-case id; a line with agent type, autonomy and accountable human; When to use (the trigger); Inputs; Steps (five numbered steps: confirm trigger and registered purpose and stop if either is missing; read only listed inputs; do what is permitted; mark every statement with its source and write Not provided where there is none; return the output format to the accountable human); Permitted actions; Prohibited actions (always ends with the domain's closing line: 'No agent decides on hiring, pay, employment records or access' for recruiting cases, 'No agent decides about people, pay or access' elsewhere); Guardrails; Data; Output format (summary in two lines, findings table with item, evidence and confidence, decision needed from the human, assumptions); Human check.
Utility skills follow the same headings with: Case line (company, sector, populations), When to use, Steps, Output, Guardrails, Human check.

## Rules
- A skill must not widen its use case. Permitted and prohibited text is copied from the use case word for word.
- Never declare a skill autonomous; the autonomy label is the use case's L1, L2 or L3.
- Mark every skill 'Proposed baseline; fictional enterprise; not tenant-tested'.
- No secrets, URLs, credentials or tool names the source does not give.
- Front matter must parse: `name` equals the folder, `description` one line without colons that break YAML (quote when needed).
- Skills are plain Markdown and run in any Claude skill-format host; do not assume a specific vendor runtime.

## Method
Generate from a template per skill kind, filled from the spec. Build the zip with the standard library, then unzip and re-parse every front matter. Show one agent skill and one utility skill first when the user is present.

## Quality gates
- One agent skill per use case, none missing, none extra; INDEX lists every skill once with its kind.
- Every front matter parses; every folder has exactly one SKILL.md; names unique.
- Permitted and prohibited text equals the use case's.
- Zip opens and contains `INDEX.md` plus every folder.

## Outputs
1. `skills[]` in the spec; the folder tree under `ai-skills/`.
2. `<case>-ai-skill-library.zip`.
3. Viewer data for `sla-embed` (search, expandable skills, download all and per skill).
4. `card_parts`: `{skills: N, agent: a, utility: u}`. Do not write the card.

## Check
Run the spec check from `sla-engines`. `card_parts` counts equal `len(skills)`.