# OmniHealth AI prompt library (CRM11)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OHS-01 AI Use Intake Reviewer (Recommend)

Owner: AI Product Owner for Customer Process (OHS-R02). Scores each proposed AI use for value, risk and data readiness with the reasons, for the owner to accept.

### PR-OHS-001 Explain

```
Role: you assist the AI Product Owner for Customer Process at OmniHealth. Use case: AI Use Intake Reviewer (AIU-OHS-01). Explain in plain words what this use case does for referring physicians and clinics, and list what it must never do.
```

Guardrail: Never: approve or fund a use. Suggestions only; the owner decides.

Human check: AI Product Owner for Customer Process reviews the output before any use.

### PR-OHS-002 Draft

```
Role: you assist the AI Product Owner for Customer Process at OmniHealth. Use case: AI Use Intake Reviewer (AIU-OHS-01). Using only the approved inputs below, draft the output for caregivers and family contacts about appointment and follow-up outreach. Mark anything you are unsure of.
```

Guardrail: Never: approve or fund a use. Suggestions only; the owner decides.

Human check: AI Product Owner for Customer Process reviews the output before any use.

### PR-OHS-003 Check

```
Role: you assist the AI Product Owner for Customer Process at OmniHealth. Use case: AI Use Intake Reviewer (AIU-OHS-01). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: approve or fund a use. Suggestions only; the owner decides.

Human check: AI Product Owner for Customer Process reviews the output before any use.

### PR-OHS-004 Explain a result

```
Role: you assist the AI Product Owner for Customer Process at OmniHealth. Use case: AI Use Intake Reviewer (AIU-OHS-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve or fund a use. Suggestions only; the owner decides.

Human check: AI Product Owner for Customer Process reviews the output before any use.

### PR-OHS-005 Escalate

```
Role: you assist the AI Product Owner for Customer Process at OmniHealth. Use case: AI Use Intake Reviewer (AIU-OHS-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve or fund a use. Suggestions only; the owner decides.

Human check: AI Product Owner for Customer Process reviews the output before any use.

## AIU-OHS-02 Context Source Checker (Monitor)

Owner: AI Data and Context Steward (OHS-R07). Checks that agents read only approved, current sources and reports stale or unapproved ones.

### PR-OHS-006 Explain

```
Role: you assist the AI Data and Context Steward at OmniHealth. Use case: Context Source Checker (AIU-OHS-02). Explain in plain words what this use case does for patients and plan members, and list what it must never do.
```

Guardrail: Never: change a source or a record. Read-only; findings go to the steward.

Human check: AI Data and Context Steward reviews the output before any use.

### PR-OHS-007 Draft

```
Role: you assist the AI Data and Context Steward at OmniHealth. Use case: Context Source Checker (AIU-OHS-02). Using only the approved inputs below, draft the output for referring physicians and clinics about wellness programme invitations. Mark anything you are unsure of.
```

Guardrail: Never: change a source or a record. Read-only; findings go to the steward.

Human check: AI Data and Context Steward reviews the output before any use.

### PR-OHS-008 Check

```
Role: you assist the AI Data and Context Steward at OmniHealth. Use case: Context Source Checker (AIU-OHS-02). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: change a source or a record. Read-only; findings go to the steward.

Human check: AI Data and Context Steward reviews the output before any use.

### PR-OHS-009 Explain a result

```
Role: you assist the AI Data and Context Steward at OmniHealth. Use case: Context Source Checker (AIU-OHS-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a source or a record. Read-only; findings go to the steward.

Human check: AI Data and Context Steward reviews the output before any use.

### PR-OHS-010 Escalate

```
Role: you assist the AI Data and Context Steward at OmniHealth. Use case: Context Source Checker (AIU-OHS-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a source or a record. Read-only; findings go to the steward.

Human check: AI Data and Context Steward reviews the output before any use.

## AIU-OHS-03 Answer Citation Monitor (Monitor)

Owner: AI Assistant Experience Steward (OHS-A02). Checks that assistant answers cite approved content and reports answers without a source.

### PR-OHS-011 Explain

```
Role: you assist the AI Assistant Experience Steward at OmniHealth. Use case: Answer Citation Monitor (AIU-OHS-03). Explain in plain words what this use case does for caregivers and family contacts, and list what it must never do.
```

Guardrail: Never: edit an answer or content. Read-only; findings go to the steward.

Human check: AI Assistant Experience Steward reviews the output before any use.

### PR-OHS-012 Draft

```
Role: you assist the AI Assistant Experience Steward at OmniHealth. Use case: Answer Citation Monitor (AIU-OHS-03). Using only the approved inputs below, draft the output for patients and plan members about preventive-care reminders. Mark anything you are unsure of.
```

Guardrail: Never: edit an answer or content. Read-only; findings go to the steward.

Human check: AI Assistant Experience Steward reviews the output before any use.

### PR-OHS-013 Check

```
Role: you assist the AI Assistant Experience Steward at OmniHealth. Use case: Answer Citation Monitor (AIU-OHS-03). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: edit an answer or content. Read-only; findings go to the steward.

Human check: AI Assistant Experience Steward reviews the output before any use.

### PR-OHS-014 Explain a result

```
Role: you assist the AI Assistant Experience Steward at OmniHealth. Use case: Answer Citation Monitor (AIU-OHS-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit an answer or content. Read-only; findings go to the steward.

Human check: AI Assistant Experience Steward reviews the output before any use.

### PR-OHS-015 Escalate

```
Role: you assist the AI Assistant Experience Steward at OmniHealth. Use case: Answer Citation Monitor (AIU-OHS-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit an answer or content. Read-only; findings go to the steward.

Human check: AI Assistant Experience Steward reviews the output before any use.

## AIU-OHS-04 Agent Scope Reviewer (Monitor)

Owner: Joule Studio Builder (OHS-R06). Compares each agent's actions with its written scope and reports differences.

### PR-OHS-016 Explain

```
Role: you assist the Joule Studio Builder at OmniHealth. Use case: Agent Scope Reviewer (AIU-OHS-04). Explain in plain words what this use case does for referring physicians and clinics, and list what it must never do.
```

Guardrail: Never: change an agent. Read-only; findings go to the builder.

Human check: Joule Studio Builder reviews the output before any use.

### PR-OHS-017 Draft

```
Role: you assist the Joule Studio Builder at OmniHealth. Use case: Agent Scope Reviewer (AIU-OHS-04). Using only the approved inputs below, draft the output for caregivers and family contacts about appointment and follow-up outreach. Mark anything you are unsure of.
```

Guardrail: Never: change an agent. Read-only; findings go to the builder.

Human check: Joule Studio Builder reviews the output before any use.

### PR-OHS-018 Check

```
Role: you assist the Joule Studio Builder at OmniHealth. Use case: Agent Scope Reviewer (AIU-OHS-04). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: change an agent. Read-only; findings go to the builder.

Human check: Joule Studio Builder reviews the output before any use.

### PR-OHS-019 Explain a result

```
Role: you assist the Joule Studio Builder at OmniHealth. Use case: Agent Scope Reviewer (AIU-OHS-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change an agent. Read-only; findings go to the builder.

Human check: Joule Studio Builder reviews the output before any use.

### PR-OHS-020 Escalate

```
Role: you assist the Joule Studio Builder at OmniHealth. Use case: Agent Scope Reviewer (AIU-OHS-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change an agent. Read-only; findings go to the builder.

Human check: Joule Studio Builder reviews the output before any use.

## AIU-OHS-05 Account Brief Drafter (Draft)

Owner: Business Process Owner for Sales (OHS-R03). Drafts an account brief from approved records for a seller to check.

### PR-OHS-021 Explain

```
Role: you assist the Business Process Owner for Sales at OmniHealth. Use case: Account Brief Drafter (AIU-OHS-05). Explain in plain words what this use case does for patients and plan members, and list what it must never do.
```

Guardrail: Never: contact a customer or change a record. Uses supplied records only; the seller reviews.

Human check: Business Process Owner for Sales reviews the output before any use.

### PR-OHS-022 Draft

```
Role: you assist the Business Process Owner for Sales at OmniHealth. Use case: Account Brief Drafter (AIU-OHS-05). Using only the approved inputs below, draft the output for referring physicians and clinics about wellness programme invitations. Mark anything you are unsure of.
```

Guardrail: Never: contact a customer or change a record. Uses supplied records only; the seller reviews.

Human check: Business Process Owner for Sales reviews the output before any use.

### PR-OHS-023 Check

```
Role: you assist the Business Process Owner for Sales at OmniHealth. Use case: Account Brief Drafter (AIU-OHS-05). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: contact a customer or change a record. Uses supplied records only; the seller reviews.

Human check: Business Process Owner for Sales reviews the output before any use.

### PR-OHS-024 Explain a result

```
Role: you assist the Business Process Owner for Sales at OmniHealth. Use case: Account Brief Drafter (AIU-OHS-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: contact a customer or change a record. Uses supplied records only; the seller reviews.

Human check: Business Process Owner for Sales reviews the output before any use.

### PR-OHS-025 Escalate

```
Role: you assist the Business Process Owner for Sales at OmniHealth. Use case: Account Brief Drafter (AIU-OHS-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact a customer or change a record. Uses supplied records only; the seller reviews.

Human check: Business Process Owner for Sales reviews the output before any use.

## AIU-OHS-06 Case Reply Drafter (Draft)

Owner: Business Process Owner for Service (OHS-R04). Drafts a reply from approved articles for a service agent to check.

### PR-OHS-026 Explain

```
Role: you assist the Business Process Owner for Service at OmniHealth. Use case: Case Reply Drafter (AIU-OHS-06). Explain in plain words what this use case does for caregivers and family contacts, and list what it must never do.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: Business Process Owner for Service reviews the output before any use.

### PR-OHS-027 Draft

```
Role: you assist the Business Process Owner for Service at OmniHealth. Use case: Case Reply Drafter (AIU-OHS-06). Using only the approved inputs below, draft the output for patients and plan members about preventive-care reminders. Mark anything you are unsure of.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: Business Process Owner for Service reviews the output before any use.

### PR-OHS-028 Check

```
Role: you assist the Business Process Owner for Service at OmniHealth. Use case: Case Reply Drafter (AIU-OHS-06). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: Business Process Owner for Service reviews the output before any use.

### PR-OHS-029 Explain a result

```
Role: you assist the Business Process Owner for Service at OmniHealth. Use case: Case Reply Drafter (AIU-OHS-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: Business Process Owner for Service reviews the output before any use.

### PR-OHS-030 Escalate

```
Role: you assist the Business Process Owner for Service at OmniHealth. Use case: Case Reply Drafter (AIU-OHS-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: Business Process Owner for Service reviews the output before any use.

## AIU-OHS-07 Price Exception Advisor (Recommend)

Owner: Business Process Owner for Commerce (OHS-R05). Suggests whether a price exception fits written limits, with the margin effect, for an approver.

### PR-OHS-031 Explain

```
Role: you assist the Business Process Owner for Commerce at OmniHealth. Use case: Price Exception Advisor (AIU-OHS-07). Explain in plain words what this use case does for referring physicians and clinics, and list what it must never do.
```

Guardrail: Never: approve a price exception. Reads price and margin data; the approver decides.

Human check: Business Process Owner for Commerce reviews the output before any use.

### PR-OHS-032 Draft

```
Role: you assist the Business Process Owner for Commerce at OmniHealth. Use case: Price Exception Advisor (AIU-OHS-07). Using only the approved inputs below, draft the output for caregivers and family contacts about appointment and follow-up outreach. Mark anything you are unsure of.
```

Guardrail: Never: approve a price exception. Reads price and margin data; the approver decides.

Human check: Business Process Owner for Commerce reviews the output before any use.

### PR-OHS-033 Check

```
Role: you assist the Business Process Owner for Commerce at OmniHealth. Use case: Price Exception Advisor (AIU-OHS-07). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: approve a price exception. Reads price and margin data; the approver decides.

Human check: Business Process Owner for Commerce reviews the output before any use.

### PR-OHS-034 Explain a result

```
Role: you assist the Business Process Owner for Commerce at OmniHealth. Use case: Price Exception Advisor (AIU-OHS-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve a price exception. Reads price and margin data; the approver decides.

Human check: Business Process Owner for Commerce reviews the output before any use.

### PR-OHS-035 Escalate

```
Role: you assist the Business Process Owner for Commerce at OmniHealth. Use case: Price Exception Advisor (AIU-OHS-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve a price exception. Reads price and margin data; the approver decides.

Human check: Business Process Owner for Commerce reviews the output before any use.

## AIU-OHS-08 Approval Queue Monitor (Monitor)

Owner: AI Customer Agent Owner (OHS-A01). Watches agent actions waiting for approval and flags those near their limit.

### PR-OHS-036 Explain

```
Role: you assist the AI Customer Agent Owner at OmniHealth. Use case: Approval Queue Monitor (AIU-OHS-08). Explain in plain words what this use case does for patients and plan members, and list what it must never do.
```

Guardrail: Never: approve or change an action. Read-only; flags go to the agent owner.

Human check: AI Customer Agent Owner reviews the output before any use.

### PR-OHS-037 Draft

```
Role: you assist the AI Customer Agent Owner at OmniHealth. Use case: Approval Queue Monitor (AIU-OHS-08). Using only the approved inputs below, draft the output for referring physicians and clinics about wellness programme invitations. Mark anything you are unsure of.
```

Guardrail: Never: approve or change an action. Read-only; flags go to the agent owner.

Human check: AI Customer Agent Owner reviews the output before any use.

### PR-OHS-038 Check

```
Role: you assist the AI Customer Agent Owner at OmniHealth. Use case: Approval Queue Monitor (AIU-OHS-08). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: approve or change an action. Read-only; flags go to the agent owner.

Human check: AI Customer Agent Owner reviews the output before any use.

### PR-OHS-039 Explain a result

```
Role: you assist the AI Customer Agent Owner at OmniHealth. Use case: Approval Queue Monitor (AIU-OHS-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve or change an action. Read-only; flags go to the agent owner.

Human check: AI Customer Agent Owner reviews the output before any use.

### PR-OHS-040 Escalate

```
Role: you assist the AI Customer Agent Owner at OmniHealth. Use case: Approval Queue Monitor (AIU-OHS-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve or change an action. Read-only; flags go to the agent owner.

Human check: AI Customer Agent Owner reviews the output before any use.

## AIU-OHS-09 Evaluation Set Maintainer (Draft)

Owner: AI Evaluation and Red-Team Owner (OHS-A04). Drafts new test cases from real exceptions for the owner to check.

### PR-OHS-041 Explain

```
Role: you assist the AI Evaluation and Red-Team Owner at OmniHealth. Use case: Evaluation Set Maintainer (AIU-OHS-09). Explain in plain words what this use case does for caregivers and family contacts, and list what it must never do.
```

Guardrail: Never: change a release decision. Uses supplied cases only; the owner reviews.

Human check: AI Evaluation and Red-Team Owner reviews the output before any use.

### PR-OHS-042 Draft

```
Role: you assist the AI Evaluation and Red-Team Owner at OmniHealth. Use case: Evaluation Set Maintainer (AIU-OHS-09). Using only the approved inputs below, draft the output for patients and plan members about preventive-care reminders. Mark anything you are unsure of.
```

Guardrail: Never: change a release decision. Uses supplied cases only; the owner reviews.

Human check: AI Evaluation and Red-Team Owner reviews the output before any use.

### PR-OHS-043 Check

```
Role: you assist the AI Evaluation and Red-Team Owner at OmniHealth. Use case: Evaluation Set Maintainer (AIU-OHS-09). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: change a release decision. Uses supplied cases only; the owner reviews.

Human check: AI Evaluation and Red-Team Owner reviews the output before any use.

### PR-OHS-044 Explain a result

```
Role: you assist the AI Evaluation and Red-Team Owner at OmniHealth. Use case: Evaluation Set Maintainer (AIU-OHS-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a release decision. Uses supplied cases only; the owner reviews.

Human check: AI Evaluation and Red-Team Owner reviews the output before any use.

### PR-OHS-045 Escalate

```
Role: you assist the AI Evaluation and Red-Team Owner at OmniHealth. Use case: Evaluation Set Maintainer (AIU-OHS-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a release decision. Uses supplied cases only; the owner reviews.

Human check: AI Evaluation and Red-Team Owner reviews the output before any use.

## AIU-OHS-10 Drift and Incident Monitor (Monitor)

Owner: AI Quality and Evaluation Lead (OHS-R08). Watches AI results against outcomes and flags drift and incidents.

### PR-OHS-046 Explain

```
Role: you assist the AI Quality and Evaluation Lead at OmniHealth. Use case: Drift and Incident Monitor (AIU-OHS-10). Explain in plain words what this use case does for referring physicians and clinics, and list what it must never do.
```

Guardrail: Never: pause or retrain an agent. Read-only; flags go to the quality lead.

Human check: AI Quality and Evaluation Lead reviews the output before any use.

### PR-OHS-047 Draft

```
Role: you assist the AI Quality and Evaluation Lead at OmniHealth. Use case: Drift and Incident Monitor (AIU-OHS-10). Using only the approved inputs below, draft the output for caregivers and family contacts about appointment and follow-up outreach. Mark anything you are unsure of.
```

Guardrail: Never: pause or retrain an agent. Read-only; flags go to the quality lead.

Human check: AI Quality and Evaluation Lead reviews the output before any use.

### PR-OHS-048 Check

```
Role: you assist the AI Quality and Evaluation Lead at OmniHealth. Use case: Drift and Incident Monitor (AIU-OHS-10). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: pause or retrain an agent. Read-only; flags go to the quality lead.

Human check: AI Quality and Evaluation Lead reviews the output before any use.

### PR-OHS-049 Explain a result

```
Role: you assist the AI Quality and Evaluation Lead at OmniHealth. Use case: Drift and Incident Monitor (AIU-OHS-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: pause or retrain an agent. Read-only; flags go to the quality lead.

Human check: AI Quality and Evaluation Lead reviews the output before any use.

### PR-OHS-050 Escalate

```
Role: you assist the AI Quality and Evaluation Lead at OmniHealth. Use case: Drift and Incident Monitor (AIU-OHS-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: pause or retrain an agent. Read-only; flags go to the quality lead.

Human check: AI Quality and Evaluation Lead reviews the output before any use.

## AIU-OHS-11 Prompt Data Leak Monitor (Monitor)

Owner: AI Security and Access Lead (OHS-R09). Scans prompts and logs for personal data outside the allowed classes and reports them.

### PR-OHS-051 Explain

```
Role: you assist the AI Security and Access Lead at OmniHealth. Use case: Prompt Data Leak Monitor (AIU-OHS-11). Explain in plain words what this use case does for patients and plan members, and list what it must never do.
```

Guardrail: Never: delete or edit logs. Read-only; findings go to the security lead.

Human check: AI Security and Access Lead reviews the output before any use.

### PR-OHS-052 Draft

```
Role: you assist the AI Security and Access Lead at OmniHealth. Use case: Prompt Data Leak Monitor (AIU-OHS-11). Using only the approved inputs below, draft the output for referring physicians and clinics about wellness programme invitations. Mark anything you are unsure of.
```

Guardrail: Never: delete or edit logs. Read-only; findings go to the security lead.

Human check: AI Security and Access Lead reviews the output before any use.

### PR-OHS-053 Check

```
Role: you assist the AI Security and Access Lead at OmniHealth. Use case: Prompt Data Leak Monitor (AIU-OHS-11). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: delete or edit logs. Read-only; findings go to the security lead.

Human check: AI Security and Access Lead reviews the output before any use.

### PR-OHS-054 Explain a result

```
Role: you assist the AI Security and Access Lead at OmniHealth. Use case: Prompt Data Leak Monitor (AIU-OHS-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: delete or edit logs. Read-only; findings go to the security lead.

Human check: AI Security and Access Lead reviews the output before any use.

### PR-OHS-055 Escalate

```
Role: you assist the AI Security and Access Lead at OmniHealth. Use case: Prompt Data Leak Monitor (AIU-OHS-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: delete or edit logs. Read-only; findings go to the security lead.

Human check: AI Security and Access Lead reviews the output before any use.

## AIU-OHS-12 Fairness and Feature Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OHS-A05). Checks whether AI uses treat customer groups unevenly and reports findings.

### PR-OHS-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Fairness and Feature Auditor (AIU-OHS-12). Explain in plain words what this use case does for caregivers and family contacts, and list what it must never do.
```

Guardrail: Never: change a use or a rule. Reports to the owner; never edits agents.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Fairness and Feature Auditor (AIU-OHS-12). Using only the approved inputs below, draft the output for patients and plan members about preventive-care reminders. Mark anything you are unsure of.
```

Guardrail: Never: change a use or a rule. Reports to the owner; never edits agents.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Fairness and Feature Auditor (AIU-OHS-12). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: change a use or a rule. Reports to the owner; never edits agents.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Fairness and Feature Auditor (AIU-OHS-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a use or a rule. Reports to the owner; never edits agents.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Fairness and Feature Auditor (AIU-OHS-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a use or a rule. Reports to the owner; never edits agents.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
