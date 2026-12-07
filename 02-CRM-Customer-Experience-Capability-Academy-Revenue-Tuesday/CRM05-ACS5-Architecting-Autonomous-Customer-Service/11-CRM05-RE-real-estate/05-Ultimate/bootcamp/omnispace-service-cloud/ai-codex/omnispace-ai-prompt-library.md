# OmniSpace AI prompt library (CRM05)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OSP-01 Case Triage Assistant (Recommend)

Owner: AI Case Triage and Routing Steward (OSP-A02). Suggests a type, priority and route for each new case, with the reason, for a person to accept or change.

### PR-OSP-001 Explain

```
Role: you assist the AI Case Triage and Routing Steward at OmniSpace. Use case: Case Triage Assistant (AIU-OSP-01). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

### PR-OSP-002 Draft

```
Role: you assist the AI Case Triage and Routing Steward at OmniSpace. Use case: Case Triage Assistant (AIU-OSP-01). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

### PR-OSP-003 Check

```
Role: you assist the AI Case Triage and Routing Steward at OmniSpace. Use case: Case Triage Assistant (AIU-OSP-01). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

### PR-OSP-004 Explain a result

```
Role: you assist the AI Case Triage and Routing Steward at OmniSpace. Use case: Case Triage Assistant (AIU-OSP-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

### PR-OSP-005 Escalate

```
Role: you assist the AI Case Triage and Routing Steward at OmniSpace. Use case: Case Triage Assistant (AIU-OSP-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

## AIU-OSP-02 Case Summary Drafter (Draft)

Owner: Service Agent (OSP-R03). Drafts a short summary of a case and its history for the agent to check.

### PR-OSP-006 Explain

```
Role: you assist the Service Agent at OmniSpace. Use case: Case Summary Drafter (AIU-OSP-02). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

### PR-OSP-007 Draft

```
Role: you assist the Service Agent at OmniSpace. Use case: Case Summary Drafter (AIU-OSP-02). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

### PR-OSP-008 Check

```
Role: you assist the Service Agent at OmniSpace. Use case: Case Summary Drafter (AIU-OSP-02). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

### PR-OSP-009 Explain a result

```
Role: you assist the Service Agent at OmniSpace. Use case: Case Summary Drafter (AIU-OSP-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

### PR-OSP-010 Escalate

```
Role: you assist the Service Agent at OmniSpace. Use case: Case Summary Drafter (AIU-OSP-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

## AIU-OSP-03 Reply Draft Assistant (Draft)

Owner: AI Knowledge and Reply Reviewer (OSP-A03). Drafts a reply from approved articles and policies for review.

### PR-OSP-011 Explain

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniSpace. Use case: Reply Draft Assistant (AIU-OSP-03). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

### PR-OSP-012 Draft

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniSpace. Use case: Reply Draft Assistant (AIU-OSP-03). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

### PR-OSP-013 Check

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniSpace. Use case: Reply Draft Assistant (AIU-OSP-03). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

### PR-OSP-014 Explain a result

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniSpace. Use case: Reply Draft Assistant (AIU-OSP-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

### PR-OSP-015 Escalate

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniSpace. Use case: Reply Draft Assistant (AIU-OSP-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

## AIU-OSP-04 Knowledge Gap Monitor (Monitor)

Owner: Knowledge Manager (OSP-R05). Flags questions with no matching article and articles that agents often override.

### PR-OSP-016 Explain

```
Role: you assist the Knowledge Manager at OmniSpace. Use case: Knowledge Gap Monitor (AIU-OSP-04). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

### PR-OSP-017 Draft

```
Role: you assist the Knowledge Manager at OmniSpace. Use case: Knowledge Gap Monitor (AIU-OSP-04). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

### PR-OSP-018 Check

```
Role: you assist the Knowledge Manager at OmniSpace. Use case: Knowledge Gap Monitor (AIU-OSP-04). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

### PR-OSP-019 Explain a result

```
Role: you assist the Knowledge Manager at OmniSpace. Use case: Knowledge Gap Monitor (AIU-OSP-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

### PR-OSP-020 Escalate

```
Role: you assist the Knowledge Manager at OmniSpace. Use case: Knowledge Gap Monitor (AIU-OSP-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

## AIU-OSP-05 Service-Level Risk Monitor (Monitor)

Owner: Service Operations Lead (OSP-R02). Flags cases that are near a service limit or have gone quiet.

### PR-OSP-021 Explain

```
Role: you assist the Service Operations Lead at OmniSpace. Use case: Service-Level Risk Monitor (AIU-OSP-05). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

### PR-OSP-022 Draft

```
Role: you assist the Service Operations Lead at OmniSpace. Use case: Service-Level Risk Monitor (AIU-OSP-05). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

### PR-OSP-023 Check

```
Role: you assist the Service Operations Lead at OmniSpace. Use case: Service-Level Risk Monitor (AIU-OSP-05). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

### PR-OSP-024 Explain a result

```
Role: you assist the Service Operations Lead at OmniSpace. Use case: Service-Level Risk Monitor (AIU-OSP-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

### PR-OSP-025 Escalate

```
Role: you assist the Service Operations Lead at OmniSpace. Use case: Service-Level Risk Monitor (AIU-OSP-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

## AIU-OSP-06 Escalation Advisor (Recommend)

Owner: Team Leader and Coach (OSP-R04). Proposes an escalation owner and next step with the reason for a leader to accept.

### PR-OSP-026 Explain

```
Role: you assist the Team Leader and Coach at OmniSpace. Use case: Escalation Advisor (AIU-OSP-06). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

### PR-OSP-027 Draft

```
Role: you assist the Team Leader and Coach at OmniSpace. Use case: Escalation Advisor (AIU-OSP-06). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

### PR-OSP-028 Check

```
Role: you assist the Team Leader and Coach at OmniSpace. Use case: Escalation Advisor (AIU-OSP-06). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

### PR-OSP-029 Explain a result

```
Role: you assist the Team Leader and Coach at OmniSpace. Use case: Escalation Advisor (AIU-OSP-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

### PR-OSP-030 Escalate

```
Role: you assist the Team Leader and Coach at OmniSpace. Use case: Escalation Advisor (AIU-OSP-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

## AIU-OSP-07 Technician Dispatch Advisor (Recommend)

Owner: Field Service Manager (OSP-R06). Suggests a technician and time from skills, location and parts, with the reason.

### PR-OSP-031 Explain

```
Role: you assist the Field Service Manager at OmniSpace. Use case: Technician Dispatch Advisor (AIU-OSP-07). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

### PR-OSP-032 Draft

```
Role: you assist the Field Service Manager at OmniSpace. Use case: Technician Dispatch Advisor (AIU-OSP-07). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

### PR-OSP-033 Check

```
Role: you assist the Field Service Manager at OmniSpace. Use case: Technician Dispatch Advisor (AIU-OSP-07). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

### PR-OSP-034 Explain a result

```
Role: you assist the Field Service Manager at OmniSpace. Use case: Technician Dispatch Advisor (AIU-OSP-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

### PR-OSP-035 Escalate

```
Role: you assist the Field Service Manager at OmniSpace. Use case: Technician Dispatch Advisor (AIU-OSP-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

## AIU-OSP-08 Self-Service Answer Assistant (Recommend)

Owner: AI Self-Service Assistant Owner (OSP-A04). Offers an answer from approved articles before a case is opened, and hands over when unsure.

### PR-OSP-036 Explain

```
Role: you assist the AI Self-Service Assistant Owner at OmniSpace. Use case: Self-Service Answer Assistant (AIU-OSP-08). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

### PR-OSP-037 Draft

```
Role: you assist the AI Self-Service Assistant Owner at OmniSpace. Use case: Self-Service Answer Assistant (AIU-OSP-08). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

### PR-OSP-038 Check

```
Role: you assist the AI Self-Service Assistant Owner at OmniSpace. Use case: Self-Service Answer Assistant (AIU-OSP-08). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

### PR-OSP-039 Explain a result

```
Role: you assist the AI Self-Service Assistant Owner at OmniSpace. Use case: Self-Service Answer Assistant (AIU-OSP-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

### PR-OSP-040 Escalate

```
Role: you assist the AI Self-Service Assistant Owner at OmniSpace. Use case: Self-Service Answer Assistant (AIU-OSP-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

## AIU-OSP-09 Proactive Notice Drafter (Draft)

Owner: Service Operations Lead (OSP-R02). Drafts a notice about a known issue or planned work for review.

### PR-OSP-041 Explain

```
Role: you assist the Service Operations Lead at OmniSpace. Use case: Proactive Notice Drafter (AIU-OSP-09). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

### PR-OSP-042 Draft

```
Role: you assist the Service Operations Lead at OmniSpace. Use case: Proactive Notice Drafter (AIU-OSP-09). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

### PR-OSP-043 Check

```
Role: you assist the Service Operations Lead at OmniSpace. Use case: Proactive Notice Drafter (AIU-OSP-09). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

### PR-OSP-044 Explain a result

```
Role: you assist the Service Operations Lead at OmniSpace. Use case: Proactive Notice Drafter (AIU-OSP-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

### PR-OSP-045 Escalate

```
Role: you assist the Service Operations Lead at OmniSpace. Use case: Proactive Notice Drafter (AIU-OSP-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

## AIU-OSP-10 Entitlement Exception Checker (Monitor)

Owner: Contract and Entitlement Analyst (OSP-R07). Watches cases handled outside the customer's entitlement and reports them.

### PR-OSP-046 Explain

```
Role: you assist the Contract and Entitlement Analyst at OmniSpace. Use case: Entitlement Exception Checker (AIU-OSP-10). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

### PR-OSP-047 Draft

```
Role: you assist the Contract and Entitlement Analyst at OmniSpace. Use case: Entitlement Exception Checker (AIU-OSP-10). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

### PR-OSP-048 Check

```
Role: you assist the Contract and Entitlement Analyst at OmniSpace. Use case: Entitlement Exception Checker (AIU-OSP-10). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

### PR-OSP-049 Explain a result

```
Role: you assist the Contract and Entitlement Analyst at OmniSpace. Use case: Entitlement Exception Checker (AIU-OSP-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

### PR-OSP-050 Escalate

```
Role: you assist the Contract and Entitlement Analyst at OmniSpace. Use case: Entitlement Exception Checker (AIU-OSP-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

## AIU-OSP-11 Data Hygiene Monitor (Monitor)

Owner: Service Platform Administrator (OSP-R09). Tracks duplicates, missing owners and stale records and reports the trend.

### PR-OSP-051 Explain

```
Role: you assist the Service Platform Administrator at OmniSpace. Use case: Data Hygiene Monitor (AIU-OSP-11). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

### PR-OSP-052 Draft

```
Role: you assist the Service Platform Administrator at OmniSpace. Use case: Data Hygiene Monitor (AIU-OSP-11). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

### PR-OSP-053 Check

```
Role: you assist the Service Platform Administrator at OmniSpace. Use case: Data Hygiene Monitor (AIU-OSP-11). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

### PR-OSP-054 Explain a result

```
Role: you assist the Service Platform Administrator at OmniSpace. Use case: Data Hygiene Monitor (AIU-OSP-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

### PR-OSP-055 Escalate

```
Role: you assist the Service Platform Administrator at OmniSpace. Use case: Data Hygiene Monitor (AIU-OSP-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

## AIU-OSP-12 Fairness and Routing Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OSP-A05). Checks whether routing and priority treat customer groups unevenly and reports findings.

### PR-OSP-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Fairness and Routing Auditor (AIU-OSP-12). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Fairness and Routing Auditor (AIU-OSP-12). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Fairness and Routing Auditor (AIU-OSP-12). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Fairness and Routing Auditor (AIU-OSP-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Fairness and Routing Auditor (AIU-OSP-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
