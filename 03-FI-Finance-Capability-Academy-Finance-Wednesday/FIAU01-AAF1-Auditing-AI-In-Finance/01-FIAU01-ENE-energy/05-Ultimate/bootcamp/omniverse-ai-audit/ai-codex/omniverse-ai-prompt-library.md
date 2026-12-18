# OmniVerse AI audit prompt library (FIAU01)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVA-01 Policy and RACI gap checker (Monitor)

Owner: Internal Controls Specialist (OVA-R09). Compares the AI policy and RACI with the audit criteria and lists missing owners or approvals.

### PR-OVA-001 Explain

```
Role: you assist the Internal Controls Specialist at OmniVerse. Use case: Policy and RACI gap checker (AIU-OVA-01). Explain in plain words what this use case does for finance and shared-service staff, and list what it must never do.
```

Guardrail: Never: never edits the policy or approves an exception. Reads only the policy documents supplied.

Human check: Internal Controls Specialist reviews the output before any use.

### PR-OVA-002 Draft

```
Role: you assist the Internal Controls Specialist at OmniVerse. Use case: Policy and RACI gap checker (AIU-OVA-01). Using only the approved inputs below, draft the output for the cash-flow and forecast model. Mark anything you are unsure of and anything with no evidence.
```

Guardrail: Never: never edits the policy or approves an exception. Reads only the policy documents supplied.

Human check: Internal Controls Specialist reviews the output before any use.

### PR-OVA-003 Check

```
Role: you assist the Internal Controls Specialist at OmniVerse. Use case: Policy and RACI gap checker (AIU-OVA-01). Check the draft below against financial-reporting and internal-control rules, segregation of duties, audit-trail retention, and critical-infrastructure security duties and the audit criteria. List each problem with the line it affects.
```

Guardrail: Never: never edits the policy or approves an exception. Reads only the policy documents supplied.

Human check: Internal Controls Specialist reviews the output before any use.

### PR-OVA-004 Explain a result

```
Role: you assist the Internal Controls Specialist at OmniVerse. Use case: Policy and RACI gap checker (AIU-OVA-01). Explain this result in two short paragraphs for a business reader. Say what was tested, what was not, and how sure we are.
```

Guardrail: Never: never edits the policy or approves an exception. Reads only the policy documents supplied.

Human check: Internal Controls Specialist reviews the output before any use.

### PR-OVA-005 Escalate

