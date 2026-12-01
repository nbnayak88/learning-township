---
name: "sla-case-stories-tests"
description: "Turn a case's requirements into one user story each and traceable test scripts, with a REQ-to-story-to-test matrix. Use for the Delivery Pack stories and tests or /sla-case-stories-tests."
---

# sla-case-stories-tests: the Stories and Tests engine

Writes `stories[]` and `tests[]` in `case.spec.json`. It needs `requirements[]` first (from `sla-case-requirements`, or imported from the user's own CSV). It adds nothing the requirements and the case do not support.

## Match the user's format first
1. If the user has existing stories or tests (a workbook, CSV or page), read their column set, id pattern, wording style and test types and copy them. Record this in `meta.format_source`.
2. If none exist, use the default below and label every row Illustrative until the user approves the format. Show 3 sample stories and 3 sample tests and wait for approval before generating the full set (unattended: generate, keep the Illustrative label and say so).

## Requirement sheet is kept, stories are a separate sheet
When requirements arrive as a requirement-format list (ID, Persona, Stage, Requirement, Priority, Verification), never overwrite or reword it. Keep it as sheet `Requirements (Source)`, unchanged, and add the stories as sheet `User Stories (Agile)` in the same workbook. If the user has a delivery workbook, insert into it; if not, ask for it and meanwhile deliver a workbook holding both sheets.

## Stories (exactly one per requirement)
Agile Scrum format: 'As a <persona>, I need|want <the business requirement as a need>, so that <value>.' The persona is any persona in the row (case-study designation, recruiting role or AI-driven role). Id: use `meta.id_patterns.story` exactly (for example `US-OMF-###`, case code last). Never reorder the parts (`OMF-US-001` is wrong when the workbook uses `US-OMF-001`). If the target workbook already has story ids, copy its pattern, and check every story id exists in the Test Scripts and Traceability sheets before merging.
Fields: story id, rank, epic id and epic (the lifecycle stages become epics EP-01 to EP-10), persona id, persona group, as-a, need, so-that, full story, acceptance criteria (Given/When/Then, 2 to 4 lines, each testable; AC2 ties acceptance to the requirement's verification method), priority (MoSCoW inherited), story points (blank: the team estimates), sprint (blank), status (Backlog), verification (inherited), value source, split flag, context (a persona's stated position if the case has one), source requirement id.
Value rules:
- If the requirement carries its own purpose clause ('so that', 'preventing'), reuse it and set Value Source = Requirement text.
- Otherwise write a draft value from the requirement and its lifecycle stage and set Value Source = Derived (draft). Never restate the need as the value. The product owner confirms derived values.
- A fallback stage default is allowed only as a last resort and must be labelled so; report how many rows used it (target zero).
- Report how many values are Derived (draft) versus Requirement text, and say in the delivery note that the product owner must review every derived value. Do not present them as confirmed.
Agile rules: rank Must, then Should, then Could, then lifecycle order; flag stories that are not Small under INVEST (long, multi-part, four or more 'and') as 'Consider splitting'; leave estimates to the team. Add an `Epics` sheet (story and priority counts per epic) and an `Agile Notes` sheet (how to read, value source, Definition of Ready and Definition of Done labelled Practice Tip).
Old field list for reference only (still valid when the user has no Agile format): id, req_id, persona_id, stage and priority (inherited), story ('As a <persona role>, I want <capability>, so that <outcome>'), acceptance criteria (2 to 4 Given/When/Then lines, each testable), verify (inherited).
Rules:
- Capability and outcome come from the requirement text and the case Story. No new features, no vendor feature names, no invented figures.
- Persona role names come from the spec, never reworded.
- Requirements in a governance, privacy or AI stage, and every AI-driven persona story, carry a human-check or approved-criteria acceptance line when the source supports one.
- Solution fit is not decided here. Fit labels belong to `sl-solution-fitgap`.

Value variety rule: a value shared by many stories is a sign it was copied from a stage default. Count stories whose so-that is identical to another's. Target no more than 5 percent; above that, rewrite the repeated values using each persona's concern or the story's own object (the job group, the control, the record) until under the target. Also count values that restate the need (same first 40 characters); target zero. Report both numbers.

## Tests (at least one per story)
Test count rule: one base test per story plus cross-cutting tests (for example 21, numbered X01 and up) that cover end-to-end, rollback, cutover rehearsal, performance and data migration. Required scenario types, each with at least one test: Positive, Negative, Permission, Integration failure, Reconciliation, Rollback, Performance. Report the count by type.
Fields: id (`meta.id_patterns.test`, default `TC-###`), us_id, req_id, title, type, preconditions, steps (3 to 7), expected result, test data (synthetic ids only), priority, status (always `Not Run`).
- Type follows the requirement's Verify method: Test gives a functional script; Inspection gives a checklist; Walkthrough gives a facilitated script; Demonstration gives a demo script; Analysis gives a check against data or criteria.
- Add extra tests only where a reason applies, and record the reason in `reason`: a negative test for each Must requirement about credentials, safety, privacy or fairness; an end-to-end or handoff test across more than one stage; a tabletop test for each Story decision point resolved in Fit-Gap (for example T1 to T3).
- For integration or country scenarios call `validate-test-script-pack` and import its scenarios with ids rewired; do not rewrite its logic.
- Never state that a test was run or passed. These are proposed scripts for the proposed design, not a tested tenant.

## Method
Generate in batches (about 25 requirements, grouped by persona or stage) and write CSV as you go. After each batch run the checks. Report the test count as base plus extras by type and reason, so the total is explained rather than just stated.

## Quality gates
- The `Requirements (Source)` sheet equals the input cell for cell.
- No story's value repeats its need; read a random sample of at least 9 per case and check grammar before delivery.
- Every requirement has exactly one story; every story has at least one test; no orphan test unless it is a tabletop test linked to a decision point.
- No two stories are near-duplicates; no acceptance criterion is untestable (for example 'works well').
- Priority mix of tests follows the requirements.
- Anything not traceable to the source is Illustrative; contradictions become a Design Check.

## Outputs
1. `stories[]` and `tests[]` in the spec; `data/stories.csv`, `data/tests.csv`.
2. A Traceability matrix (requirement to story to test to use case when present) as `data/traceability.csv`.
3. Sheets named Stories, Tests and Traceability for the delivery workbook, built with the `xlsx` skill and merged into the shared workbook, not as a separate file.
4. `card_parts` in the manifest: `{stories: N, tests: M, test_breakdown: {...}}`. Do not write the Delivery Pack card; `sla-embed` assembles it from every delivery engine's card_parts.

## Check
Run the spec check from `sla-engines`. Counts in `card_parts` must equal `len(stories)` and `len(tests)`.