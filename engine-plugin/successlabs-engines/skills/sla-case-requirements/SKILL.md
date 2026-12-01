---
name: "sla-case-requirements"
description: "Generate persona-by-lifecycle business requirements (demand to measurement) for a case, with coverage checks. Use for the Requirements card or /sla-case-requirements."
---

# sla-case-requirements: the Requirements engine

Builds the `personas[]` and `requirements[]` sections of `case.spec.json`. It is the root of the traceability chain: stories, tests, use cases, prompts and skills all hang from requirement ids. Counts are never fixed in advance; the user sets a target and the spec reports the real number.

## Inputs
- Case analysis (from `sl-case-analyzer`) and the Story section. Run the analyzer first if missing.
- Sector and product. Calibrate with `sl-gics-sector-profiles` instead of writing sector facts from memory.
- Target size (for example 500) and persona list. If personas are not given, derive them from the case's stakeholder map and ask for confirmation before generating.
- Personas may come in groups with a quota per group (for example 16 case-study personas x 20, 12 recruiting roles x 10, 6 AI-driven roles x 10). Keep the source's persona ids and group names and show the arithmetic; it must reconcile to the target.

## Lifecycle stages
Use the case's own stage list in the source's order (a source may have ten stages, with governance, privacy and AI as one of them). Default frame only if the source has none: Demand, Intake, Evaluate, Decide, Authorise, Onboard, Operate, Measure. Each requirement carries exactly one stage.

## Generation method
1. Build the persona x stage grid. Mark cells Not Applicable only with a one-line reason; every other cell gets at least one requirement.
2. Allocate by the source's group quota when it gives one; otherwise by involvement (core personas more, occasional personas fewer). Show the allocation table and let the user adjust before generating.
3. Generate in batches by persona (about 25 at a time) so quality holds.
4. Each requirement: id (pattern from `meta.id_patterns.requirement`, for example `OVE-BR-NNN`; default `REQ-###`), persona_id, stage, title (a short noun phrase), description (one 'shall' statement, atomic and testable, no vendor feature names or solution wording), priority (Must, Should, Could), verify (proposed acceptance method: Inspection, Test, Walkthrough, Demonstration or Analysis), sector constraint tag (safety, regulatory, data residency or none), source_ref (page or section) and label (Source or Illustrative). The verify value later decides the type of test script.
5. Requirements stay business-level. Solution mapping belongs to `sl-solution-fitgap`.

## Quality gates
- No near-duplicates: normalise titles and compare; merge or reword.
- Every persona and every stage covered; coverage matrix shown.
- Priority mix reported (Must, Should, Could); flag if Must exceeds 60 percent.
- Anything not traceable to the source is labelled Illustrative.
- Contradictions with the source become a Design Check.

## Outputs
1. `personas[]` and `requirements[]` in the spec.
2. `data/requirements.csv` and `downloads/requirements.xlsx` (via the xlsx skill, with a coverage sheet).
3. Card record: tag `REQUIREMENTS`, title in Title Case stating the real count (for example '500 Business Requirements'), teaser 'Sector-specific, covering all N personas from demand to measurement', link `requirements/`.
4. Optional: hand the file to `sr-requirement-outcome-generator` or `calm-requirement-outcome-generator` when Cloud ALM outcomes are wanted. Do not duplicate that logic here.

## Check
Run the spec check from `sla-engines`. The card count must equal `len(requirements)` and the persona count must equal `len(personas)`.