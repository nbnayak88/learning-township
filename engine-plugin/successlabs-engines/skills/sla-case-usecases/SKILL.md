---
name: "sla-case-usecases"
description: "Build a case's AI agentic use cases: 12 bounded agents with autonomy level, owner, permitted and prohibited actions, guardrails, evaluation and links to requirements and tests. Use for the AI Agentic Use Cases sheet or /sla-case-usecases."
---

# sla-case-usecases: the Use Cases engine

Writes `usecases[]` in `case.spec.json` and the AI Agentic Use Cases sheet. It needs `requirements[]` first, and `stories[]` and `tests[]` if they exist, so links can be filled.

## Match the user's format first
If the user has an existing use-case sheet, copy its columns and id pattern (`meta.id_patterns.usecase`, for example `AIU-OMF-NN`). Default columns: Use case ID, Name, Agent type, Autonomy level, Accountable persona, Trigger, Inputs, Permitted actions, Prohibited actions, Human accountability, Guardrails, Data, Evaluation, KPI, Risk, Linked requirements, Linked tests, Activate phase.

## What to produce
- 12 use cases by default, one per lifecycle task an agent can carry without owning a decision (for recruiting: demand drafting, job content, sourcing, screening summary, scheduling, candidate Q&A, interview evidence check, offer drafting, hire handoff reconciliation, onboarding readiness, fairness monitoring, insight narrative). For another case, derive the list from its lifecycle stages and requirements; do not copy the recruiting list.
- Autonomy scale: L1 Assist, L2 Recommend, L3 Act with approval. No L4. Aim for most use cases at L1 or L2; every L3 names the approver and the action it may take after approval.
- The accountable persona is an AI-driven persona from the spec (for example `OMF-A04`), never a vendor.
- Every use case has prohibited actions that include deciding on hiring, pay, employment records or access (or the case's equivalent), and a human check.
- Linked requirements and tests are pulled from the spec by stage match, then listed; each use case links to at least two requirements and the tests of those requirements.
- Activate phase column states where the agent is registered, built and tested, and monitored.

## Rules
- Use only the case material and the requirements. No vendor feature names not in the source; nothing described as tested.
- Never infer protected characteristics or use proxies; fairness monitoring is read-only.
- Where the source contradicts itself, show both as a Design Check.

## Outputs
1. `usecases[]` in the spec; `data/usecases.csv`.
2. The AI Agentic Use Cases sheet, merged into the shared workbook with `xlsx`.
3. `card_parts`: `{usecases: N, by_level: {L1: a, L2: b, L3: c}}`. `sla-embed` builds the card.

## Check
- Counts in `card_parts` equal `len(usecases)`; every use case has an owner, at least two linked requirements and linked tests; all linked ids exist in the spec.
- Run the spec check from `sla-engines`.
