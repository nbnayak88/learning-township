# OmniVibe AI prompt library (CRM05)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVC-01 Case Triage Assistant (Recommend)

Owner: AI Case Triage and Routing Steward (OVC-A02). Suggests a type, priority and route for each new case, with the reason, for a person to accept or change.

### PR-OVC-001 Explain

```
Role: you assist the AI Case Triage and Routing Steward at OmniVibe. Use case: Case Triage Assistant (AIU-OVC-01). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

### PR-OVC-002 Draft

```
Role: you assist the AI Case Triage and Routing Steward at OmniVibe. Use case: Case Triage Assistant (AIU-OVC-01). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

### PR-OVC-003 Check

```
Role: you assist the AI Case Triage and Routing Steward at OmniVibe. Use case: Case Triage Assistant (AIU-OVC-01). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

### PR-OVC-004 Explain a result

```
Role: you assist the AI Case Triage and Routing Steward at OmniVibe. Use case: Case Triage Assistant (AIU-OVC-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

### PR-OVC-005 Escalate

```
Role: you assist the AI Case Triage and Routing Steward at OmniVibe. Use case: Case Triage Assistant (AIU-OVC-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

## AIU-OVC-02 Case Summary Drafter (Draft)

Owner: Service Agent (OVC-R03). Drafts a short summary of a case and its history for the agent to check.

### PR-OVC-006 Explain

```
Role: you assist the Service Agent at OmniVibe. Use case: Case Summary Drafter (AIU-OVC-02). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

### PR-OVC-007 Draft

```
Role: you assist the Service Agent at OmniVibe. Use case: Case Summary Drafter (AIU-OVC-02). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

### PR-OVC-008 Check

```
Role: you assist the Service Agent at OmniVibe. Use case: Case Summary Drafter (AIU-OVC-02). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

### PR-OVC-009 Explain a result

```
Role: you assist the Service Agent at OmniVibe. Use case: Case Summary Drafter (AIU-OVC-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

### PR-OVC-010 Escalate

```
Role: you assist the Service Agent at OmniVibe. Use case: Case Summary Drafter (AIU-OVC-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

## AIU-OVC-03 Reply Draft Assistant (Draft)

Owner: AI Knowledge and Reply Reviewer (OVC-A03). Drafts a reply from approved articles and policies for review.

### PR-OVC-011 Explain

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniVibe. Use case: Reply Draft Assistant (AIU-OVC-03). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

### PR-OVC-012 Draft

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniVibe. Use case: Reply Draft Assistant (AIU-OVC-03). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

### PR-OVC-013 Check

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniVibe. Use case: Reply Draft Assistant (AIU-OVC-03). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

### PR-OVC-014 Explain a result

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniVibe. Use case: Reply Draft Assistant (AIU-OVC-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

### PR-OVC-015 Escalate

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniVibe. Use case: Reply Draft Assistant (AIU-OVC-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

## AIU-OVC-04 Knowledge Gap Monitor (Monitor)

Owner: Knowledge Manager (OVC-R05). Flags questions with no matching article and articles that agents often override.

### PR-OVC-016 Explain

```
Role: you assist the Knowledge Manager at OmniVibe. Use case: Knowledge Gap Monitor (AIU-OVC-04). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

### PR-OVC-017 Draft

```
Role: you assist the Knowledge Manager at OmniVibe. Use case: Knowledge Gap Monitor (AIU-OVC-04). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

### PR-OVC-018 Check

```
Role: you assist the Knowledge Manager at OmniVibe. Use case: Knowledge Gap Monitor (AIU-OVC-04). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

### PR-OVC-019 Explain a result

```
Role: you assist the Knowledge Manager at OmniVibe. Use case: Knowledge Gap Monitor (AIU-OVC-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

### PR-OVC-020 Escalate

```
Role: you assist the Knowledge Manager at OmniVibe. Use case: Knowledge Gap Monitor (AIU-OVC-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

## AIU-OVC-05 Service-Level Risk Monitor (Monitor)

Owner: Service Operations Lead (OVC-R02). Flags cases that are near a service limit or have gone quiet.

### PR-OVC-021 Explain

```
Role: you assist the Service Operations Lead at OmniVibe. Use case: Service-Level Risk Monitor (AIU-OVC-05). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

### PR-OVC-022 Draft

```
Role: you assist the Service Operations Lead at OmniVibe. Use case: Service-Level Risk Monitor (AIU-OVC-05). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

### PR-OVC-023 Check

```
Role: you assist the Service Operations Lead at OmniVibe. Use case: Service-Level Risk Monitor (AIU-OVC-05). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

### PR-OVC-024 Explain a result

```
Role: you assist the Service Operations Lead at OmniVibe. Use case: Service-Level Risk Monitor (AIU-OVC-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

### PR-OVC-025 Escalate

```
Role: you assist the Service Operations Lead at OmniVibe. Use case: Service-Level Risk Monitor (AIU-OVC-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

## AIU-OVC-06 Escalation Advisor (Recommend)

Owner: Team Leader and Coach (OVC-R04). Proposes an escalation owner and next step with the reason for a leader to accept.

### PR-OVC-026 Explain

```
Role: you assist the Team Leader and Coach at OmniVibe. Use case: Escalation Advisor (AIU-OVC-06). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

### PR-OVC-027 Draft

```
Role: you assist the Team Leader and Coach at OmniVibe. Use case: Escalation Advisor (AIU-OVC-06). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

### PR-OVC-028 Check

```
Role: you assist the Team Leader and Coach at OmniVibe. Use case: Escalation Advisor (AIU-OVC-06). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

### PR-OVC-029 Explain a result

```
Role: you assist the Team Leader and Coach at OmniVibe. Use case: Escalation Advisor (AIU-OVC-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

### PR-OVC-030 Escalate

```
Role: you assist the Team Leader and Coach at OmniVibe. Use case: Escalation Advisor (AIU-OVC-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

## AIU-OVC-07 Technician Dispatch Advisor (Recommend)

Owner: Field Service Manager (OVC-R06). Suggests a technician and time from skills, location and parts, with the reason.

### PR-OVC-031 Explain

```
Role: you assist the Field Service Manager at OmniVibe. Use case: Technician Dispatch Advisor (AIU-OVC-07). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

### PR-OVC-032 Draft

```
Role: you assist the Field Service Manager at OmniVibe. Use case: Technician Dispatch Advisor (AIU-OVC-07). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

### PR-OVC-033 Check

```
Role: you assist the Field Service Manager at OmniVibe. Use case: Technician Dispatch Advisor (AIU-OVC-07). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

### PR-OVC-034 Explain a result

```
Role: you assist the Field Service Manager at OmniVibe. Use case: Technician Dispatch Advisor (AIU-OVC-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

### PR-OVC-035 Escalate

```
Role: you assist the Field Service Manager at OmniVibe. Use case: Technician Dispatch Advisor (AIU-OVC-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

## AIU-OVC-08 Self-Service Answer Assistant (Recommend)

Owner: AI Self-Service Assistant Owner (OVC-A04). Offers an answer from approved articles before a case is opened, and hands over when unsure.

### PR-OVC-036 Explain

```
Role: you assist the AI Self-Service Assistant Owner at OmniVibe. Use case: Self-Service Answer Assistant (AIU-OVC-08). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

### PR-OVC-037 Draft

```
Role: you assist the AI Self-Service Assistant Owner at OmniVibe. Use case: Self-Service Answer Assistant (AIU-OVC-08). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

### PR-OVC-038 Check

```
Role: you assist the AI Self-Service Assistant Owner at OmniVibe. Use case: Self-Service Answer Assistant (AIU-OVC-08). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

### PR-OVC-039 Explain a result

```
Role: you assist the AI Self-Service Assistant Owner at OmniVibe. Use case: Self-Service Answer Assistant (AIU-OVC-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

### PR-OVC-040 Escalate

```
Role: you assist the AI Self-Service Assistant Owner at OmniVibe. Use case: Self-Service Answer Assistant (AIU-OVC-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

## AIU-OVC-09 Proactive Notice Drafter (Draft)

Owner: Service Operations Lead (OVC-R02). Drafts a notice about a known issue or planned work for review.

### PR-OVC-041 Explain

```
Role: you assist the Service Operations Lead at OmniVibe. Use case: Proactive Notice Drafter (AIU-OVC-09). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

### PR-OVC-042 Draft

```
Role: you assist the Service Operations Lead at OmniVibe. Use case: Proactive Notice Drafter (AIU-OVC-09). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

### PR-OVC-043 Check

```
Role: you assist the Service Operations Lead at OmniVibe. Use case: Proactive Notice Drafter (AIU-OVC-09). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

### PR-OVC-044 Explain a result

```
Role: you assist the Service Operations Lead at OmniVibe. Use case: Proactive Notice Drafter (AIU-OVC-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

### PR-OVC-045 Escalate

```
Role: you assist the Service Operations Lead at OmniVibe. Use case: Proactive Notice Drafter (AIU-OVC-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

## AIU-OVC-10 Entitlement Exception Checker (Monitor)

Owner: Contract and Entitlement Analyst (OVC-R07). Watches cases handled outside the customer's entitlement and reports them.

### PR-OVC-046 Explain

```
Role: you assist the Contract and Entitlement Analyst at OmniVibe. Use case: Entitlement Exception Checker (AIU-OVC-10). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

### PR-OVC-047 Draft

```
Role: you assist the Contract and Entitlement Analyst at OmniVibe. Use case: Entitlement Exception Checker (AIU-OVC-10). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

### PR-OVC-048 Check

```
Role: you assist the Contract and Entitlement Analyst at OmniVibe. Use case: Entitlement Exception Checker (AIU-OVC-10). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

### PR-OVC-049 Explain a result

```
Role: you assist the Contract and Entitlement Analyst at OmniVibe. Use case: Entitlement Exception Checker (AIU-OVC-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

### PR-OVC-050 Escalate

```
Role: you assist the Contract and Entitlement Analyst at OmniVibe. Use case: Entitlement Exception Checker (AIU-OVC-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

## AIU-OVC-11 Data Hygiene Monitor (Monitor)

Owner: Service Platform Administrator (OVC-R09). Tracks duplicates, missing owners and stale records and reports the trend.

### PR-OVC-051 Explain

```
Role: you assist the Service Platform Administrator at OmniVibe. Use case: Data Hygiene Monitor (AIU-OVC-11). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

### PR-OVC-052 Draft

```
Role: you assist the Service Platform Administrator at OmniVibe. Use case: Data Hygiene Monitor (AIU-OVC-11). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

### PR-OVC-053 Check

```
Role: you assist the Service Platform Administrator at OmniVibe. Use case: Data Hygiene Monitor (AIU-OVC-11). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

### PR-OVC-054 Explain a result

```
Role: you assist the Service Platform Administrator at OmniVibe. Use case: Data Hygiene Monitor (AIU-OVC-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

### PR-OVC-055 Escalate

```
Role: you assist the Service Platform Administrator at OmniVibe. Use case: Data Hygiene Monitor (AIU-OVC-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

## AIU-OVC-12 Fairness and Routing Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OVC-A05). Checks whether routing and priority treat customer groups unevenly and reports findings.

### PR-OVC-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Routing Auditor (AIU-OVC-12). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Routing Auditor (AIU-OVC-12). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Routing Auditor (AIU-OVC-12). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Routing Auditor (AIU-OVC-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Routing Auditor (AIU-OVC-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
