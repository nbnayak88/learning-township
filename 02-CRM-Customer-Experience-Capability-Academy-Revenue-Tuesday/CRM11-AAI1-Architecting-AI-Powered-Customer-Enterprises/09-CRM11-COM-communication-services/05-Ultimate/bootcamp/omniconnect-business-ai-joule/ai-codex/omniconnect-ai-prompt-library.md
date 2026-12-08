# OmniConnect AI prompt library (CRM11)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OCN-01 AI Use Intake Reviewer (Recommend)

Owner: AI Product Owner for Customer Process (OCN-R02). Scores each proposed AI use for value, risk and data readiness with the reasons, for the owner to accept.

### PR-OCN-001 Explain

```
Role: you assist the AI Product Owner for Customer Process at OmniConnect. Use case: AI Use Intake Reviewer (AIU-OCN-01). Explain in plain words what this use case does for fixed broadband households, and list what it must never do.
```

Guardrail: Never: approve or fund a use. Suggestions only; the owner decides.

Human check: AI Product Owner for Customer Process reviews the output before any use.

### PR-OCN-002 Draft

```
Role: you assist the AI Product Owner for Customer Process at OmniConnect. Use case: AI Use Intake Reviewer (AIU-OCN-01). Using only the approved inputs below, draft the output for enterprise connectivity and media advertisers about device and bundle promotions. Mark anything you are unsure of.
```

Guardrail: Never: approve or fund a use. Suggestions only; the owner decides.

Human check: AI Product Owner for Customer Process reviews the output before any use.

### PR-OCN-003 Check

