# OmniGrid AI prompt library (CRM05)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OGU-01 Case Triage Assistant (Recommend)

Owner: AI Case Triage and Routing Steward (OGU-A02). Suggests a type, priority and route for each new case, with the reason, for a person to accept or change.

### PR-OGU-001 Explain

```
Role: you assist the AI Case Triage and Routing Steward at OmniGrid. Use case: Case Triage Assistant (AIU-OGU-01). Explain in plain words what this use case does for commercial and municipal accounts, and list what it must never do.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

### PR-OGU-002 Draft

```
Role: you assist the AI Case Triage and Routing Steward at OmniGrid. Use case: Case Triage Assistant (AIU-OGU-01). Using only the approved inputs below, draft the output for rooftop-solar and EV prosumers about energy-efficiency and solar programmes. Mark anything you are unsure of.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

### PR-OGU-003 Check

```
Role: you assist the AI Case Triage and Routing Steward at OmniGrid. Use case: Case Triage Assistant (AIU-OGU-01). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

### PR-OGU-004 Explain a result

```
Role: you assist the AI Case Triage and Routing Steward at OmniGrid. Use case: Case Triage Assistant (AIU-OGU-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

### PR-OGU-005 Escalate

```
Role: you assist the AI Case Triage and Routing Steward at OmniGrid. Use case: Case Triage Assistant (AIU-OGU-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

## AIU-OGU-02 Case Summary Drafter (Draft)

Owner: Service Agent (OGU-R03). Drafts a short summary of a case and its history for the agent to check.

### PR-OGU-006 Explain

```
Role: you assist the Service Agent at OmniGrid. Use case: Case Summary Drafter (AIU-OGU-02). Explain in plain words what this use case does for residential electricity and water customers, and list what it must never do.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

### PR-OGU-007 Draft

```
Role: you assist the Service Agent at OmniGrid. Use case: Case Summary Drafter (AIU-OGU-02). Using only the approved inputs below, draft the output for commercial and municipal accounts about payment-plan and assistance programmes. Mark anything you are unsure of.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

### PR-OGU-008 Check

```
Role: you assist the Service Agent at OmniGrid. Use case: Case Summary Drafter (AIU-OGU-02). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

### PR-OGU-009 Explain a result

```
Role: you assist the Service Agent at OmniGrid. Use case: Case Summary Drafter (AIU-OGU-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

### PR-OGU-010 Escalate

```
Role: you assist the Service Agent at OmniGrid. Use case: Case Summary Drafter (AIU-OGU-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

## AIU-OGU-03 Reply Draft Assistant (Draft)

Owner: AI Knowledge and Reply Reviewer (OGU-A03). Drafts a reply from approved articles and policies for review.

### PR-OGU-011 Explain

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniGrid. Use case: Reply Draft Assistant (AIU-OGU-03). Explain in plain words what this use case does for rooftop-solar and EV prosumers, and list what it must never do.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

### PR-OGU-012 Draft

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniGrid. Use case: Reply Draft Assistant (AIU-OGU-03). Using only the approved inputs below, draft the output for residential electricity and water customers about demand-response programme enrolment. Mark anything you are unsure of.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

### PR-OGU-013 Check

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniGrid. Use case: Reply Draft Assistant (AIU-OGU-03). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

### PR-OGU-014 Explain a result

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniGrid. Use case: Reply Draft Assistant (AIU-OGU-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

### PR-OGU-015 Escalate

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniGrid. Use case: Reply Draft Assistant (AIU-OGU-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

## AIU-OGU-04 Knowledge Gap Monitor (Monitor)

Owner: Knowledge Manager (OGU-R05). Flags questions with no matching article and articles that agents often override.

### PR-OGU-016 Explain

```
Role: you assist the Knowledge Manager at OmniGrid. Use case: Knowledge Gap Monitor (AIU-OGU-04). Explain in plain words what this use case does for commercial and municipal accounts, and list what it must never do.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

### PR-OGU-017 Draft

```
Role: you assist the Knowledge Manager at OmniGrid. Use case: Knowledge Gap Monitor (AIU-OGU-04). Using only the approved inputs below, draft the output for rooftop-solar and EV prosumers about energy-efficiency and solar programmes. Mark anything you are unsure of.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

### PR-OGU-018 Check

```
Role: you assist the Knowledge Manager at OmniGrid. Use case: Knowledge Gap Monitor (AIU-OGU-04). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

### PR-OGU-019 Explain a result

```
Role: you assist the Knowledge Manager at OmniGrid. Use case: Knowledge Gap Monitor (AIU-OGU-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

### PR-OGU-020 Escalate

```
Role: you assist the Knowledge Manager at OmniGrid. Use case: Knowledge Gap Monitor (AIU-OGU-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

## AIU-OGU-05 Service-Level Risk Monitor (Monitor)

Owner: Service Operations Lead (OGU-R02). Flags cases that are near a service limit or have gone quiet.

### PR-OGU-021 Explain

```
Role: you assist the Service Operations Lead at OmniGrid. Use case: Service-Level Risk Monitor (AIU-OGU-05). Explain in plain words what this use case does for residential electricity and water customers, and list what it must never do.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

### PR-OGU-022 Draft

```
Role: you assist the Service Operations Lead at OmniGrid. Use case: Service-Level Risk Monitor (AIU-OGU-05). Using only the approved inputs below, draft the output for commercial and municipal accounts about payment-plan and assistance programmes. Mark anything you are unsure of.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

### PR-OGU-023 Check

```
Role: you assist the Service Operations Lead at OmniGrid. Use case: Service-Level Risk Monitor (AIU-OGU-05). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

### PR-OGU-024 Explain a result

```
Role: you assist the Service Operations Lead at OmniGrid. Use case: Service-Level Risk Monitor (AIU-OGU-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

### PR-OGU-025 Escalate

```
Role: you assist the Service Operations Lead at OmniGrid. Use case: Service-Level Risk Monitor (AIU-OGU-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

## AIU-OGU-06 Escalation Advisor (Recommend)

Owner: Team Leader and Coach (OGU-R04). Proposes an escalation owner and next step with the reason for a leader to accept.

### PR-OGU-026 Explain

```
Role: you assist the Team Leader and Coach at OmniGrid. Use case: Escalation Advisor (AIU-OGU-06). Explain in plain words what this use case does for rooftop-solar and EV prosumers, and list what it must never do.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

### PR-OGU-027 Draft

```
Role: you assist the Team Leader and Coach at OmniGrid. Use case: Escalation Advisor (AIU-OGU-06). Using only the approved inputs below, draft the output for residential electricity and water customers about demand-response programme enrolment. Mark anything you are unsure of.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

### PR-OGU-028 Check

```
Role: you assist the Team Leader and Coach at OmniGrid. Use case: Escalation Advisor (AIU-OGU-06). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

### PR-OGU-029 Explain a result

```
Role: you assist the Team Leader and Coach at OmniGrid. Use case: Escalation Advisor (AIU-OGU-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

### PR-OGU-030 Escalate

```
Role: you assist the Team Leader and Coach at OmniGrid. Use case: Escalation Advisor (AIU-OGU-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

## AIU-OGU-07 Technician Dispatch Advisor (Recommend)

Owner: Field Service Manager (OGU-R06). Suggests a technician and time from skills, location and parts, with the reason.

### PR-OGU-031 Explain

```
Role: you assist the Field Service Manager at OmniGrid. Use case: Technician Dispatch Advisor (AIU-OGU-07). Explain in plain words what this use case does for commercial and municipal accounts, and list what it must never do.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

### PR-OGU-032 Draft

```
Role: you assist the Field Service Manager at OmniGrid. Use case: Technician Dispatch Advisor (AIU-OGU-07). Using only the approved inputs below, draft the output for rooftop-solar and EV prosumers about energy-efficiency and solar programmes. Mark anything you are unsure of.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

### PR-OGU-033 Check

```
Role: you assist the Field Service Manager at OmniGrid. Use case: Technician Dispatch Advisor (AIU-OGU-07). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

### PR-OGU-034 Explain a result

```
Role: you assist the Field Service Manager at OmniGrid. Use case: Technician Dispatch Advisor (AIU-OGU-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

### PR-OGU-035 Escalate

```
Role: you assist the Field Service Manager at OmniGrid. Use case: Technician Dispatch Advisor (AIU-OGU-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

## AIU-OGU-08 Self-Service Answer Assistant (Recommend)

Owner: AI Self-Service Assistant Owner (OGU-A04). Offers an answer from approved articles before a case is opened, and hands over when unsure.

### PR-OGU-036 Explain

```
Role: you assist the AI Self-Service Assistant Owner at OmniGrid. Use case: Self-Service Answer Assistant (AIU-OGU-08). Explain in plain words what this use case does for residential electricity and water customers, and list what it must never do.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

### PR-OGU-037 Draft

```
Role: you assist the AI Self-Service Assistant Owner at OmniGrid. Use case: Self-Service Answer Assistant (AIU-OGU-08). Using only the approved inputs below, draft the output for commercial and municipal accounts about payment-plan and assistance programmes. Mark anything you are unsure of.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

### PR-OGU-038 Check

```
Role: you assist the AI Self-Service Assistant Owner at OmniGrid. Use case: Self-Service Answer Assistant (AIU-OGU-08). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

### PR-OGU-039 Explain a result

```
Role: you assist the AI Self-Service Assistant Owner at OmniGrid. Use case: Self-Service Answer Assistant (AIU-OGU-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

### PR-OGU-040 Escalate

```
Role: you assist the AI Self-Service Assistant Owner at OmniGrid. Use case: Self-Service Answer Assistant (AIU-OGU-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

## AIU-OGU-09 Proactive Notice Drafter (Draft)

Owner: Service Operations Lead (OGU-R02). Drafts a notice about a known issue or planned work for review.

### PR-OGU-041 Explain

```
Role: you assist the Service Operations Lead at OmniGrid. Use case: Proactive Notice Drafter (AIU-OGU-09). Explain in plain words what this use case does for rooftop-solar and EV prosumers, and list what it must never do.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

### PR-OGU-042 Draft

```
Role: you assist the Service Operations Lead at OmniGrid. Use case: Proactive Notice Drafter (AIU-OGU-09). Using only the approved inputs below, draft the output for residential electricity and water customers about demand-response programme enrolment. Mark anything you are unsure of.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

### PR-OGU-043 Check

```
Role: you assist the Service Operations Lead at OmniGrid. Use case: Proactive Notice Drafter (AIU-OGU-09). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

### PR-OGU-044 Explain a result

```
Role: you assist the Service Operations Lead at OmniGrid. Use case: Proactive Notice Drafter (AIU-OGU-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

### PR-OGU-045 Escalate

```
Role: you assist the Service Operations Lead at OmniGrid. Use case: Proactive Notice Drafter (AIU-OGU-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

## AIU-OGU-10 Entitlement Exception Checker (Monitor)

Owner: Contract and Entitlement Analyst (OGU-R07). Watches cases handled outside the customer's entitlement and reports them.

### PR-OGU-046 Explain

```
Role: you assist the Contract and Entitlement Analyst at OmniGrid. Use case: Entitlement Exception Checker (AIU-OGU-10). Explain in plain words what this use case does for commercial and municipal accounts, and list what it must never do.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

### PR-OGU-047 Draft

```
Role: you assist the Contract and Entitlement Analyst at OmniGrid. Use case: Entitlement Exception Checker (AIU-OGU-10). Using only the approved inputs below, draft the output for rooftop-solar and EV prosumers about energy-efficiency and solar programmes. Mark anything you are unsure of.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

### PR-OGU-048 Check

```
Role: you assist the Contract and Entitlement Analyst at OmniGrid. Use case: Entitlement Exception Checker (AIU-OGU-10). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

### PR-OGU-049 Explain a result

```
Role: you assist the Contract and Entitlement Analyst at OmniGrid. Use case: Entitlement Exception Checker (AIU-OGU-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

### PR-OGU-050 Escalate

```
Role: you assist the Contract and Entitlement Analyst at OmniGrid. Use case: Entitlement Exception Checker (AIU-OGU-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

## AIU-OGU-11 Data Hygiene Monitor (Monitor)

Owner: Service Platform Administrator (OGU-R09). Tracks duplicates, missing owners and stale records and reports the trend.

### PR-OGU-051 Explain

```
Role: you assist the Service Platform Administrator at OmniGrid. Use case: Data Hygiene Monitor (AIU-OGU-11). Explain in plain words what this use case does for residential electricity and water customers, and list what it must never do.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

### PR-OGU-052 Draft

```
Role: you assist the Service Platform Administrator at OmniGrid. Use case: Data Hygiene Monitor (AIU-OGU-11). Using only the approved inputs below, draft the output for commercial and municipal accounts about payment-plan and assistance programmes. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

### PR-OGU-053 Check

```
Role: you assist the Service Platform Administrator at OmniGrid. Use case: Data Hygiene Monitor (AIU-OGU-11). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

### PR-OGU-054 Explain a result

```
Role: you assist the Service Platform Administrator at OmniGrid. Use case: Data Hygiene Monitor (AIU-OGU-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

### PR-OGU-055 Escalate

```
Role: you assist the Service Platform Administrator at OmniGrid. Use case: Data Hygiene Monitor (AIU-OGU-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

## AIU-OGU-12 Fairness and Routing Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OGU-A05). Checks whether routing and priority treat customer groups unevenly and reports findings.

### PR-OGU-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Fairness and Routing Auditor (AIU-OGU-12). Explain in plain words what this use case does for rooftop-solar and EV prosumers, and list what it must never do.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Fairness and Routing Auditor (AIU-OGU-12). Using only the approved inputs below, draft the output for residential electricity and water customers about demand-response programme enrolment. Mark anything you are unsure of.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Fairness and Routing Auditor (AIU-OGU-12). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Fairness and Routing Auditor (AIU-OGU-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Fairness and Routing Auditor (AIU-OGU-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
