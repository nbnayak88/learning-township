# OmniVibe AI prompt library (CRM11)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVC-01 AI Use Intake Reviewer (Recommend)

Owner: AI Product Owner for Customer Process (OVC-R02). Scores each proposed AI use for value, risk and data readiness with the reasons, for the owner to accept.

### PR-OVC-001 Explain

```
Role: you assist the AI Product Owner for Customer Process at OmniVibe. Use case: AI Use Intake Reviewer (AIU-OVC-01). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: approve or fund a use. Suggestions only; the owner decides.

Human check: AI Product Owner for Customer Process reviews the output before any use.

### PR-OVC-002 Draft

```
Role: you assist the AI Product Owner for Customer Process at OmniVibe. Use case: AI Use Intake Reviewer (AIU-OVC-01). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: approve or fund a use. Suggestions only; the owner decides.

Human check: AI Product Owner for Customer Process reviews the output before any use.

### PR-OVC-003 Check

```
Role: you assist the AI Product Owner for Customer Process at OmniVibe. Use case: AI Use Intake Reviewer (AIU-OVC-01). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: approve or fund a use. Suggestions only; the owner decides.

Human check: AI Product Owner for Customer Process reviews the output before any use.

### PR-OVC-004 Explain a result

```
Role: you assist the AI Product Owner for Customer Process at OmniVibe. Use case: AI Use Intake Reviewer (AIU-OVC-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve or fund a use. Suggestions only; the owner decides.

Human check: AI Product Owner for Customer Process reviews the output before any use.

### PR-OVC-005 Escalate

```
Role: you assist the AI Product Owner for Customer Process at OmniVibe. Use case: AI Use Intake Reviewer (AIU-OVC-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve or fund a use. Suggestions only; the owner decides.

Human check: AI Product Owner for Customer Process reviews the output before any use.

## AIU-OVC-02 Context Source Checker (Monitor)

Owner: AI Data and Context Steward (OVC-R07). Checks that agents read only approved, current sources and reports stale or unapproved ones.

### PR-OVC-006 Explain

```
Role: you assist the AI Data and Context Steward at OmniVibe. Use case: Context Source Checker (AIU-OVC-02). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: change a source or a record. Read-only; findings go to the steward.

Human check: AI Data and Context Steward reviews the output before any use.

### PR-OVC-007 Draft

```
Role: you assist the AI Data and Context Steward at OmniVibe. Use case: Context Source Checker (AIU-OVC-02). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: change a source or a record. Read-only; findings go to the steward.

Human check: AI Data and Context Steward reviews the output before any use.

### PR-OVC-008 Check

```
Role: you assist the AI Data and Context Steward at OmniVibe. Use case: Context Source Checker (AIU-OVC-02). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: change a source or a record. Read-only; findings go to the steward.

Human check: AI Data and Context Steward reviews the output before any use.

### PR-OVC-009 Explain a result

```
Role: you assist the AI Data and Context Steward at OmniVibe. Use case: Context Source Checker (AIU-OVC-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a source or a record. Read-only; findings go to the steward.

Human check: AI Data and Context Steward reviews the output before any use.

### PR-OVC-010 Escalate

```
Role: you assist the AI Data and Context Steward at OmniVibe. Use case: Context Source Checker (AIU-OVC-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a source or a record. Read-only; findings go to the steward.

Human check: AI Data and Context Steward reviews the output before any use.

## AIU-OVC-03 Answer Citation Monitor (Monitor)

Owner: AI Assistant Experience Steward (OVC-A02). Checks that assistant answers cite approved content and reports answers without a source.

### PR-OVC-011 Explain

```
Role: you assist the AI Assistant Experience Steward at OmniVibe. Use case: Answer Citation Monitor (AIU-OVC-03). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: edit an answer or content. Read-only; findings go to the steward.

Human check: AI Assistant Experience Steward reviews the output before any use.

### PR-OVC-012 Draft

```
Role: you assist the AI Assistant Experience Steward at OmniVibe. Use case: Answer Citation Monitor (AIU-OVC-03). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: edit an answer or content. Read-only; findings go to the steward.

Human check: AI Assistant Experience Steward reviews the output before any use.

### PR-OVC-013 Check

```
Role: you assist the AI Assistant Experience Steward at OmniVibe. Use case: Answer Citation Monitor (AIU-OVC-03). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: edit an answer or content. Read-only; findings go to the steward.

Human check: AI Assistant Experience Steward reviews the output before any use.

### PR-OVC-014 Explain a result

```
Role: you assist the AI Assistant Experience Steward at OmniVibe. Use case: Answer Citation Monitor (AIU-OVC-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit an answer or content. Read-only; findings go to the steward.

Human check: AI Assistant Experience Steward reviews the output before any use.

### PR-OVC-015 Escalate

```
Role: you assist the AI Assistant Experience Steward at OmniVibe. Use case: Answer Citation Monitor (AIU-OVC-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit an answer or content. Read-only; findings go to the steward.

Human check: AI Assistant Experience Steward reviews the output before any use.

## AIU-OVC-04 Agent Scope Reviewer (Monitor)

Owner: Joule Studio Builder (OVC-R06). Compares each agent's actions with its written scope and reports differences.

### PR-OVC-016 Explain

```
Role: you assist the Joule Studio Builder at OmniVibe. Use case: Agent Scope Reviewer (AIU-OVC-04). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: change an agent. Read-only; findings go to the builder.

Human check: Joule Studio Builder reviews the output before any use.

### PR-OVC-017 Draft

```
Role: you assist the Joule Studio Builder at OmniVibe. Use case: Agent Scope Reviewer (AIU-OVC-04). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: change an agent. Read-only; findings go to the builder.

Human check: Joule Studio Builder reviews the output before any use.

### PR-OVC-018 Check

```
Role: you assist the Joule Studio Builder at OmniVibe. Use case: Agent Scope Reviewer (AIU-OVC-04). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: change an agent. Read-only; findings go to the builder.

Human check: Joule Studio Builder reviews the output before any use.

### PR-OVC-019 Explain a result

```
Role: you assist the Joule Studio Builder at OmniVibe. Use case: Agent Scope Reviewer (AIU-OVC-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change an agent. Read-only; findings go to the builder.

Human check: Joule Studio Builder reviews the output before any use.

### PR-OVC-020 Escalate

```
Role: you assist the Joule Studio Builder at OmniVibe. Use case: Agent Scope Reviewer (AIU-OVC-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change an agent. Read-only; findings go to the builder.

Human check: Joule Studio Builder reviews the output before any use.

## AIU-OVC-05 Account Brief Drafter (Draft)

Owner: Business Process Owner for Sales (OVC-R03). Drafts an account brief from approved records for a seller to check.

### PR-OVC-021 Explain

```
Role: you assist the Business Process Owner for Sales at OmniVibe. Use case: Account Brief Drafter (AIU-OVC-05). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: contact a customer or change a record. Uses supplied records only; the seller reviews.

Human check: Business Process Owner for Sales reviews the output before any use.

### PR-OVC-022 Draft

```
Role: you assist the Business Process Owner for Sales at OmniVibe. Use case: Account Brief Drafter (AIU-OVC-05). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: contact a customer or change a record. Uses supplied records only; the seller reviews.

Human check: Business Process Owner for Sales reviews the output before any use.

### PR-OVC-023 Check

```
Role: you assist the Business Process Owner for Sales at OmniVibe. Use case: Account Brief Drafter (AIU-OVC-05). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: contact a customer or change a record. Uses supplied records only; the seller reviews.

Human check: Business Process Owner for Sales reviews the output before any use.

### PR-OVC-024 Explain a result

```
Role: you assist the Business Process Owner for Sales at OmniVibe. Use case: Account Brief Drafter (AIU-OVC-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: contact a customer or change a record. Uses supplied records only; the seller reviews.

Human check: Business Process Owner for Sales reviews the output before any use.

### PR-OVC-025 Escalate

```
Role: you assist the Business Process Owner for Sales at OmniVibe. Use case: Account Brief Drafter (AIU-OVC-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact a customer or change a record. Uses supplied records only; the seller reviews.

Human check: Business Process Owner for Sales reviews the output before any use.

## AIU-OVC-06 Case Reply Drafter (Draft)

Owner: Business Process Owner for Service (OVC-R04). Drafts a reply from approved articles for a service agent to check.

### PR-OVC-026 Explain

```
Role: you assist the Business Process Owner for Service at OmniVibe. Use case: Case Reply Drafter (AIU-OVC-06). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: Business Process Owner for Service reviews the output before any use.

### PR-OVC-027 Draft

```
Role: you assist the Business Process Owner for Service at OmniVibe. Use case: Case Reply Drafter (AIU-OVC-06). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: Business Process Owner for Service reviews the output before any use.

### PR-OVC-028 Check

```
Role: you assist the Business Process Owner for Service at OmniVibe. Use case: Case Reply Drafter (AIU-OVC-06). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: Business Process Owner for Service reviews the output before any use.

### PR-OVC-029 Explain a result

```
Role: you assist the Business Process Owner for Service at OmniVibe. Use case: Case Reply Drafter (AIU-OVC-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: Business Process Owner for Service reviews the output before any use.

### PR-OVC-030 Escalate

```
Role: you assist the Business Process Owner for Service at OmniVibe. Use case: Case Reply Drafter (AIU-OVC-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: Business Process Owner for Service reviews the output before any use.

## AIU-OVC-07 Price Exception Advisor (Recommend)

Owner: Business Process Owner for Commerce (OVC-R05). Suggests whether a price exception fits written limits, with the margin effect, for an approver.

### PR-OVC-031 Explain

```
Role: you assist the Business Process Owner for Commerce at OmniVibe. Use case: Price Exception Advisor (AIU-OVC-07). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: approve a price exception. Reads price and margin data; the approver decides.

Human check: Business Process Owner for Commerce reviews the output before any use.

### PR-OVC-032 Draft

```
Role: you assist the Business Process Owner for Commerce at OmniVibe. Use case: Price Exception Advisor (AIU-OVC-07). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: approve a price exception. Reads price and margin data; the approver decides.

Human check: Business Process Owner for Commerce reviews the output before any use.

### PR-OVC-033 Check

```
Role: you assist the Business Process Owner for Commerce at OmniVibe. Use case: Price Exception Advisor (AIU-OVC-07). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: approve a price exception. Reads price and margin data; the approver decides.

Human check: Business Process Owner for Commerce reviews the output before any use.

### PR-OVC-034 Explain a result

```
Role: you assist the Business Process Owner for Commerce at OmniVibe. Use case: Price Exception Advisor (AIU-OVC-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve a price exception. Reads price and margin data; the approver decides.

Human check: Business Process Owner for Commerce reviews the output before any use.

### PR-OVC-035 Escalate

```
Role: you assist the Business Process Owner for Commerce at OmniVibe. Use case: Price Exception Advisor (AIU-OVC-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a price exception. Reads price and margin data; the approver decides.

Human check: Business Process Owner for Commerce reviews the output before any use.

## AIU-OVC-08 Approval Queue Monitor (Monitor)

Owner: AI Customer Agent Owner (OVC-A01). Watches agent actions waiting for approval and flags those near their limit.

### PR-OVC-036 Explain

```
Role: you assist the AI Customer Agent Owner at OmniVibe. Use case: Approval Queue Monitor (AIU-OVC-08). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: approve or change an action. Read-only; flags go to the agent owner.

Human check: AI Customer Agent Owner reviews the output before any use.

### PR-OVC-037 Draft

```
Role: you assist the AI Customer Agent Owner at OmniVibe. Use case: Approval Queue Monitor (AIU-OVC-08). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: approve or change an action. Read-only; flags go to the agent owner.

Human check: AI Customer Agent Owner reviews the output before any use.

### PR-OVC-038 Check

```
Role: you assist the AI Customer Agent Owner at OmniVibe. Use case: Approval Queue Monitor (AIU-OVC-08). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: approve or change an action. Read-only; flags go to the agent owner.

Human check: AI Customer Agent Owner reviews the output before any use.

### PR-OVC-039 Explain a result

```
Role: you assist the AI Customer Agent Owner at OmniVibe. Use case: Approval Queue Monitor (AIU-OVC-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve or change an action. Read-only; flags go to the agent owner.

Human check: AI Customer Agent Owner reviews the output before any use.

### PR-OVC-040 Escalate

```
Role: you assist the AI Customer Agent Owner at OmniVibe. Use case: Approval Queue Monitor (AIU-OVC-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve or change an action. Read-only; flags go to the agent owner.

Human check: AI Customer Agent Owner reviews the output before any use.

## AIU-OVC-09 Evaluation Set Maintainer (Draft)

Owner: AI Evaluation and Red-Team Owner (OVC-A04). Drafts new test cases from real exceptions for the owner to check.

### PR-OVC-041 Explain

```
Role: you assist the AI Evaluation and Red-Team Owner at OmniVibe. Use case: Evaluation Set Maintainer (AIU-OVC-09). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: change a release decision. Uses supplied cases only; the owner reviews.

Human check: AI Evaluation and Red-Team Owner reviews the output before any use.

### PR-OVC-042 Draft

```
Role: you assist the AI Evaluation and Red-Team Owner at OmniVibe. Use case: Evaluation Set Maintainer (AIU-OVC-09). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: change a release decision. Uses supplied cases only; the owner reviews.

Human check: AI Evaluation and Red-Team Owner reviews the output before any use.

### PR-OVC-043 Check

```
Role: you assist the AI Evaluation and Red-Team Owner at OmniVibe. Use case: Evaluation Set Maintainer (AIU-OVC-09). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: change a release decision. Uses supplied cases only; the owner reviews.

Human check: AI Evaluation and Red-Team Owner reviews the output before any use.

### PR-OVC-044 Explain a result

```
Role: you assist the AI Evaluation and Red-Team Owner at OmniVibe. Use case: Evaluation Set Maintainer (AIU-OVC-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a release decision. Uses supplied cases only; the owner reviews.

Human check: AI Evaluation and Red-Team Owner reviews the output before any use.

### PR-OVC-045 Escalate

```
Role: you assist the AI Evaluation and Red-Team Owner at OmniVibe. Use case: Evaluation Set Maintainer (AIU-OVC-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a release decision. Uses supplied cases only; the owner reviews.

Human check: AI Evaluation and Red-Team Owner reviews the output before any use.

## AIU-OVC-10 Drift and Incident Monitor (Monitor)

Owner: AI Quality and Evaluation Lead (OVC-R08). Watches AI results against outcomes and flags drift and incidents.

### PR-OVC-046 Explain

```
Role: you assist the AI Quality and Evaluation Lead at OmniVibe. Use case: Drift and Incident Monitor (AIU-OVC-10). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: pause or retrain an agent. Read-only; flags go to the quality lead.

Human check: AI Quality and Evaluation Lead reviews the output before any use.

### PR-OVC-047 Draft

```
Role: you assist the AI Quality and Evaluation Lead at OmniVibe. Use case: Drift and Incident Monitor (AIU-OVC-10). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: pause or retrain an agent. Read-only; flags go to the quality lead.

Human check: AI Quality and Evaluation Lead reviews the output before any use.

### PR-OVC-048 Check

```
Role: you assist the AI Quality and Evaluation Lead at OmniVibe. Use case: Drift and Incident Monitor (AIU-OVC-10). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: pause or retrain an agent. Read-only; flags go to the quality lead.

Human check: AI Quality and Evaluation Lead reviews the output before any use.

### PR-OVC-049 Explain a result

```
Role: you assist the AI Quality and Evaluation Lead at OmniVibe. Use case: Drift and Incident Monitor (AIU-OVC-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: pause or retrain an agent. Read-only; flags go to the quality lead.

Human check: AI Quality and Evaluation Lead reviews the output before any use.

### PR-OVC-050 Escalate

```
Role: you assist the AI Quality and Evaluation Lead at OmniVibe. Use case: Drift and Incident Monitor (AIU-OVC-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: pause or retrain an agent. Read-only; flags go to the quality lead.

Human check: AI Quality and Evaluation Lead reviews the output before any use.

## AIU-OVC-11 Prompt Data Leak Monitor (Monitor)

Owner: AI Security and Access Lead (OVC-R09). Scans prompts and logs for personal data outside the allowed classes and reports them.

### PR-OVC-051 Explain

```
Role: you assist the AI Security and Access Lead at OmniVibe. Use case: Prompt Data Leak Monitor (AIU-OVC-11). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: delete or edit logs. Read-only; findings go to the security lead.

Human check: AI Security and Access Lead reviews the output before any use.

### PR-OVC-052 Draft

```
Role: you assist the AI Security and Access Lead at OmniVibe. Use case: Prompt Data Leak Monitor (AIU-OVC-11). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: delete or edit logs. Read-only; findings go to the security lead.

Human check: AI Security and Access Lead reviews the output before any use.

### PR-OVC-053 Check

```
Role: you assist the AI Security and Access Lead at OmniVibe. Use case: Prompt Data Leak Monitor (AIU-OVC-11). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: delete or edit logs. Read-only; findings go to the security lead.

Human check: AI Security and Access Lead reviews the output before any use.

### PR-OVC-054 Explain a result

```
Role: you assist the AI Security and Access Lead at OmniVibe. Use case: Prompt Data Leak Monitor (AIU-OVC-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: delete or edit logs. Read-only; findings go to the security lead.

Human check: AI Security and Access Lead reviews the output before any use.

### PR-OVC-055 Escalate

```
Role: you assist the AI Security and Access Lead at OmniVibe. Use case: Prompt Data Leak Monitor (AIU-OVC-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: delete or edit logs. Read-only; findings go to the security lead.

Human check: AI Security and Access Lead reviews the output before any use.

## AIU-OVC-12 Fairness and Feature Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OVC-A05). Checks whether AI uses treat customer groups unevenly and reports findings.

### PR-OVC-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Feature Auditor (AIU-OVC-12). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: change a use or a rule. Reports to the owner; never edits agents.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Feature Auditor (AIU-OVC-12). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: change a use or a rule. Reports to the owner; never edits agents.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Feature Auditor (AIU-OVC-12). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: change a use or a rule. Reports to the owner; never edits agents.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Feature Auditor (AIU-OVC-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a use or a rule. Reports to the owner; never edits agents.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Feature Auditor (AIU-OVC-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a use or a rule. Reports to the owner; never edits agents.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