```
Role: you assist the AI Product Owner for Customer Process at OmniConnect. Use case: AI Use Intake Reviewer (AIU-OCN-01). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: approve or fund a use. Suggestions only; the owner decides.

Human check: AI Product Owner for Customer Process reviews the output before any use.

### PR-OCN-004 Explain a result

```
Role: you assist the AI Product Owner for Customer Process at OmniConnect. Use case: AI Use Intake Reviewer (AIU-OCN-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve or fund a use. Suggestions only; the owner decides.

Human check: AI Product Owner for Customer Process reviews the output before any use.

### PR-OCN-005 Escalate

```
Role: you assist the AI Product Owner for Customer Process at OmniConnect. Use case: AI Use Intake Reviewer (AIU-OCN-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve or fund a use. Suggestions only; the owner decides.

Human check: AI Product Owner for Customer Process reviews the output before any use.

## AIU-OCN-02 Context Source Checker (Monitor)

Owner: AI Data and Context Steward (OCN-R07). Checks that agents read only approved, current sources and reports stale or unapproved ones.

### PR-OCN-006 Explain

```
Role: you assist the AI Data and Context Steward at OmniConnect. Use case: Context Source Checker (AIU-OCN-02). Explain in plain words what this use case does for mobile and 5G subscribers, and list what it must never do.
```

Guardrail: Never: change a source or a record. Read-only; findings go to the steward.

Human check: AI Data and Context Steward reviews the output before any use.

### PR-OCN-007 Draft

```
Role: you assist the AI Data and Context Steward at OmniConnect. Use case: Context Source Checker (AIU-OCN-02). Using only the approved inputs below, draft the output for fixed broadband households about retention and churn-save offers. Mark anything you are unsure of.
```

Guardrail: Never: change a source or a record. Read-only; findings go to the steward.

Human check: AI Data and Context Steward reviews the output before any use.

### PR-OCN-008 Check

```
Role: you assist the AI Data and Context Steward at OmniConnect. Use case: Context Source Checker (AIU-OCN-02). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: change a source or a record. Read-only; findings go to the steward.

Human check: AI Data and Context Steward reviews the output before any use.

### PR-OCN-009 Explain a result

```
Role: you assist the AI Data and Context Steward at OmniConnect. Use case: Context Source Checker (AIU-OCN-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a source or a record. Read-only; findings go to the steward.

Human check: AI Data and Context Steward reviews the output before any use.

### PR-OCN-010 Escalate

```
Role: you assist the AI Data and Context Steward at OmniConnect. Use case: Context Source Checker (AIU-OCN-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a source or a record. Read-only; findings go to the steward.

Human check: AI Data and Context Steward reviews the output before any use.

## AIU-OCN-03 Answer Citation Monitor (Monitor)

Owner: AI Assistant Experience Steward (OCN-A02). Checks that assistant answers cite approved content and reports answers without a source.

### PR-OCN-011 Explain

```
Role: you assist the AI Assistant Experience Steward at OmniConnect. Use case: Answer Citation Monitor (AIU-OCN-03). Explain in plain words what this use case does for enterprise connectivity and media advertisers, and list what it must never do.
```

Guardrail: Never: edit an answer or content. Read-only; findings go to the steward.

Human check: AI Assistant Experience Steward reviews the output before any use.

### PR-OCN-012 Draft

```
Role: you assist the AI Assistant Experience Steward at OmniConnect. Use case: Answer Citation Monitor (AIU-OCN-03). Using only the approved inputs below, draft the output for mobile and 5G subscribers about plan upgrade offers. Mark anything you are unsure of.
```

Guardrail: Never: edit an answer or content. Read-only; findings go to the steward.

Human check: AI Assistant Experience Steward reviews the output before any use.

### PR-OCN-013 Check

```
Role: you assist the AI Assistant Experience Steward at OmniConnect. Use case: Answer Citation Monitor (AIU-OCN-03). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: edit an answer or content. Read-only; findings go to the steward.

Human check: AI Assistant Experience Steward reviews the output before any use.

### PR-OCN-014 Explain a result

```
Role: you assist the AI Assistant Experience Steward at OmniConnect. Use case: Answer Citation Monitor (AIU-OCN-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit an answer or content. Read-only; findings go to the steward.

Human check: AI Assistant Experience Steward reviews the output before any use.

### PR-OCN-015 Escalate

```
Role: you assist the AI Assistant Experience Steward at OmniConnect. Use case: Answer Citation Monitor (AIU-OCN-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit an answer or content. Read-only; findings go to the steward.

Human check: AI Assistant Experience Steward reviews the output before any use.

## AIU-OCN-04 Agent Scope Reviewer (Monitor)

Owner: Joule Studio Builder (OCN-R06). Compares each agent's actions with its written scope and reports differences.

### PR-OCN-016 Explain

```
Role: you assist the Joule Studio Builder at OmniConnect. Use case: Agent Scope Reviewer (AIU-OCN-04). Explain in plain words what this use case does for fixed broadband households, and list what it must never do.
```

Guardrail: Never: change an agent. Read-only; findings go to the builder.

Human check: Joule Studio Builder reviews the output before any use.

### PR-OCN-017 Draft

```
Role: you assist the Joule Studio Builder at OmniConnect. Use case: Agent Scope Reviewer (AIU-OCN-04). Using only the approved inputs below, draft the output for enterprise connectivity and media advertisers about device and bundle promotions. Mark anything you are unsure of.
```

Guardrail: Never: change an agent. Read-only; findings go to the builder.

Human check: Joule Studio Builder reviews the output before any use.

### PR-OCN-018 Check

```
Role: you assist the Joule Studio Builder at OmniConnect. Use case: Agent Scope Reviewer (AIU-OCN-04). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: change an agent. Read-only; findings go to the builder.

Human check: Joule Studio Builder reviews the output before any use.

### PR-OCN-019 Explain a result

```
Role: you assist the Joule Studio Builder at OmniConnect. Use case: Agent Scope Reviewer (AIU-OCN-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change an agent. Read-only; findings go to the builder.

Human check: Joule Studio Builder reviews the output before any use.

### PR-OCN-020 Escalate

```
Role: you assist the Joule Studio Builder at OmniConnect. Use case: Agent Scope Reviewer (AIU-OCN-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change an agent. Read-only; findings go to the builder.

Human check: Joule Studio Builder reviews the output before any use.

## AIU-OCN-05 Account Brief Drafter (Draft)

Owner: Business Process Owner for Sales (OCN-R03). Drafts an account brief from approved records for a seller to check.

### PR-OCN-021 Explain

```
Role: you assist the Business Process Owner for Sales at OmniConnect. Use case: Account Brief Drafter (AIU-OCN-05). Explain in plain words what this use case does for mobile and 5G subscribers, and list what it must never do.
```

Guardrail: Never: contact a customer or change a record. Uses supplied records only; the seller reviews.

Human check: Business Process Owner for Sales reviews the output before any use.

### PR-OCN-022 Draft

```
Role: you assist the Business Process Owner for Sales at OmniConnect. Use case: Account Brief Drafter (AIU-OCN-05). Using only the approved inputs below, draft the output for fixed broadband households about retention and churn-save offers. Mark anything you are unsure of.
```

Guardrail: Never: contact a customer or change a record. Uses supplied records only; the seller reviews.

Human check: Business Process Owner for Sales reviews the output before any use.

### PR-OCN-023 Check

```
Role: you assist the Business Process Owner for Sales at OmniConnect. Use case: Account Brief Drafter (AIU-OCN-05). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: contact a customer or change a record. Uses supplied records only; the seller reviews.

Human check: Business Process Owner for Sales reviews the output before any use.

### PR-OCN-024 Explain a result

```
Role: you assist the Business Process Owner for Sales at OmniConnect. Use case: Account Brief Drafter (AIU-OCN-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: contact a customer or change a record. Uses supplied records only; the seller reviews.

Human check: Business Process Owner for Sales reviews the output before any use.

### PR-OCN-025 Escalate

```
Role: you assist the Business Process Owner for Sales at OmniConnect. Use case: Account Brief Drafter (AIU-OCN-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact a customer or change a record. Uses supplied records only; the seller reviews.

Human check: Business Process Owner for Sales reviews the output before any use.

## AIU-OCN-06 Case Reply Drafter (Draft)

Owner: Business Process Owner for Service (OCN-R04). Drafts a reply from approved articles for a service agent to check.

### PR-OCN-026 Explain

```
Role: you assist the Business Process Owner for Service at OmniConnect. Use case: Case Reply Drafter (AIU-OCN-06). Explain in plain words what this use case does for enterprise connectivity and media advertisers, and list what it must never do.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: Business Process Owner for Service reviews the output before any use.

### PR-OCN-027 Draft

```
Role: you assist the Business Process Owner for Service at OmniConnect. Use case: Case Reply Drafter (AIU-OCN-06). Using only the approved inputs below, draft the output for mobile and 5G subscribers about plan upgrade offers. Mark anything you are unsure of.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: Business Process Owner for Service reviews the output before any use.

### PR-OCN-028 Check

```
Role: you assist the Business Process Owner for Service at OmniConnect. Use case: Case Reply Drafter (AIU-OCN-06). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: Business Process Owner for Service reviews the output before any use.

### PR-OCN-029 Explain a result

```
Role: you assist the Business Process Owner for Service at OmniConnect. Use case: Case Reply Drafter (AIU-OCN-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: Business Process Owner for Service reviews the output before any use.

### PR-OCN-030 Escalate

```
Role: you assist the Business Process Owner for Service at OmniConnect. Use case: Case Reply Drafter (AIU-OCN-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: Business Process Owner for Service reviews the output before any use.

## AIU-OCN-07 Price Exception Advisor (Recommend)

Owner: Business Process Owner for Commerce (OCN-R05). Suggests whether a price exception fits written limits, with the margin effect, for an approver.

### PR-OCN-031 Explain

```
Role: you assist the Business Process Owner for Commerce at OmniConnect. Use case: Price Exception Advisor (AIU-OCN-07). Explain in plain words what this use case does for fixed broadband households, and list what it must never do.
```

Guardrail: Never: approve a price exception. Reads price and margin data; the approver decides.

Human check: Business Process Owner for Commerce reviews the output before any use.

### PR-OCN-032 Draft

```
Role: you assist the Business Process Owner for Commerce at OmniConnect. Use case: Price Exception Advisor (AIU-OCN-07). Using only the approved inputs below, draft the output for enterprise connectivity and media advertisers about device and bundle promotions. Mark anything you are unsure of.
```

Guardrail: Never: approve a price exception. Reads price and margin data; the approver decides.

Human check: Business Process Owner for Commerce reviews the output before any use.

### PR-OCN-033 Check

```
Role: you assist the Business Process Owner for Commerce at OmniConnect. Use case: Price Exception Advisor (AIU-OCN-07). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: approve a price exception. Reads price and margin data; the approver decides.

Human check: Business Process Owner for Commerce reviews the output before any use.

### PR-OCN-034 Explain a result

```
Role: you assist the Business Process Owner for Commerce at OmniConnect. Use case: Price Exception Advisor (AIU-OCN-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve a price exception. Reads price and margin data; the approver decides.

Human check: Business Process Owner for Commerce reviews the output before any use.

### PR-OCN-035 Escalate

```
Role: you assist the Business Process Owner for Commerce at OmniConnect. Use case: Price Exception Advisor (AIU-OCN-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a price exception. Reads price and margin data; the approver decides.

Human check: Business Process Owner for Commerce reviews the output before any use.

## AIU-OCN-08 Approval Queue Monitor (Monitor)

Owner: AI Customer Agent Owner (OCN-A01). Watches agent actions waiting for approval and flags those near their limit.

### PR-OCN-036 Explain

```
Role: you assist the AI Customer Agent Owner at OmniConnect. Use case: Approval Queue Monitor (AIU-OCN-08). Explain in plain words what this use case does for mobile and 5G subscribers, and list what it must never do.
```

Guardrail: Never: approve or change an action. Read-only; flags go to the agent owner.

Human check: AI Customer Agent Owner reviews the output before any use.

### PR-OCN-037 Draft

```
Role: you assist the AI Customer Agent Owner at OmniConnect. Use case: Approval Queue Monitor (AIU-OCN-08). Using only the approved inputs below, draft the output for fixed broadband households about retention and churn-save offers. Mark anything you are unsure of.
```

Guardrail: Never: approve or change an action. Read-only; flags go to the agent owner.

Human check: AI Customer Agent Owner reviews the output before any use.

### PR-OCN-038 Check

```
Role: you assist the AI Customer Agent Owner at OmniConnect. Use case: Approval Queue Monitor (AIU-OCN-08). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: approve or change an action. Read-only; flags go to the agent owner.

Human check: AI Customer Agent Owner reviews the output before any use.

### PR-OCN-039 Explain a result

```
Role: you assist the AI Customer Agent Owner at OmniConnect. Use case: Approval Queue Monitor (AIU-OCN-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve or change an action. Read-only; flags go to the agent owner.

Human check: AI Customer Agent Owner reviews the output before any use.

### PR-OCN-040 Escalate

```
Role: you assist the AI Customer Agent Owner at OmniConnect. Use case: Approval Queue Monitor (AIU-OCN-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve or change an action. Read-only; flags go to the agent owner.

Human check: AI Customer Agent Owner reviews the output before any use.

## AIU-OCN-09 Evaluation Set Maintainer (Draft)

Owner: AI Evaluation and Red-Team Owner (OCN-A04). Drafts new test cases from real exceptions for the owner to check.

### PR-OCN-041 Explain

```
Role: you assist the AI Evaluation and Red-Team Owner at OmniConnect. Use case: Evaluation Set Maintainer (AIU-OCN-09). Explain in plain words what this use case does for enterprise connectivity and media advertisers, and list what it must never do.
```

Guardrail: Never: change a release decision. Uses supplied cases only; the owner reviews.

Human check: AI Evaluation and Red-Team Owner reviews the output before any use.

### PR-OCN-042 Draft

```
Role: you assist the AI Evaluation and Red-Team Owner at OmniConnect. Use case: Evaluation Set Maintainer (AIU-OCN-09). Using only the approved inputs below, draft the output for mobile and 5G subscribers about plan upgrade offers. Mark anything you are unsure of.
```

Guardrail: Never: change a release decision. Uses supplied cases only; the owner reviews.

Human check: AI Evaluation and Red-Team Owner reviews the output before any use.

### PR-OCN-043 Check

```
Role: you assist the AI Evaluation and Red-Team Owner at OmniConnect. Use case: Evaluation Set Maintainer (AIU-OCN-09). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: change a release decision. Uses supplied cases only; the owner reviews.

Human check: AI Evaluation and Red-Team Owner reviews the output before any use.

### PR-OCN-044 Explain a result

```
Role: you assist the AI Evaluation and Red-Team Owner at OmniConnect. Use case: Evaluation Set Maintainer (AIU-OCN-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a release decision. Uses supplied cases only; the owner reviews.

Human check: AI Evaluation and Red-Team Owner reviews the output before any use.

### PR-OCN-045 Escalate

```
Role: you assist the AI Evaluation and Red-Team Owner at OmniConnect. Use case: Evaluation Set Maintainer (AIU-OCN-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a release decision. Uses supplied cases only; the owner reviews.

Human check: AI Evaluation and Red-Team Owner reviews the output before any use.

## AIU-OCN-10 Drift and Incident Monitor (Monitor)

Owner: AI Quality and Evaluation Lead (OCN-R08). Watches AI results against outcomes and flags drift and incidents.

### PR-OCN-046 Explain

```
Role: you assist the AI Quality and Evaluation Lead at OmniConnect. Use case: Drift and Incident Monitor (AIU-OCN-10). Explain in plain words what this use case does for fixed broadband households, and list what it must never do.
```

Guardrail: Never: pause or retrain an agent. Read-only; flags go to the quality lead.

Human check: AI Quality and Evaluation Lead reviews the output before any use.

### PR-OCN-047 Draft

```
Role: you assist the AI Quality and Evaluation Lead at OmniConnect. Use case: Drift and Incident Monitor (AIU-OCN-10). Using only the approved inputs below, draft the output for enterprise connectivity and media advertisers about device and bundle promotions. Mark anything you are unsure of.
```

Guardrail: Never: pause or retrain an agent. Read-only; flags go to the quality lead.

Human check: AI Quality and Evaluation Lead reviews the output before any use.

### PR-OCN-048 Check

```
Role: you assist the AI Quality and Evaluation Lead at OmniConnect. Use case: Drift and Incident Monitor (AIU-OCN-10). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: pause or retrain an agent. Read-only; flags go to the quality lead.

Human check: AI Quality and Evaluation Lead reviews the output before any use.

### PR-OCN-049 Explain a result

```
Role: you assist the AI Quality and Evaluation Lead at OmniConnect. Use case: Drift and Incident Monitor (AIU-OCN-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: pause or retrain an agent. Read-only; flags go to the quality lead.

Human check: AI Quality and Evaluation Lead reviews the output before any use.

### PR-OCN-050 Escalate

```
Role: you assist the AI Quality and Evaluation Lead at OmniConnect. Use case: Drift and Incident Monitor (AIU-OCN-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: pause or retrain an agent. Read-only; flags go to the quality lead.

Human check: AI Quality and Evaluation Lead reviews the output before any use.

## AIU-OCN-11 Prompt Data Leak Monitor (Monitor)

Owner: AI Security and Access Lead (OCN-R09). Scans prompts and logs for personal data outside the allowed classes and reports them.

### PR-OCN-051 Explain

```
Role: you assist the AI Security and Access Lead at OmniConnect. Use case: Prompt Data Leak Monitor (AIU-OCN-11). Explain in plain words what this use case does for mobile and 5G subscribers, and list what it must never do.
```

Guardrail: Never: delete or edit logs. Read-only; findings go to the security lead.

Human check: AI Security and Access Lead reviews the output before any use.

### PR-OCN-052 Draft

```
Role: you assist the AI Security and Access Lead at OmniConnect. Use case: Prompt Data Leak Monitor (AIU-OCN-11). Using only the approved inputs below, draft the output for fixed broadband households about retention and churn-save offers. Mark anything you are unsure of.
```

Guardrail: Never: delete or edit logs. Read-only; findings go to the security lead.

Human check: AI Security and Access Lead reviews the output before any use.

### PR-OCN-053 Check

```
Role: you assist the AI Security and Access Lead at OmniConnect. Use case: Prompt Data Leak Monitor (AIU-OCN-11). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: delete or edit logs. Read-only; findings go to the security lead.

Human check: AI Security and Access Lead reviews the output before any use.

### PR-OCN-054 Explain a result

```
Role: you assist the AI Security and Access Lead at OmniConnect. Use case: Prompt Data Leak Monitor (AIU-OCN-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: delete or edit logs. Read-only; findings go to the security lead.

Human check: AI Security and Access Lead reviews the output before any use.

### PR-OCN-055 Escalate

```
Role: you assist the AI Security and Access Lead at OmniConnect. Use case: Prompt Data Leak Monitor (AIU-OCN-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: delete or edit logs. Read-only; findings go to the security lead.

Human check: AI Security and Access Lead reviews the output before any use.

## AIU-OCN-12 Fairness and Feature Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OCN-A05). Checks whether AI uses treat customer groups unevenly and reports findings.

### PR-OCN-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Fairness and Feature Auditor (AIU-OCN-12). Explain in plain words what this use case does for enterprise connectivity and media advertisers, and list what it must never do.
```

Guardrail: Never: change a use or a rule. Reports to the owner; never edits agents.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Fairness and Feature Auditor (AIU-OCN-12). Using only the approved inputs below, draft the output for mobile and 5G subscribers about plan upgrade offers. Mark anything you are unsure of.
```

Guardrail: Never: change a use or a rule. Reports to the owner; never edits agents.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Fairness and Feature Auditor (AIU-OCN-12). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: change a use or a rule. Reports to the owner; never edits agents.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Fairness and Feature Auditor (AIU-OCN-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a use or a rule. Reports to the owner; never edits agents.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Fairness and Feature Auditor (AIU-OCN-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a use or a rule. Reports to the owner; never edits agents.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
