# OmniCapital AI prompt library (CRM11)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OCF-01 AI Use Intake Reviewer (Recommend)

Owner: AI Product Owner for Customer Process (OCF-R02). Scores each proposed AI use for value, risk and data readiness with the reasons, for the owner to accept.

### PR-OCF-001 Explain

```
Role: you assist the AI Product Owner for Customer Process at OmniCapital. Use case: AI Use Intake Reviewer (AIU-OCF-01). Explain in plain words what this use case does for small-business account holders, and list what it must never do.
```

Guardrail: Never: approve or fund a use. Suggestions only; the owner decides.

Human check: AI Product Owner for Customer Process reviews the output before any use.

### PR-OCF-002 Draft

```
Role: you assist the AI Product Owner for Customer Process at OmniCapital. Use case: AI Use Intake Reviewer (AIU-OCF-01). Using only the approved inputs below, draft the output for wealth and insurance clients about insurance renewal and cover reviews. Mark anything you are unsure of.
```

Guardrail: Never: approve or fund a use. Suggestions only; the owner decides.

Human check: AI Product Owner for Customer Process reviews the output before any use.

### PR-OCF-003 Check

```
Role: you assist the AI Product Owner for Customer Process at OmniCapital. Use case: AI Use Intake Reviewer (AIU-OCF-01). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: approve or fund a use. Suggestions only; the owner decides.

Human check: AI Product Owner for Customer Process reviews the output before any use.

### PR-OCF-004 Explain a result

```
Role: you assist the AI Product Owner for Customer Process at OmniCapital. Use case: AI Use Intake Reviewer (AIU-OCF-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve or fund a use. Suggestions only; the owner decides.

Human check: AI Product Owner for Customer Process reviews the output before any use.

### PR-OCF-005 Escalate

```
Role: you assist the AI Product Owner for Customer Process at OmniCapital. Use case: AI Use Intake Reviewer (AIU-OCF-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve or fund a use. Suggestions only; the owner decides.

Human check: AI Product Owner for Customer Process reviews the output before any use.

## AIU-OCF-02 Context Source Checker (Monitor)

Owner: AI Data and Context Steward (OCF-R07). Checks that agents read only approved, current sources and reports stale or unapproved ones.

### PR-OCF-006 Explain

```
Role: you assist the AI Data and Context Steward at OmniCapital. Use case: Context Source Checker (AIU-OCF-02). Explain in plain words what this use case does for retail banking customers, and list what it must never do.
```

Guardrail: Never: change a source or a record. Read-only; findings go to the steward.

Human check: AI Data and Context Steward reviews the output before any use.

### PR-OCF-007 Draft

```
Role: you assist the AI Data and Context Steward at OmniCapital. Use case: Context Source Checker (AIU-OCF-02). Using only the approved inputs below, draft the output for small-business account holders about card and payment features. Mark anything you are unsure of.
```

Guardrail: Never: change a source or a record. Read-only; findings go to the steward.

Human check: AI Data and Context Steward reviews the output before any use.

### PR-OCF-008 Check

```
Role: you assist the AI Data and Context Steward at OmniCapital. Use case: Context Source Checker (AIU-OCF-02). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: change a source or a record. Read-only; findings go to the steward.

Human check: AI Data and Context Steward reviews the output before any use.

### PR-OCF-009 Explain a result

```
Role: you assist the AI Data and Context Steward at OmniCapital. Use case: Context Source Checker (AIU-OCF-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a source or a record. Read-only; findings go to the steward.

Human check: AI Data and Context Steward reviews the output before any use.

### PR-OCF-010 Escalate

```
Role: you assist the AI Data and Context Steward at OmniCapital. Use case: Context Source Checker (AIU-OCF-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a source or a record. Read-only; findings go to the steward.

Human check: AI Data and Context Steward reviews the output before any use.

## AIU-OCF-03 Answer Citation Monitor (Monitor)

Owner: AI Assistant Experience Steward (OCF-A02). Checks that assistant answers cite approved content and reports answers without a source.

### PR-OCF-011 Explain

```
Role: you assist the AI Assistant Experience Steward at OmniCapital. Use case: Answer Citation Monitor (AIU-OCF-03). Explain in plain words what this use case does for wealth and insurance clients, and list what it must never do.
```

Guardrail: Never: edit an answer or content. Read-only; findings go to the steward.

Human check: AI Assistant Experience Steward reviews the output before any use.

### PR-OCF-012 Draft

```
Role: you assist the AI Assistant Experience Steward at OmniCapital. Use case: Answer Citation Monitor (AIU-OCF-03). Using only the approved inputs below, draft the output for retail banking customers about savings and deposit offers. Mark anything you are unsure of.
```

Guardrail: Never: edit an answer or content. Read-only; findings go to the steward.

Human check: AI Assistant Experience Steward reviews the output before any use.

### PR-OCF-013 Check

```
Role: you assist the AI Assistant Experience Steward at OmniCapital. Use case: Answer Citation Monitor (AIU-OCF-03). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: edit an answer or content. Read-only; findings go to the steward.

Human check: AI Assistant Experience Steward reviews the output before any use.

### PR-OCF-014 Explain a result

```
Role: you assist the AI Assistant Experience Steward at OmniCapital. Use case: Answer Citation Monitor (AIU-OCF-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit an answer or content. Read-only; findings go to the steward.

Human check: AI Assistant Experience Steward reviews the output before any use.

### PR-OCF-015 Escalate

```
Role: you assist the AI Assistant Experience Steward at OmniCapital. Use case: Answer Citation Monitor (AIU-OCF-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit an answer or content. Read-only; findings go to the steward.

Human check: AI Assistant Experience Steward reviews the output before any use.

## AIU-OCF-04 Agent Scope Reviewer (Monitor)

Owner: Joule Studio Builder (OCF-R06). Compares each agent's actions with its written scope and reports differences.

### PR-OCF-016 Explain

```
Role: you assist the Joule Studio Builder at OmniCapital. Use case: Agent Scope Reviewer (AIU-OCF-04). Explain in plain words what this use case does for small-business account holders, and list what it must never do.
```

Guardrail: Never: change an agent. Read-only; findings go to the builder.

Human check: Joule Studio Builder reviews the output before any use.

### PR-OCF-017 Draft

```
Role: you assist the Joule Studio Builder at OmniCapital. Use case: Agent Scope Reviewer (AIU-OCF-04). Using only the approved inputs below, draft the output for wealth and insurance clients about insurance renewal and cover reviews. Mark anything you are unsure of.
```

Guardrail: Never: change an agent. Read-only; findings go to the builder.

Human check: Joule Studio Builder reviews the output before any use.

### PR-OCF-018 Check

```
Role: you assist the Joule Studio Builder at OmniCapital. Use case: Agent Scope Reviewer (AIU-OCF-04). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: change an agent. Read-only; findings go to the builder.

Human check: Joule Studio Builder reviews the output before any use.

### PR-OCF-019 Explain a result

```
Role: you assist the Joule Studio Builder at OmniCapital. Use case: Agent Scope Reviewer (AIU-OCF-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change an agent. Read-only; findings go to the builder.

Human check: Joule Studio Builder reviews the output before any use.

### PR-OCF-020 Escalate

```
Role: you assist the Joule Studio Builder at OmniCapital. Use case: Agent Scope Reviewer (AIU-OCF-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change an agent. Read-only; findings go to the builder.

Human check: Joule Studio Builder reviews the output before any use.

## AIU-OCF-05 Account Brief Drafter (Draft)

Owner: Business Process Owner for Sales (OCF-R03). Drafts an account brief from approved records for a seller to check.

### PR-OCF-021 Explain

```
Role: you assist the Business Process Owner for Sales at OmniCapital. Use case: Account Brief Drafter (AIU-OCF-05). Explain in plain words what this use case does for retail banking customers, and list what it must never do.
```

Guardrail: Never: contact a customer or change a record. Uses supplied records only; the seller reviews.

Human check: Business Process Owner for Sales reviews the output before any use.

### PR-OCF-022 Draft

```
Role: you assist the Business Process Owner for Sales at OmniCapital. Use case: Account Brief Drafter (AIU-OCF-05). Using only the approved inputs below, draft the output for small-business account holders about card and payment features. Mark anything you are unsure of.
```

Guardrail: Never: contact a customer or change a record. Uses supplied records only; the seller reviews.

Human check: Business Process Owner for Sales reviews the output before any use.

### PR-OCF-023 Check

```
Role: you assist the Business Process Owner for Sales at OmniCapital. Use case: Account Brief Drafter (AIU-OCF-05). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: contact a customer or change a record. Uses supplied records only; the seller reviews.

Human check: Business Process Owner for Sales reviews the output before any use.

### PR-OCF-024 Explain a result

```
Role: you assist the Business Process Owner for Sales at OmniCapital. Use case: Account Brief Drafter (AIU-OCF-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: contact a customer or change a record. Uses supplied records only; the seller reviews.

Human check: Business Process Owner for Sales reviews the output before any use.

### PR-OCF-025 Escalate

```
Role: you assist the Business Process Owner for Sales at OmniCapital. Use case: Account Brief Drafter (AIU-OCF-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact a customer or change a record. Uses supplied records only; the seller reviews.

Human check: Business Process Owner for Sales reviews the output before any use.

## AIU-OCF-06 Case Reply Drafter (Draft)

Owner: Business Process Owner for Service (OCF-R04). Drafts a reply from approved articles for a service agent to check.

### PR-OCF-026 Explain

```
Role: you assist the Business Process Owner for Service at OmniCapital. Use case: Case Reply Drafter (AIU-OCF-06). Explain in plain words what this use case does for wealth and insurance clients, and list what it must never do.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: Business Process Owner for Service reviews the output before any use.

### PR-OCF-027 Draft

```
Role: you assist the Business Process Owner for Service at OmniCapital. Use case: Case Reply Drafter (AIU-OCF-06). Using only the approved inputs below, draft the output for retail banking customers about savings and deposit offers. Mark anything you are unsure of.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: Business Process Owner for Service reviews the output before any use.

### PR-OCF-028 Check

```
Role: you assist the Business Process Owner for Service at OmniCapital. Use case: Case Reply Drafter (AIU-OCF-06). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: Business Process Owner for Service reviews the output before any use.

### PR-OCF-029 Explain a result

```
Role: you assist the Business Process Owner for Service at OmniCapital. Use case: Case Reply Drafter (AIU-OCF-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: Business Process Owner for Service reviews the output before any use.

### PR-OCF-030 Escalate

```
Role: you assist the Business Process Owner for Service at OmniCapital. Use case: Case Reply Drafter (AIU-OCF-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: Business Process Owner for Service reviews the output before any use.

## AIU-OCF-07 Price Exception Advisor (Recommend)

Owner: Business Process Owner for Commerce (OCF-R05). Suggests whether a price exception fits written limits, with the margin effect, for an approver.

### PR-OCF-031 Explain

```
Role: you assist the Business Process Owner for Commerce at OmniCapital. Use case: Price Exception Advisor (AIU-OCF-07). Explain in plain words what this use case does for small-business account holders, and list what it must never do.
```

Guardrail: Never: approve a price exception. Reads price and margin data; the approver decides.

Human check: Business Process Owner for Commerce reviews the output before any use.

### PR-OCF-032 Draft

```
Role: you assist the Business Process Owner for Commerce at OmniCapital. Use case: Price Exception Advisor (AIU-OCF-07). Using only the approved inputs below, draft the output for wealth and insurance clients about insurance renewal and cover reviews. Mark anything you are unsure of.
```

Guardrail: Never: approve a price exception. Reads price and margin data; the approver decides.

Human check: Business Process Owner for Commerce reviews the output before any use.

### PR-OCF-033 Check

```
Role: you assist the Business Process Owner for Commerce at OmniCapital. Use case: Price Exception Advisor (AIU-OCF-07). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: approve a price exception. Reads price and margin data; the approver decides.

Human check: Business Process Owner for Commerce reviews the output before any use.

### PR-OCF-034 Explain a result

```
Role: you assist the Business Process Owner for Commerce at OmniCapital. Use case: Price Exception Advisor (AIU-OCF-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve a price exception. Reads price and margin data; the approver decides.

Human check: Business Process Owner for Commerce reviews the output before any use.

### PR-OCF-035 Escalate

```
Role: you assist the Business Process Owner for Commerce at OmniCapital. Use case: Price Exception Advisor (AIU-OCF-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a price exception. Reads price and margin data; the approver decides.

Human check: Business Process Owner for Commerce reviews the output before any use.

## AIU-OCF-08 Approval Queue Monitor (Monitor)

Owner: AI Customer Agent Owner (OCF-A01). Watches agent actions waiting for approval and flags those near their limit.

### PR-OCF-036 Explain

```
Role: you assist the AI Customer Agent Owner at OmniCapital. Use case: Approval Queue Monitor (AIU-OCF-08). Explain in plain words what this use case does for retail banking customers, and list what it must never do.
```

Guardrail: Never: approve or change an action. Read-only; flags go to the agent owner.

Human check: AI Customer Agent Owner reviews the output before any use.

### PR-OCF-037 Draft

```
Role: you assist the AI Customer Agent Owner at OmniCapital. Use case: Approval Queue Monitor (AIU-OCF-08). Using only the approved inputs below, draft the output for small-business account holders about card and payment features. Mark anything you are unsure of.
```

Guardrail: Never: approve or change an action. Read-only; flags go to the agent owner.

Human check: AI Customer Agent Owner reviews the output before any use.

### PR-OCF-038 Check

```
Role: you assist the AI Customer Agent Owner at OmniCapital. Use case: Approval Queue Monitor (AIU-OCF-08). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: approve or change an action. Read-only; flags go to the agent owner.

Human check: AI Customer Agent Owner reviews the output before any use.

### PR-OCF-039 Explain a result

```
Role: you assist the AI Customer Agent Owner at OmniCapital. Use case: Approval Queue Monitor (AIU-OCF-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve or change an action. Read-only; flags go to the agent owner.

Human check: AI Customer Agent Owner reviews the output before any use.

### PR-OCF-040 Escalate

```
Role: you assist the AI Customer Agent Owner at OmniCapital. Use case: Approval Queue Monitor (AIU-OCF-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve or change an action. Read-only; flags go to the agent owner.

Human check: AI Customer Agent Owner reviews the output before any use.

## AIU-OCF-09 Evaluation Set Maintainer (Draft)

Owner: AI Evaluation and Red-Team Owner (OCF-A04). Drafts new test cases from real exceptions for the owner to check.

### PR-OCF-041 Explain

```
Role: you assist the AI Evaluation and Red-Team Owner at OmniCapital. Use case: Evaluation Set Maintainer (AIU-OCF-09). Explain in plain words what this use case does for wealth and insurance clients, and list what it must never do.
```

Guardrail: Never: change a release decision. Uses supplied cases only; the owner reviews.

Human check: AI Evaluation and Red-Team Owner reviews the output before any use.

### PR-OCF-042 Draft

```
Role: you assist the AI Evaluation and Red-Team Owner at OmniCapital. Use case: Evaluation Set Maintainer (AIU-OCF-09). Using only the approved inputs below, draft the output for retail banking customers about savings and deposit offers. Mark anything you are unsure of.
```

Guardrail: Never: change a release decision. Uses supplied cases only; the owner reviews.

Human check: AI Evaluation and Red-Team Owner reviews the output before any use.

### PR-OCF-043 Check

```
Role: you assist the AI Evaluation and Red-Team Owner at OmniCapital. Use case: Evaluation Set Maintainer (AIU-OCF-09). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: change a release decision. Uses supplied cases only; the owner reviews.

Human check: AI Evaluation and Red-Team Owner reviews the output before any use.

### PR-OCF-044 Explain a result

```
Role: you assist the AI Evaluation and Red-Team Owner at OmniCapital. Use case: Evaluation Set Maintainer (AIU-OCF-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a release decision. Uses supplied cases only; the owner reviews.

Human check: AI Evaluation and Red-Team Owner reviews the output before any use.

### PR-OCF-045 Escalate

```
Role: you assist the AI Evaluation and Red-Team Owner at OmniCapital. Use case: Evaluation Set Maintainer (AIU-OCF-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a release decision. Uses supplied cases only; the owner reviews.

Human check: AI Evaluation and Red-Team Owner reviews the output before any use.

## AIU-OCF-10 Drift and Incident Monitor (Monitor)

Owner: AI Quality and Evaluation Lead (OCF-R08). Watches AI results against outcomes and flags drift and incidents.

### PR-OCF-046 Explain

```
Role: you assist the AI Quality and Evaluation Lead at OmniCapital. Use case: Drift and Incident Monitor (AIU-OCF-10). Explain in plain words what this use case does for small-business account holders, and list what it must never do.
```

Guardrail: Never: pause or retrain an agent. Read-only; flags go to the quality lead.

Human check: AI Quality and Evaluation Lead reviews the output before any use.

### PR-OCF-047 Draft

```
Role: you assist the AI Quality and Evaluation Lead at OmniCapital. Use case: Drift and Incident Monitor (AIU-OCF-10). Using only the approved inputs below, draft the output for wealth and insurance clients about insurance renewal and cover reviews. Mark anything you are unsure of.
```

Guardrail: Never: pause or retrain an agent. Read-only; flags go to the quality lead.

Human check: AI Quality and Evaluation Lead reviews the output before any use.

### PR-OCF-048 Check

```
Role: you assist the AI Quality and Evaluation Lead at OmniCapital. Use case: Drift and Incident Monitor (AIU-OCF-10). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: pause or retrain an agent. Read-only; flags go to the quality lead.

Human check: AI Quality and Evaluation Lead reviews the output before any use.

### PR-OCF-049 Explain a result

```
Role: you assist the AI Quality and Evaluation Lead at OmniCapital. Use case: Drift and Incident Monitor (AIU-OCF-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: pause or retrain an agent. Read-only; flags go to the quality lead.

Human check: AI Quality and Evaluation Lead reviews the output before any use.

### PR-OCF-050 Escalate

```
Role: you assist the AI Quality and Evaluation Lead at OmniCapital. Use case: Drift and Incident Monitor (AIU-OCF-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: pause or retrain an agent. Read-only; flags go to the quality lead.

Human check: AI Quality and Evaluation Lead reviews the output before any use.

## AIU-OCF-11 Prompt Data Leak Monitor (Monitor)

Owner: AI Security and Access Lead (OCF-R09). Scans prompts and logs for personal data outside the allowed classes and reports them.

### PR-OCF-051 Explain

```
Role: you assist the AI Security and Access Lead at OmniCapital. Use case: Prompt Data Leak Monitor (AIU-OCF-11). Explain in plain words what this use case does for retail banking customers, and list what it must never do.
```

Guardrail: Never: delete or edit logs. Read-only; findings go to the security lead.

Human check: AI Security and Access Lead reviews the output before any use.

### PR-OCF-052 Draft

```
Role: you assist the AI Security and Access Lead at OmniCapital. Use case: Prompt Data Leak Monitor (AIU-OCF-11). Using only the approved inputs below, draft the output for small-business account holders about card and payment features. Mark anything you are unsure of.
```

Guardrail: Never: delete or edit logs. Read-only; findings go to the security lead.

Human check: AI Security and Access Lead reviews the output before any use.

### PR-OCF-053 Check

```
Role: you assist the AI Security and Access Lead at OmniCapital. Use case: Prompt Data Leak Monitor (AIU-OCF-11). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: delete or edit logs. Read-only; findings go to the security lead.

Human check: AI Security and Access Lead reviews the output before any use.

### PR-OCF-054 Explain a result

```
Role: you assist the AI Security and Access Lead at OmniCapital. Use case: Prompt Data Leak Monitor (AIU-OCF-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: delete or edit logs. Read-only; findings go to the security lead.

Human check: AI Security and Access Lead reviews the output before any use.

### PR-OCF-055 Escalate

```
Role: you assist the AI Security and Access Lead at OmniCapital. Use case: Prompt Data Leak Monitor (AIU-OCF-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: delete or edit logs. Read-only; findings go to the security lead.

Human check: AI Security and Access Lead reviews the output before any use.

## AIU-OCF-12 Fairness and Feature Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OCF-A05). Checks whether AI uses treat customer groups unevenly and reports findings.

### PR-OCF-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Fairness and Feature Auditor (AIU-OCF-12). Explain in plain words what this use case does for wealth and insurance clients, and list what it must never do.
```

Guardrail: Never: change a use or a rule. Reports to the owner; never edits agents.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Fairness and Feature Auditor (AIU-OCF-12). Using only the approved inputs below, draft the output for retail banking customers about savings and deposit offers. Mark anything you are unsure of.
```

Guardrail: Never: change a use or a rule. Reports to the owner; never edits agents.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Fairness and Feature Auditor (AIU-OCF-12). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: change a use or a rule. Reports to the owner; never edits agents.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Fairness and Feature Auditor (AIU-OCF-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a use or a rule. Reports to the owner; never edits agents.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Fairness and Feature Auditor (AIU-OCF-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a use or a rule. Reports to the owner; never edits agents.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
