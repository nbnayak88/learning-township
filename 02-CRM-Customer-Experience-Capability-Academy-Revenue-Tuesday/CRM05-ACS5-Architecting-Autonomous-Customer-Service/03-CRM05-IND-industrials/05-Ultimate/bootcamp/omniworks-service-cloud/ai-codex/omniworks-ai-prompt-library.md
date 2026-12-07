# OmniWorks AI prompt library (CRM05)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OW-01 Case Triage Assistant (Recommend)

Owner: AI Case Triage and Routing Steward (OW-A02). Suggests a type, priority and route for each new case, with the reason, for a person to accept or change.

### PR-OW-001 Explain

```
Role: you assist the AI Case Triage and Routing Steward at OmniWorks. Use case: Case Triage Assistant (AIU-OW-01). Explain in plain words what this use case does for service-contract fleet operators, and list what it must never do.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

### PR-OW-002 Draft

```
Role: you assist the AI Case Triage and Routing Steward at OmniWorks. Use case: Case Triage Assistant (AIU-OW-01). Using only the approved inputs below, draft the output for distributors and channel partners about upgrade and retrofit kits. Mark anything you are unsure of.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

### PR-OW-003 Check

```
Role: you assist the AI Case Triage and Routing Steward at OmniWorks. Use case: Case Triage Assistant (AIU-OW-01). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

### PR-OW-004 Explain a result

```
Role: you assist the AI Case Triage and Routing Steward at OmniWorks. Use case: Case Triage Assistant (AIU-OW-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

### PR-OW-005 Escalate

```
Role: you assist the AI Case Triage and Routing Steward at OmniWorks. Use case: Case Triage Assistant (AIU-OW-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

## AIU-OW-02 Case Summary Drafter (Draft)

Owner: Service Agent (OW-R03). Drafts a short summary of a case and its history for the agent to check.

### PR-OW-006 Explain

```
Role: you assist the Service Agent at OmniWorks. Use case: Case Summary Drafter (AIU-OW-02). Explain in plain words what this use case does for OEM and plant-operator buyers, and list what it must never do.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

### PR-OW-007 Draft

```
Role: you assist the Service Agent at OmniWorks. Use case: Case Summary Drafter (AIU-OW-02). Using only the approved inputs below, draft the output for service-contract fleet operators about service-agreement renewals. Mark anything you are unsure of.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

### PR-OW-008 Check

```
Role: you assist the Service Agent at OmniWorks. Use case: Case Summary Drafter (AIU-OW-02). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

### PR-OW-009 Explain a result

```
Role: you assist the Service Agent at OmniWorks. Use case: Case Summary Drafter (AIU-OW-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

### PR-OW-010 Escalate

```
Role: you assist the Service Agent at OmniWorks. Use case: Case Summary Drafter (AIU-OW-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

## AIU-OW-03 Reply Draft Assistant (Draft)

Owner: AI Knowledge and Reply Reviewer (OW-A03). Drafts a reply from approved articles and policies for review.

### PR-OW-011 Explain

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniWorks. Use case: Reply Draft Assistant (AIU-OW-03). Explain in plain words what this use case does for distributors and channel partners, and list what it must never do.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

### PR-OW-012 Draft

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniWorks. Use case: Reply Draft Assistant (AIU-OW-03). Using only the approved inputs below, draft the output for OEM and plant-operator buyers about spare-parts reorder reminders. Mark anything you are unsure of.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

### PR-OW-013 Check

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniWorks. Use case: Reply Draft Assistant (AIU-OW-03). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

### PR-OW-014 Explain a result

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniWorks. Use case: Reply Draft Assistant (AIU-OW-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

### PR-OW-015 Escalate

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniWorks. Use case: Reply Draft Assistant (AIU-OW-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

## AIU-OW-04 Knowledge Gap Monitor (Monitor)

Owner: Knowledge Manager (OW-R05). Flags questions with no matching article and articles that agents often override.

### PR-OW-016 Explain

```
Role: you assist the Knowledge Manager at OmniWorks. Use case: Knowledge Gap Monitor (AIU-OW-04). Explain in plain words what this use case does for service-contract fleet operators, and list what it must never do.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

### PR-OW-017 Draft

```
Role: you assist the Knowledge Manager at OmniWorks. Use case: Knowledge Gap Monitor (AIU-OW-04). Using only the approved inputs below, draft the output for distributors and channel partners about upgrade and retrofit kits. Mark anything you are unsure of.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

### PR-OW-018 Check

```
Role: you assist the Knowledge Manager at OmniWorks. Use case: Knowledge Gap Monitor (AIU-OW-04). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

### PR-OW-019 Explain a result

```
Role: you assist the Knowledge Manager at OmniWorks. Use case: Knowledge Gap Monitor (AIU-OW-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

### PR-OW-020 Escalate

```
Role: you assist the Knowledge Manager at OmniWorks. Use case: Knowledge Gap Monitor (AIU-OW-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

## AIU-OW-05 Service-Level Risk Monitor (Monitor)

Owner: Service Operations Lead (OW-R02). Flags cases that are near a service limit or have gone quiet.

### PR-OW-021 Explain

```
Role: you assist the Service Operations Lead at OmniWorks. Use case: Service-Level Risk Monitor (AIU-OW-05). Explain in plain words what this use case does for OEM and plant-operator buyers, and list what it must never do.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

### PR-OW-022 Draft

```
Role: you assist the Service Operations Lead at OmniWorks. Use case: Service-Level Risk Monitor (AIU-OW-05). Using only the approved inputs below, draft the output for service-contract fleet operators about service-agreement renewals. Mark anything you are unsure of.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

### PR-OW-023 Check

```
Role: you assist the Service Operations Lead at OmniWorks. Use case: Service-Level Risk Monitor (AIU-OW-05). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

### PR-OW-024 Explain a result

```
Role: you assist the Service Operations Lead at OmniWorks. Use case: Service-Level Risk Monitor (AIU-OW-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

### PR-OW-025 Escalate

```
Role: you assist the Service Operations Lead at OmniWorks. Use case: Service-Level Risk Monitor (AIU-OW-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

## AIU-OW-06 Escalation Advisor (Recommend)

Owner: Team Leader and Coach (OW-R04). Proposes an escalation owner and next step with the reason for a leader to accept.

### PR-OW-026 Explain

```
Role: you assist the Team Leader and Coach at OmniWorks. Use case: Escalation Advisor (AIU-OW-06). Explain in plain words what this use case does for distributors and channel partners, and list what it must never do.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

### PR-OW-027 Draft

```
Role: you assist the Team Leader and Coach at OmniWorks. Use case: Escalation Advisor (AIU-OW-06). Using only the approved inputs below, draft the output for OEM and plant-operator buyers about spare-parts reorder reminders. Mark anything you are unsure of.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

### PR-OW-028 Check

```
Role: you assist the Team Leader and Coach at OmniWorks. Use case: Escalation Advisor (AIU-OW-06). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

### PR-OW-029 Explain a result

```
Role: you assist the Team Leader and Coach at OmniWorks. Use case: Escalation Advisor (AIU-OW-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

### PR-OW-030 Escalate

```
Role: you assist the Team Leader and Coach at OmniWorks. Use case: Escalation Advisor (AIU-OW-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

## AIU-OW-07 Technician Dispatch Advisor (Recommend)

Owner: Field Service Manager (OW-R06). Suggests a technician and time from skills, location and parts, with the reason.

### PR-OW-031 Explain

```
Role: you assist the Field Service Manager at OmniWorks. Use case: Technician Dispatch Advisor (AIU-OW-07). Explain in plain words what this use case does for service-contract fleet operators, and list what it must never do.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

### PR-OW-032 Draft

```
Role: you assist the Field Service Manager at OmniWorks. Use case: Technician Dispatch Advisor (AIU-OW-07). Using only the approved inputs below, draft the output for distributors and channel partners about upgrade and retrofit kits. Mark anything you are unsure of.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

### PR-OW-033 Check

```
Role: you assist the Field Service Manager at OmniWorks. Use case: Technician Dispatch Advisor (AIU-OW-07). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

### PR-OW-034 Explain a result

```
Role: you assist the Field Service Manager at OmniWorks. Use case: Technician Dispatch Advisor (AIU-OW-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

### PR-OW-035 Escalate

```
Role: you assist the Field Service Manager at OmniWorks. Use case: Technician Dispatch Advisor (AIU-OW-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

## AIU-OW-08 Self-Service Answer Assistant (Recommend)

Owner: AI Self-Service Assistant Owner (OW-A04). Offers an answer from approved articles before a case is opened, and hands over when unsure.

### PR-OW-036 Explain

```
Role: you assist the AI Self-Service Assistant Owner at OmniWorks. Use case: Self-Service Answer Assistant (AIU-OW-08). Explain in plain words what this use case does for OEM and plant-operator buyers, and list what it must never do.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

### PR-OW-037 Draft

```
Role: you assist the AI Self-Service Assistant Owner at OmniWorks. Use case: Self-Service Answer Assistant (AIU-OW-08). Using only the approved inputs below, draft the output for service-contract fleet operators about service-agreement renewals. Mark anything you are unsure of.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

### PR-OW-038 Check

```
Role: you assist the AI Self-Service Assistant Owner at OmniWorks. Use case: Self-Service Answer Assistant (AIU-OW-08). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

### PR-OW-039 Explain a result

```
Role: you assist the AI Self-Service Assistant Owner at OmniWorks. Use case: Self-Service Answer Assistant (AIU-OW-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

### PR-OW-040 Escalate

```
Role: you assist the AI Self-Service Assistant Owner at OmniWorks. Use case: Self-Service Answer Assistant (AIU-OW-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

## AIU-OW-09 Proactive Notice Drafter (Draft)

Owner: Service Operations Lead (OW-R02). Drafts a notice about a known issue or planned work for review.

### PR-OW-041 Explain

```
Role: you assist the Service Operations Lead at OmniWorks. Use case: Proactive Notice Drafter (AIU-OW-09). Explain in plain words what this use case does for distributors and channel partners, and list what it must never do.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

### PR-OW-042 Draft

```
Role: you assist the Service Operations Lead at OmniWorks. Use case: Proactive Notice Drafter (AIU-OW-09). Using only the approved inputs below, draft the output for OEM and plant-operator buyers about spare-parts reorder reminders. Mark anything you are unsure of.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

### PR-OW-043 Check

```
Role: you assist the Service Operations Lead at OmniWorks. Use case: Proactive Notice Drafter (AIU-OW-09). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

### PR-OW-044 Explain a result

```
Role: you assist the Service Operations Lead at OmniWorks. Use case: Proactive Notice Drafter (AIU-OW-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

### PR-OW-045 Escalate

```
Role: you assist the Service Operations Lead at OmniWorks. Use case: Proactive Notice Drafter (AIU-OW-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

## AIU-OW-10 Entitlement Exception Checker (Monitor)

Owner: Contract and Entitlement Analyst (OW-R07). Watches cases handled outside the customer's entitlement and reports them.

### PR-OW-046 Explain

```
Role: you assist the Contract and Entitlement Analyst at OmniWorks. Use case: Entitlement Exception Checker (AIU-OW-10). Explain in plain words what this use case does for service-contract fleet operators, and list what it must never do.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

### PR-OW-047 Draft

```
Role: you assist the Contract and Entitlement Analyst at OmniWorks. Use case: Entitlement Exception Checker (AIU-OW-10). Using only the approved inputs below, draft the output for distributors and channel partners about upgrade and retrofit kits. Mark anything you are unsure of.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

### PR-OW-048 Check

```
Role: you assist the Contract and Entitlement Analyst at OmniWorks. Use case: Entitlement Exception Checker (AIU-OW-10). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

### PR-OW-049 Explain a result

```
Role: you assist the Contract and Entitlement Analyst at OmniWorks. Use case: Entitlement Exception Checker (AIU-OW-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

### PR-OW-050 Escalate

```
Role: you assist the Contract and Entitlement Analyst at OmniWorks. Use case: Entitlement Exception Checker (AIU-OW-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

## AIU-OW-11 Data Hygiene Monitor (Monitor)

Owner: Service Platform Administrator (OW-R09). Tracks duplicates, missing owners and stale records and reports the trend.

### PR-OW-051 Explain

```
Role: you assist the Service Platform Administrator at OmniWorks. Use case: Data Hygiene Monitor (AIU-OW-11). Explain in plain words what this use case does for OEM and plant-operator buyers, and list what it must never do.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

### PR-OW-052 Draft

```
Role: you assist the Service Platform Administrator at OmniWorks. Use case: Data Hygiene Monitor (AIU-OW-11). Using only the approved inputs below, draft the output for service-contract fleet operators about service-agreement renewals. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

### PR-OW-053 Check

```
Role: you assist the Service Platform Administrator at OmniWorks. Use case: Data Hygiene Monitor (AIU-OW-11). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

### PR-OW-054 Explain a result

```
Role: you assist the Service Platform Administrator at OmniWorks. Use case: Data Hygiene Monitor (AIU-OW-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

### PR-OW-055 Escalate

```
Role: you assist the Service Platform Administrator at OmniWorks. Use case: Data Hygiene Monitor (AIU-OW-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

## AIU-OW-12 Fairness and Routing Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OW-A05). Checks whether routing and priority treat customer groups unevenly and reports findings.

### PR-OW-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Fairness and Routing Auditor (AIU-OW-12). Explain in plain words what this use case does for distributors and channel partners, and list what it must never do.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Fairness and Routing Auditor (AIU-OW-12). Using only the approved inputs below, draft the output for OEM and plant-operator buyers about spare-parts reorder reminders. Mark anything you are unsure of.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Fairness and Routing Auditor (AIU-OW-12). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Fairness and Routing Auditor (AIU-OW-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Fairness and Routing Auditor (AIU-OW-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
