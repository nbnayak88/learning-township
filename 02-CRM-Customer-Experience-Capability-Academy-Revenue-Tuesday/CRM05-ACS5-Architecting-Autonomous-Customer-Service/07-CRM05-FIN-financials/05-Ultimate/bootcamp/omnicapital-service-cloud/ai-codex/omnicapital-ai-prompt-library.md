# OmniCapital AI prompt library (CRM05)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OCF-01 Case Triage Assistant (Recommend)

Owner: AI Case Triage and Routing Steward (OCF-A02). Suggests a type, priority and route for each new case, with the reason, for a person to accept or change.

### PR-OCF-001 Explain

```
Role: you assist the AI Case Triage and Routing Steward at OmniCapital. Use case: Case Triage Assistant (AIU-OCF-01). Explain in plain words what this use case does for small-business account holders, and list what it must never do.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

### PR-OCF-002 Draft

```
Role: you assist the AI Case Triage and Routing Steward at OmniCapital. Use case: Case Triage Assistant (AIU-OCF-01). Using only the approved inputs below, draft the output for wealth and insurance clients about insurance renewal and cover reviews. Mark anything you are unsure of.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

### PR-OCF-003 Check

```
Role: you assist the AI Case Triage and Routing Steward at OmniCapital. Use case: Case Triage Assistant (AIU-OCF-01). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

### PR-OCF-004 Explain a result

```
Role: you assist the AI Case Triage and Routing Steward at OmniCapital. Use case: Case Triage Assistant (AIU-OCF-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

### PR-OCF-005 Escalate

```
Role: you assist the AI Case Triage and Routing Steward at OmniCapital. Use case: Case Triage Assistant (AIU-OCF-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

## AIU-OCF-02 Case Summary Drafter (Draft)

Owner: Service Agent (OCF-R03). Drafts a short summary of a case and its history for the agent to check.

### PR-OCF-006 Explain

```
Role: you assist the Service Agent at OmniCapital. Use case: Case Summary Drafter (AIU-OCF-02). Explain in plain words what this use case does for retail banking customers, and list what it must never do.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

### PR-OCF-007 Draft

```
Role: you assist the Service Agent at OmniCapital. Use case: Case Summary Drafter (AIU-OCF-02). Using only the approved inputs below, draft the output for small-business account holders about card and payment features. Mark anything you are unsure of.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

### PR-OCF-008 Check

```
Role: you assist the Service Agent at OmniCapital. Use case: Case Summary Drafter (AIU-OCF-02). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

### PR-OCF-009 Explain a result

```
Role: you assist the Service Agent at OmniCapital. Use case: Case Summary Drafter (AIU-OCF-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

### PR-OCF-010 Escalate

```
Role: you assist the Service Agent at OmniCapital. Use case: Case Summary Drafter (AIU-OCF-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

## AIU-OCF-03 Reply Draft Assistant (Draft)

Owner: AI Knowledge and Reply Reviewer (OCF-A03). Drafts a reply from approved articles and policies for review.

### PR-OCF-011 Explain

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniCapital. Use case: Reply Draft Assistant (AIU-OCF-03). Explain in plain words what this use case does for wealth and insurance clients, and list what it must never do.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

### PR-OCF-012 Draft

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniCapital. Use case: Reply Draft Assistant (AIU-OCF-03). Using only the approved inputs below, draft the output for retail banking customers about savings and deposit offers. Mark anything you are unsure of.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

### PR-OCF-013 Check

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniCapital. Use case: Reply Draft Assistant (AIU-OCF-03). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

### PR-OCF-014 Explain a result

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniCapital. Use case: Reply Draft Assistant (AIU-OCF-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

### PR-OCF-015 Escalate

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniCapital. Use case: Reply Draft Assistant (AIU-OCF-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

## AIU-OCF-04 Knowledge Gap Monitor (Monitor)

Owner: Knowledge Manager (OCF-R05). Flags questions with no matching article and articles that agents often override.

### PR-OCF-016 Explain

```
Role: you assist the Knowledge Manager at OmniCapital. Use case: Knowledge Gap Monitor (AIU-OCF-04). Explain in plain words what this use case does for small-business account holders, and list what it must never do.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

### PR-OCF-017 Draft

```
Role: you assist the Knowledge Manager at OmniCapital. Use case: Knowledge Gap Monitor (AIU-OCF-04). Using only the approved inputs below, draft the output for wealth and insurance clients about insurance renewal and cover reviews. Mark anything you are unsure of.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

### PR-OCF-018 Check

```
Role: you assist the Knowledge Manager at OmniCapital. Use case: Knowledge Gap Monitor (AIU-OCF-04). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

### PR-OCF-019 Explain a result

```
Role: you assist the Knowledge Manager at OmniCapital. Use case: Knowledge Gap Monitor (AIU-OCF-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

### PR-OCF-020 Escalate

```
Role: you assist the Knowledge Manager at OmniCapital. Use case: Knowledge Gap Monitor (AIU-OCF-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

## AIU-OCF-05 Service-Level Risk Monitor (Monitor)

Owner: Service Operations Lead (OCF-R02). Flags cases that are near a service limit or have gone quiet.

### PR-OCF-021 Explain

```
Role: you assist the Service Operations Lead at OmniCapital. Use case: Service-Level Risk Monitor (AIU-OCF-05). Explain in plain words what this use case does for retail banking customers, and list what it must never do.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

### PR-OCF-022 Draft

```
Role: you assist the Service Operations Lead at OmniCapital. Use case: Service-Level Risk Monitor (AIU-OCF-05). Using only the approved inputs below, draft the output for small-business account holders about card and payment features. Mark anything you are unsure of.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

### PR-OCF-023 Check

```
Role: you assist the Service Operations Lead at OmniCapital. Use case: Service-Level Risk Monitor (AIU-OCF-05). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

### PR-OCF-024 Explain a result

```
Role: you assist the Service Operations Lead at OmniCapital. Use case: Service-Level Risk Monitor (AIU-OCF-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

### PR-OCF-025 Escalate

```
Role: you assist the Service Operations Lead at OmniCapital. Use case: Service-Level Risk Monitor (AIU-OCF-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

## AIU-OCF-06 Escalation Advisor (Recommend)

Owner: Team Leader and Coach (OCF-R04). Proposes an escalation owner and next step with the reason for a leader to accept.

### PR-OCF-026 Explain

```
Role: you assist the Team Leader and Coach at OmniCapital. Use case: Escalation Advisor (AIU-OCF-06). Explain in plain words what this use case does for wealth and insurance clients, and list what it must never do.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

### PR-OCF-027 Draft

```
Role: you assist the Team Leader and Coach at OmniCapital. Use case: Escalation Advisor (AIU-OCF-06). Using only the approved inputs below, draft the output for retail banking customers about savings and deposit offers. Mark anything you are unsure of.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

### PR-OCF-028 Check

```
Role: you assist the Team Leader and Coach at OmniCapital. Use case: Escalation Advisor (AIU-OCF-06). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

### PR-OCF-029 Explain a result

```
Role: you assist the Team Leader and Coach at OmniCapital. Use case: Escalation Advisor (AIU-OCF-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

### PR-OCF-030 Escalate

```
Role: you assist the Team Leader and Coach at OmniCapital. Use case: Escalation Advisor (AIU-OCF-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

## AIU-OCF-07 Technician Dispatch Advisor (Recommend)

Owner: Field Service Manager (OCF-R06). Suggests a technician and time from skills, location and parts, with the reason.

### PR-OCF-031 Explain

```
Role: you assist the Field Service Manager at OmniCapital. Use case: Technician Dispatch Advisor (AIU-OCF-07). Explain in plain words what this use case does for small-business account holders, and list what it must never do.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

### PR-OCF-032 Draft

```
Role: you assist the Field Service Manager at OmniCapital. Use case: Technician Dispatch Advisor (AIU-OCF-07). Using only the approved inputs below, draft the output for wealth and insurance clients about insurance renewal and cover reviews. Mark anything you are unsure of.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

### PR-OCF-033 Check

```
Role: you assist the Field Service Manager at OmniCapital. Use case: Technician Dispatch Advisor (AIU-OCF-07). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

### PR-OCF-034 Explain a result

```
Role: you assist the Field Service Manager at OmniCapital. Use case: Technician Dispatch Advisor (AIU-OCF-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

### PR-OCF-035 Escalate

```
Role: you assist the Field Service Manager at OmniCapital. Use case: Technician Dispatch Advisor (AIU-OCF-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

## AIU-OCF-08 Self-Service Answer Assistant (Recommend)

Owner: AI Self-Service Assistant Owner (OCF-A04). Offers an answer from approved articles before a case is opened, and hands over when unsure.

### PR-OCF-036 Explain

```
Role: you assist the AI Self-Service Assistant Owner at OmniCapital. Use case: Self-Service Answer Assistant (AIU-OCF-08). Explain in plain words what this use case does for retail banking customers, and list what it must never do.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

### PR-OCF-037 Draft

```
Role: you assist the AI Self-Service Assistant Owner at OmniCapital. Use case: Self-Service Answer Assistant (AIU-OCF-08). Using only the approved inputs below, draft the output for small-business account holders about card and payment features. Mark anything you are unsure of.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

### PR-OCF-038 Check

```
Role: you assist the AI Self-Service Assistant Owner at OmniCapital. Use case: Self-Service Answer Assistant (AIU-OCF-08). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

### PR-OCF-039 Explain a result

```
Role: you assist the AI Self-Service Assistant Owner at OmniCapital. Use case: Self-Service Answer Assistant (AIU-OCF-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

### PR-OCF-040 Escalate

```
Role: you assist the AI Self-Service Assistant Owner at OmniCapital. Use case: Self-Service Answer Assistant (AIU-OCF-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

## AIU-OCF-09 Proactive Notice Drafter (Draft)

Owner: Service Operations Lead (OCF-R02). Drafts a notice about a known issue or planned work for review.

### PR-OCF-041 Explain

```
Role: you assist the Service Operations Lead at OmniCapital. Use case: Proactive Notice Drafter (AIU-OCF-09). Explain in plain words what this use case does for wealth and insurance clients, and list what it must never do.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

### PR-OCF-042 Draft

```
Role: you assist the Service Operations Lead at OmniCapital. Use case: Proactive Notice Drafter (AIU-OCF-09). Using only the approved inputs below, draft the output for retail banking customers about savings and deposit offers. Mark anything you are unsure of.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

### PR-OCF-043 Check

```
Role: you assist the Service Operations Lead at OmniCapital. Use case: Proactive Notice Drafter (AIU-OCF-09). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

### PR-OCF-044 Explain a result

```
Role: you assist the Service Operations Lead at OmniCapital. Use case: Proactive Notice Drafter (AIU-OCF-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

### PR-OCF-045 Escalate

```
Role: you assist the Service Operations Lead at OmniCapital. Use case: Proactive Notice Drafter (AIU-OCF-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

## AIU-OCF-10 Entitlement Exception Checker (Monitor)

Owner: Contract and Entitlement Analyst (OCF-R07). Watches cases handled outside the customer's entitlement and reports them.

### PR-OCF-046 Explain

```
Role: you assist the Contract and Entitlement Analyst at OmniCapital. Use case: Entitlement Exception Checker (AIU-OCF-10). Explain in plain words what this use case does for small-business account holders, and list what it must never do.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

### PR-OCF-047 Draft

```
Role: you assist the Contract and Entitlement Analyst at OmniCapital. Use case: Entitlement Exception Checker (AIU-OCF-10). Using only the approved inputs below, draft the output for wealth and insurance clients about insurance renewal and cover reviews. Mark anything you are unsure of.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

### PR-OCF-048 Check

```
Role: you assist the Contract and Entitlement Analyst at OmniCapital. Use case: Entitlement Exception Checker (AIU-OCF-10). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

### PR-OCF-049 Explain a result

```
Role: you assist the Contract and Entitlement Analyst at OmniCapital. Use case: Entitlement Exception Checker (AIU-OCF-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

### PR-OCF-050 Escalate

```
Role: you assist the Contract and Entitlement Analyst at OmniCapital. Use case: Entitlement Exception Checker (AIU-OCF-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

## AIU-OCF-11 Data Hygiene Monitor (Monitor)

Owner: Service Platform Administrator (OCF-R09). Tracks duplicates, missing owners and stale records and reports the trend.

### PR-OCF-051 Explain

```
Role: you assist the Service Platform Administrator at OmniCapital. Use case: Data Hygiene Monitor (AIU-OCF-11). Explain in plain words what this use case does for retail banking customers, and list what it must never do.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

### PR-OCF-052 Draft

```
Role: you assist the Service Platform Administrator at OmniCapital. Use case: Data Hygiene Monitor (AIU-OCF-11). Using only the approved inputs below, draft the output for small-business account holders about card and payment features. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

### PR-OCF-053 Check

```
Role: you assist the Service Platform Administrator at OmniCapital. Use case: Data Hygiene Monitor (AIU-OCF-11). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

### PR-OCF-054 Explain a result

```
Role: you assist the Service Platform Administrator at OmniCapital. Use case: Data Hygiene Monitor (AIU-OCF-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

### PR-OCF-055 Escalate

```
Role: you assist the Service Platform Administrator at OmniCapital. Use case: Data Hygiene Monitor (AIU-OCF-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

## AIU-OCF-12 Fairness and Routing Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OCF-A05). Checks whether routing and priority treat customer groups unevenly and reports findings.

### PR-OCF-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Fairness and Routing Auditor (AIU-OCF-12). Explain in plain words what this use case does for wealth and insurance clients, and list what it must never do.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Fairness and Routing Auditor (AIU-OCF-12). Using only the approved inputs below, draft the output for retail banking customers about savings and deposit offers. Mark anything you are unsure of.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Fairness and Routing Auditor (AIU-OCF-12). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Fairness and Routing Auditor (AIU-OCF-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Fairness and Routing Auditor (AIU-OCF-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