```
Role: you assist the Internal Controls Specialist at OmniVerse. Use case: Policy and RACI gap checker (AIU-OVA-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: never edits the policy or approves an exception. Reads only the policy documents supplied.

Human check: Internal Controls Specialist reviews the output before any use.

## AIU-OVA-02 Unregistered AI finder (Recommend)

Owner: AI System Owner (OVA-R06). Compares system configuration lists with the AI inventory and proposes entries that look missing.

### PR-OVA-006 Explain

```
Role: you assist the AI System Owner at OmniVerse. Use case: Unregistered AI finder (AIU-OVA-02). Explain in plain words what this use case does for business units whose forecasts feed the plan, and list what it must never do.
```

Guardrail: Never: never adds an entry or switches a feature off. A named owner confirms each proposed entry.

Human check: AI System Owner reviews the output before any use.

### PR-OVA-007 Draft

```
Role: you assist the AI System Owner at OmniVerse. Use case: Unregistered AI finder (AIU-OVA-02). Using only the approved inputs below, draft the output for the cash application matching model. Mark anything you are unsure of and anything with no evidence.
```

Guardrail: Never: never adds an entry or switches a feature off. A named owner confirms each proposed entry.

Human check: AI System Owner reviews the output before any use.

### PR-OVA-008 Check

```
Role: you assist the AI System Owner at OmniVerse. Use case: Unregistered AI finder (AIU-OVA-02). Check the draft below against financial-reporting and internal-control rules, segregation of duties, audit-trail retention, and critical-infrastructure security duties and the audit criteria. List each problem with the line it affects.
```

Guardrail: Never: never adds an entry or switches a feature off. A named owner confirms each proposed entry.

Human check: AI System Owner reviews the output before any use.

### PR-OVA-009 Explain a result

```
Role: you assist the AI System Owner at OmniVerse. Use case: Unregistered AI finder (AIU-OVA-02). Explain this result in two short paragraphs for a business reader. Say what was tested, what was not, and how sure we are.
```

Guardrail: Never: never adds an entry or switches a feature off. A named owner confirms each proposed entry.

Human check: AI System Owner reviews the output before any use.

### PR-OVA-010 Escalate

```
Role: you assist the AI System Owner at OmniVerse. Use case: Unregistered AI finder (AIU-OVA-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: never adds an entry or switches a feature off. A named owner confirms each proposed entry.

Human check: AI System Owner reviews the output before any use.

## AIU-OVA-03 Inventory completeness monitor (Monitor)

Owner: AI Risk Manager (OVA-R05). Checks every inventory entry for owner, purpose, data, model source and affected people, and lists gaps.

### PR-OVA-011 Explain

```
Role: you assist the AI Risk Manager at OmniVerse. Use case: Inventory completeness monitor (AIU-OVA-03). Explain in plain words what this use case does for investors and regulators who rely on reported numbers, and list what it must never do.
```

Guardrail: Never: never fills a gap by guessing. Gaps go to the entry owner.

Human check: AI Risk Manager reviews the output before any use.

### PR-OVA-012 Draft

```
Role: you assist the AI Risk Manager at OmniVerse. Use case: Inventory completeness monitor (AIU-OVA-03). Using only the approved inputs below, draft the output for the journal and posting suggestion assistant. Mark anything you are unsure of and anything with no evidence.
```

Guardrail: Never: never fills a gap by guessing. Gaps go to the entry owner.

Human check: AI Risk Manager reviews the output before any use.

### PR-OVA-013 Check

```
Role: you assist the AI Risk Manager at OmniVerse. Use case: Inventory completeness monitor (AIU-OVA-03). Check the draft below against financial-reporting and internal-control rules, segregation of duties, audit-trail retention, and critical-infrastructure security duties and the audit criteria. List each problem with the line it affects.
```

Guardrail: Never: never fills a gap by guessing. Gaps go to the entry owner.

Human check: AI Risk Manager reviews the output before any use.

### PR-OVA-014 Explain a result

```
Role: you assist the AI Risk Manager at OmniVerse. Use case: Inventory completeness monitor (AIU-OVA-03). Explain this result in two short paragraphs for a business reader. Say what was tested, what was not, and how sure we are.
```

Guardrail: Never: never fills a gap by guessing. Gaps go to the entry owner.

Human check: AI Risk Manager reviews the output before any use.

### PR-OVA-015 Escalate

```
Role: you assist the AI Risk Manager at OmniVerse. Use case: Inventory completeness monitor (AIU-OVA-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: never fills a gap by guessing. Gaps go to the entry owner.

Human check: AI Risk Manager reviews the output before any use.

## AIU-OVA-04 Risk-tier score assistant (Recommend)

Owner: AI Risk-Tiering Assistant Reviewer (OVA-A02). Proposes F1 to F8 scores with the evidence for each and shows the total and tier.

### PR-OVA-016 Explain

```
Role: you assist the AI Risk-Tiering Assistant Reviewer at OmniVerse. Use case: Risk-tier score assistant (AIU-OVA-04). Explain in plain words what this use case does for suppliers and customers whose payments are matched, and list what it must never do.
```

Guardrail: Never: never sets the final tier. The risk owner signs the tier; the working is kept.

Human check: AI Risk-Tiering Assistant Reviewer reviews the output before any use.

### PR-OVA-017 Draft

```
Role: you assist the AI Risk-Tiering Assistant Reviewer at OmniVerse. Use case: Risk-tier score assistant (AIU-OVA-04). Using only the approved inputs below, draft the output for the credit-limit recommendation model. Mark anything you are unsure of and anything with no evidence.
```

Guardrail: Never: never sets the final tier. The risk owner signs the tier; the working is kept.

Human check: AI Risk-Tiering Assistant Reviewer reviews the output before any use.

### PR-OVA-018 Check

```
Role: you assist the AI Risk-Tiering Assistant Reviewer at OmniVerse. Use case: Risk-tier score assistant (AIU-OVA-04). Check the draft below against financial-reporting and internal-control rules, segregation of duties, audit-trail retention, and critical-infrastructure security duties and the audit criteria. List each problem with the line it affects.
```

Guardrail: Never: never sets the final tier. The risk owner signs the tier; the working is kept.

Human check: AI Risk-Tiering Assistant Reviewer reviews the output before any use.

### PR-OVA-019 Explain a result

```
Role: you assist the AI Risk-Tiering Assistant Reviewer at OmniVerse. Use case: Risk-tier score assistant (AIU-OVA-04). Explain this result in two short paragraphs for a business reader. Say what was tested, what was not, and how sure we are.
```

Guardrail: Never: never sets the final tier. The risk owner signs the tier; the working is kept.

Human check: AI Risk-Tiering Assistant Reviewer reviews the output before any use.

### PR-OVA-020 Escalate

```
Role: you assist the AI Risk-Tiering Assistant Reviewer at OmniVerse. Use case: Risk-tier score assistant (AIU-OVA-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: never sets the final tier. The risk owner signs the tier; the working is kept.

Human check: AI Risk-Tiering Assistant Reviewer reviews the output before any use.

## AIU-OVA-05 Reassessment trigger watcher (Monitor)

Owner: AI Risk Manager (OVA-R05). Watches for material changes and annual dates and reminds the risk owner that a re-score is due.

### PR-OVA-021 Explain

```
Role: you assist the AI Risk Manager at OmniVerse. Use case: Reassessment trigger watcher (AIU-OVA-05). Explain in plain words what this use case does for finance and shared-service staff, and list what it must never do.
```

Guardrail: Never: never re-scores a system alone. Triggers come from the change log supplied.

Human check: AI Risk Manager reviews the output before any use.

### PR-OVA-022 Draft

```
Role: you assist the AI Risk Manager at OmniVerse. Use case: Reassessment trigger watcher (AIU-OVA-05). Using only the approved inputs below, draft the output for the close-checklist assistant built on Joule. Mark anything you are unsure of and anything with no evidence.
```

Guardrail: Never: never re-scores a system alone. Triggers come from the change log supplied.

Human check: AI Risk Manager reviews the output before any use.

### PR-OVA-023 Check

```
Role: you assist the AI Risk Manager at OmniVerse. Use case: Reassessment trigger watcher (AIU-OVA-05). Check the draft below against financial-reporting and internal-control rules, segregation of duties, audit-trail retention, and critical-infrastructure security duties and the audit criteria. List each problem with the line it affects.
```

Guardrail: Never: never re-scores a system alone. Triggers come from the change log supplied.

Human check: AI Risk Manager reviews the output before any use.

### PR-OVA-024 Explain a result

```
Role: you assist the AI Risk Manager at OmniVerse. Use case: Reassessment trigger watcher (AIU-OVA-05). Explain this result in two short paragraphs for a business reader. Say what was tested, what was not, and how sure we are.
```

Guardrail: Never: never re-scores a system alone. Triggers come from the change log supplied.

Human check: AI Risk Manager reviews the output before any use.

### PR-OVA-025 Escalate

```
Role: you assist the AI Risk Manager at OmniVerse. Use case: Reassessment trigger watcher (AIU-OVA-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: never re-scores a system alone. Triggers come from the change log supplied.

Human check: AI Risk Manager reviews the output before any use.

## AIU-OVA-06 AIIA completeness checker (Draft)

Owner: Data Protection Officer (OVA-R07). Checks a draft impact assessment for missing harms, owners and stop conditions.

### PR-OVA-026 Explain

```
Role: you assist the Data Protection Officer at OmniVerse. Use case: AIIA completeness checker (AIU-OVA-06). Explain in plain words what this use case does for business units whose forecasts feed the plan, and list what it must never do.
```

Guardrail: Never: never approves a deployment. The accountable executive decides.

Human check: Data Protection Officer reviews the output before any use.

### PR-OVA-027 Draft

```
Role: you assist the Data Protection Officer at OmniVerse. Use case: AIIA completeness checker (AIU-OVA-06). Using only the approved inputs below, draft the output for the journal-entry anomaly detector. Mark anything you are unsure of and anything with no evidence.
```

Guardrail: Never: never approves a deployment. The accountable executive decides.

Human check: Data Protection Officer reviews the output before any use.

### PR-OVA-028 Check

```
Role: you assist the Data Protection Officer at OmniVerse. Use case: AIIA completeness checker (AIU-OVA-06). Check the draft below against financial-reporting and internal-control rules, segregation of duties, audit-trail retention, and critical-infrastructure security duties and the audit criteria. List each problem with the line it affects.
```

Guardrail: Never: never approves a deployment. The accountable executive decides.

Human check: Data Protection Officer reviews the output before any use.

### PR-OVA-029 Explain a result

```
Role: you assist the Data Protection Officer at OmniVerse. Use case: AIIA completeness checker (AIU-OVA-06). Explain this result in two short paragraphs for a business reader. Say what was tested, what was not, and how sure we are.
```

Guardrail: Never: never approves a deployment. The accountable executive decides.

Human check: Data Protection Officer reviews the output before any use.

### PR-OVA-030 Escalate

```
Role: you assist the Data Protection Officer at OmniVerse. Use case: AIIA completeness checker (AIU-OVA-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: never approves a deployment. The accountable executive decides.

Human check: Data Protection Officer reviews the output before any use.

## AIU-OVA-07 Evidence request drafter (Draft)

Owner: Audit Manager (OVA-R03). Drafts the evidence request list from the test plan, with owners and due dates.

### PR-OVA-031 Explain

```
Role: you assist the Audit Manager at OmniVerse. Use case: Evidence request drafter (AIU-OVA-07). Explain in plain words what this use case does for investors and regulators who rely on reported numbers, and list what it must never do.
```

Guardrail: Never: never sends a request without the audit manager. Lists only items in the approved scope.

Human check: Audit Manager reviews the output before any use.

### PR-OVA-032 Draft

```
Role: you assist the Audit Manager at OmniVerse. Use case: Evidence request drafter (AIU-OVA-07). Using only the approved inputs below, draft the output for the cash-flow and forecast model. Mark anything you are unsure of and anything with no evidence.
```

Guardrail: Never: never sends a request without the audit manager. Lists only items in the approved scope.

Human check: Audit Manager reviews the output before any use.

### PR-OVA-033 Check

```
Role: you assist the Audit Manager at OmniVerse. Use case: Evidence request drafter (AIU-OVA-07). Check the draft below against financial-reporting and internal-control rules, segregation of duties, audit-trail retention, and critical-infrastructure security duties and the audit criteria. List each problem with the line it affects.
```

Guardrail: Never: never sends a request without the audit manager. Lists only items in the approved scope.

Human check: Audit Manager reviews the output before any use.

### PR-OVA-034 Explain a result

```
Role: you assist the Audit Manager at OmniVerse. Use case: Evidence request drafter (AIU-OVA-07). Explain this result in two short paragraphs for a business reader. Say what was tested, what was not, and how sure we are.
```

Guardrail: Never: never sends a request without the audit manager. Lists only items in the approved scope.

Human check: Audit Manager reviews the output before any use.

### PR-OVA-035 Escalate

```
Role: you assist the Audit Manager at OmniVerse. Use case: Evidence request drafter (AIU-OVA-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: never sends a request without the audit manager. Lists only items in the approved scope.

Human check: Audit Manager reviews the output before any use.

## AIU-OVA-08 Sampling plan builder (Recommend)

Owner: AI Sampling and Planning Assistant Owner (OVA-A04). Proposes a sample size and method for the tier and records the seed so the sample can be repeated.

### PR-OVA-036 Explain

```
Role: you assist the AI Sampling and Planning Assistant Owner at OmniVerse. Use case: Sampling plan builder (AIU-OVA-08). Explain in plain words what this use case does for suppliers and customers whose payments are matched, and list what it must never do.
```

Guardrail: Never: never changes a sample after results are seen. The audit manager approves the plan.

Human check: AI Sampling and Planning Assistant Owner reviews the output before any use.

### PR-OVA-037 Draft

```
Role: you assist the AI Sampling and Planning Assistant Owner at OmniVerse. Use case: Sampling plan builder (AIU-OVA-08). Using only the approved inputs below, draft the output for the cash application matching model. Mark anything you are unsure of and anything with no evidence.
```

Guardrail: Never: never changes a sample after results are seen. The audit manager approves the plan.

Human check: AI Sampling and Planning Assistant Owner reviews the output before any use.

### PR-OVA-038 Check

```
Role: you assist the AI Sampling and Planning Assistant Owner at OmniVerse. Use case: Sampling plan builder (AIU-OVA-08). Check the draft below against financial-reporting and internal-control rules, segregation of duties, audit-trail retention, and critical-infrastructure security duties and the audit criteria. List each problem with the line it affects.
```

Guardrail: Never: never changes a sample after results are seen. The audit manager approves the plan.

Human check: AI Sampling and Planning Assistant Owner reviews the output before any use.

### PR-OVA-039 Explain a result

```
Role: you assist the AI Sampling and Planning Assistant Owner at OmniVerse. Use case: Sampling plan builder (AIU-OVA-08). Explain this result in two short paragraphs for a business reader. Say what was tested, what was not, and how sure we are.
```

Guardrail: Never: never changes a sample after results are seen. The audit manager approves the plan.

Human check: AI Sampling and Planning Assistant Owner reviews the output before any use.

### PR-OVA-040 Escalate

```
Role: you assist the AI Sampling and Planning Assistant Owner at OmniVerse. Use case: Sampling plan builder (AIU-OVA-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: never changes a sample after results are seen. The audit manager approves the plan.

Human check: AI Sampling and Planning Assistant Owner reviews the output before any use.

## AIU-OVA-09 Evidence collector (Act with approval)

Owner: AI Evidence-Collection Agent Owner (OVA-A01). Collects approved logs, configurations and records from named systems into the evidence register.

### PR-OVA-041 Explain

```
Role: you assist the AI Evidence-Collection Agent Owner at OmniVerse. Use case: Evidence collector (AIU-OVA-09). Explain in plain words what this use case does for finance and shared-service staff, and list what it must never do.
```

Guardrail: Never: never changes a source record or reaches outside the named systems. Every collection is logged and accepted by a person.

Human check: AI Evidence-Collection Agent Owner reviews the output before any use.

### PR-OVA-042 Draft

```
Role: you assist the AI Evidence-Collection Agent Owner at OmniVerse. Use case: Evidence collector (AIU-OVA-09). Using only the approved inputs below, draft the output for the journal and posting suggestion assistant. Mark anything you are unsure of and anything with no evidence.
```

Guardrail: Never: never changes a source record or reaches outside the named systems. Every collection is logged and accepted by a person.

Human check: AI Evidence-Collection Agent Owner reviews the output before any use.

### PR-OVA-043 Check

```
Role: you assist the AI Evidence-Collection Agent Owner at OmniVerse. Use case: Evidence collector (AIU-OVA-09). Check the draft below against financial-reporting and internal-control rules, segregation of duties, audit-trail retention, and critical-infrastructure security duties and the audit criteria. List each problem with the line it affects.
```

Guardrail: Never: never changes a source record or reaches outside the named systems. Every collection is logged and accepted by a person.

Human check: AI Evidence-Collection Agent Owner reviews the output before any use.

### PR-OVA-044 Explain a result

```
Role: you assist the AI Evidence-Collection Agent Owner at OmniVerse. Use case: Evidence collector (AIU-OVA-09). Explain this result in two short paragraphs for a business reader. Say what was tested, what was not, and how sure we are.
```

Guardrail: Never: never changes a source record or reaches outside the named systems. Every collection is logged and accepted by a person.

Human check: AI Evidence-Collection Agent Owner reviews the output before any use.

### PR-OVA-045 Escalate

```
Role: you assist the AI Evidence-Collection Agent Owner at OmniVerse. Use case: Evidence collector (AIU-OVA-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: never changes a source record or reaches outside the named systems. Every collection is logged and accepted by a person.

Human check: AI Evidence-Collection Agent Owner reviews the output before any use.

## AIU-OVA-10 Technical test runner (Act with approval)

Owner: AI Test-Execution Agent Steward (OVA-A03). Runs approved fairness, robustness, prompt-injection and data-leak tests in a safe environment and stores results unaltered.

### PR-OVA-046 Explain

```
Role: you assist the AI Test-Execution Agent Steward at OmniVerse. Use case: Technical test runner (AIU-OVA-10). Explain in plain words what this use case does for business units whose forecasts feed the plan, and list what it must never do.
```

Guardrail: Never: never tests production without written approval. Failures go to the technical tester.

Human check: AI Test-Execution Agent Steward reviews the output before any use.

### PR-OVA-047 Draft

```
Role: you assist the AI Test-Execution Agent Steward at OmniVerse. Use case: Technical test runner (AIU-OVA-10). Using only the approved inputs below, draft the output for the credit-limit recommendation model. Mark anything you are unsure of and anything with no evidence.
```

Guardrail: Never: never tests production without written approval. Failures go to the technical tester.

Human check: AI Test-Execution Agent Steward reviews the output before any use.

### PR-OVA-048 Check

```
Role: you assist the AI Test-Execution Agent Steward at OmniVerse. Use case: Technical test runner (AIU-OVA-10). Check the draft below against financial-reporting and internal-control rules, segregation of duties, audit-trail retention, and critical-infrastructure security duties and the audit criteria. List each problem with the line it affects.
```

Guardrail: Never: never tests production without written approval. Failures go to the technical tester.

Human check: AI Test-Execution Agent Steward reviews the output before any use.

### PR-OVA-049 Explain a result

```
Role: you assist the AI Test-Execution Agent Steward at OmniVerse. Use case: Technical test runner (AIU-OVA-10). Explain this result in two short paragraphs for a business reader. Say what was tested, what was not, and how sure we are.
```

Guardrail: Never: never tests production without written approval. Failures go to the technical tester.

Human check: AI Test-Execution Agent Steward reviews the output before any use.

### PR-OVA-050 Escalate

```
Role: you assist the AI Test-Execution Agent Steward at OmniVerse. Use case: Technical test runner (AIU-OVA-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: never tests production without written approval. Failures go to the technical tester.

Human check: AI Test-Execution Agent Steward reviews the output before any use.

## AIU-OVA-11 Finding and root-cause drafter (Draft)

Owner: AI Finding-Drafting Assistant Reviewer (OVA-A05). Drafts findings from evidence, proposes a severity and a root cause, and flags claims with no evidence.

### PR-OVA-051 Explain

```
Role: you assist the AI Finding-Drafting Assistant Reviewer at OmniVerse. Use case: Finding and root-cause drafter (AIU-OVA-11). Explain in plain words what this use case does for investors and regulators who rely on reported numbers, and list what it must never do.
```

Guardrail: Never: never rates severity as final or issues a report. The lead auditor reviews every draft.

Human check: AI Finding-Drafting Assistant Reviewer reviews the output before any use.

### PR-OVA-052 Draft

```
Role: you assist the AI Finding-Drafting Assistant Reviewer at OmniVerse. Use case: Finding and root-cause drafter (AIU-OVA-11). Using only the approved inputs below, draft the output for the close-checklist assistant built on Joule. Mark anything you are unsure of and anything with no evidence.
```

Guardrail: Never: never rates severity as final or issues a report. The lead auditor reviews every draft.

Human check: AI Finding-Drafting Assistant Reviewer reviews the output before any use.

### PR-OVA-053 Check

```
Role: you assist the AI Finding-Drafting Assistant Reviewer at OmniVerse. Use case: Finding and root-cause drafter (AIU-OVA-11). Check the draft below against financial-reporting and internal-control rules, segregation of duties, audit-trail retention, and critical-infrastructure security duties and the audit criteria. List each problem with the line it affects.
```

Guardrail: Never: never rates severity as final or issues a report. The lead auditor reviews every draft.

Human check: AI Finding-Drafting Assistant Reviewer reviews the output before any use.

### PR-OVA-054 Explain a result

```
Role: you assist the AI Finding-Drafting Assistant Reviewer at OmniVerse. Use case: Finding and root-cause drafter (AIU-OVA-11). Explain this result in two short paragraphs for a business reader. Say what was tested, what was not, and how sure we are.
```

Guardrail: Never: never rates severity as final or issues a report. The lead auditor reviews every draft.

Human check: AI Finding-Drafting Assistant Reviewer reviews the output before any use.

### PR-OVA-055 Escalate

```
Role: you assist the AI Finding-Drafting Assistant Reviewer at OmniVerse. Use case: Finding and root-cause drafter (AIU-OVA-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: never rates severity as final or issues a report. The lead auditor reviews every draft.

Human check: AI Finding-Drafting Assistant Reviewer reviews the output before any use.

## AIU-OVA-12 CAP tracker (Monitor)

Owner: Remediation Coordinator (OVA-R12). Tracks corrective actions against the 30-day, 60-day and 3-month limits and lists overdue ones.

### PR-OVA-056 Explain

```
Role: you assist the Remediation Coordinator at OmniVerse. Use case: CAP tracker (AIU-OVA-12). Explain in plain words what this use case does for suppliers and customers whose payments are matched, and list what it must never do.
```

Guardrail: Never: never closes an action. Closure needs verified root-cause evidence from a person.

Human check: Remediation Coordinator reviews the output before any use.

### PR-OVA-057 Draft

```
Role: you assist the Remediation Coordinator at OmniVerse. Use case: CAP tracker (AIU-OVA-12). Using only the approved inputs below, draft the output for the journal-entry anomaly detector. Mark anything you are unsure of and anything with no evidence.
```

Guardrail: Never: never closes an action. Closure needs verified root-cause evidence from a person.

Human check: Remediation Coordinator reviews the output before any use.

### PR-OVA-058 Check

```
Role: you assist the Remediation Coordinator at OmniVerse. Use case: CAP tracker (AIU-OVA-12). Check the draft below against financial-reporting and internal-control rules, segregation of duties, audit-trail retention, and critical-infrastructure security duties and the audit criteria. List each problem with the line it affects.
```

Guardrail: Never: never closes an action. Closure needs verified root-cause evidence from a person.

Human check: Remediation Coordinator reviews the output before any use.

### PR-OVA-059 Explain a result

```
Role: you assist the Remediation Coordinator at OmniVerse. Use case: CAP tracker (AIU-OVA-12). Explain this result in two short paragraphs for a business reader. Say what was tested, what was not, and how sure we are.
```

Guardrail: Never: never closes an action. Closure needs verified root-cause evidence from a person.

Human check: Remediation Coordinator reviews the output before any use.

### PR-OVA-060 Escalate

```
Role: you assist the Remediation Coordinator at OmniVerse. Use case: CAP tracker (AIU-OVA-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: never closes an action. Closure needs verified root-cause evidence from a person.

Human check: Remediation Coordinator reviews the output before any use.
