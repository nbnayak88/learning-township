# OmniHealth AI prompt library (CRM05)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OHS-01 Case Triage Assistant (Recommend)

Owner: AI Case Triage and Routing Steward (OHS-A02). Suggests a type, priority and route for each new case, with the reason, for a person to accept or change.

### PR-OHS-001 Explain

```
Role: you assist the AI Case Triage and Routing Steward at OmniHealth. Use case: Case Triage Assistant (AIU-OHS-01). Explain in plain words what this use case does for referring physicians and clinics, and list what it must never do.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

### PR-OHS-002 Draft

```
Role: you assist the AI Case Triage and Routing Steward at OmniHealth. Use case: Case Triage Assistant (AIU-OHS-01). Using only the approved inputs below, draft the output for caregivers and family contacts about appointment and follow-up outreach. Mark anything you are unsure of.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

### PR-OHS-003 Check

```
Role: you assist the AI Case Triage and Routing Steward at OmniHealth. Use case: Case Triage Assistant (AIU-OHS-01). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

### PR-OHS-004 Explain a result

```
Role: you assist the AI Case Triage and Routing Steward at OmniHealth. Use case: Case Triage Assistant (AIU-OHS-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

### PR-OHS-005 Escalate

```
Role: you assist the AI Case Triage and Routing Steward at OmniHealth. Use case: Case Triage Assistant (AIU-OHS-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close, delete or reject a case. Reads case fields with a recorded purpose; contact rules in the sector rule apply.

Human check: AI Case Triage and Routing Steward reviews the output before any use.

## AIU-OHS-02 Case Summary Drafter (Draft)

Owner: Service Agent (OHS-R03). Drafts a short summary of a case and its history for the agent to check.

### PR-OHS-006 Explain

```
Role: you assist the Service Agent at OmniHealth. Use case: Case Summary Drafter (AIU-OHS-02). Explain in plain words what this use case does for patients and plan members, and list what it must never do.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

### PR-OHS-007 Draft

```
Role: you assist the Service Agent at OmniHealth. Use case: Case Summary Drafter (AIU-OHS-02). Using only the approved inputs below, draft the output for referring physicians and clinics about wellness programme invitations. Mark anything you are unsure of.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

### PR-OHS-008 Check

```
Role: you assist the Service Agent at OmniHealth. Use case: Case Summary Drafter (AIU-OHS-02). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

### PR-OHS-009 Explain a result

```
Role: you assist the Service Agent at OmniHealth. Use case: Case Summary Drafter (AIU-OHS-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

### PR-OHS-010 Escalate

```
Role: you assist the Service Agent at OmniHealth. Use case: Case Summary Drafter (AIU-OHS-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: write to the case record. Uses supplied records only; marks anything unsure.

Human check: Service Agent reviews the output before any use.

## AIU-OHS-03 Reply Draft Assistant (Draft)

Owner: AI Knowledge and Reply Reviewer (OHS-A03). Drafts a reply from approved articles and policies for review.

### PR-OHS-011 Explain

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniHealth. Use case: Reply Draft Assistant (AIU-OHS-03). Explain in plain words what this use case does for caregivers and family contacts, and list what it must never do.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

### PR-OHS-012 Draft

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniHealth. Use case: Reply Draft Assistant (AIU-OHS-03). Using only the approved inputs below, draft the output for patients and plan members about preventive-care reminders. Mark anything you are unsure of.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

### PR-OHS-013 Check

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniHealth. Use case: Reply Draft Assistant (AIU-OHS-03). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

### PR-OHS-014 Explain a result

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniHealth. Use case: Reply Draft Assistant (AIU-OHS-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

### PR-OHS-015 Escalate

```
Role: you assist the AI Knowledge and Reply Reviewer at OmniHealth. Use case: Reply Draft Assistant (AIU-OHS-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a reply to a customer. Uses approved sources only; an agent approves.

Human check: AI Knowledge and Reply Reviewer reviews the output before any use.

## AIU-OHS-04 Knowledge Gap Monitor (Monitor)

Owner: Knowledge Manager (OHS-R05). Flags questions with no matching article and articles that agents often override.

### PR-OHS-016 Explain

```
Role: you assist the Knowledge Manager at OmniHealth. Use case: Knowledge Gap Monitor (AIU-OHS-04). Explain in plain words what this use case does for referring physicians and clinics, and list what it must never do.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

### PR-OHS-017 Draft

```
Role: you assist the Knowledge Manager at OmniHealth. Use case: Knowledge Gap Monitor (AIU-OHS-04). Using only the approved inputs below, draft the output for caregivers and family contacts about appointment and follow-up outreach. Mark anything you are unsure of.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

### PR-OHS-018 Check

```
Role: you assist the Knowledge Manager at OmniHealth. Use case: Knowledge Gap Monitor (AIU-OHS-04). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

### PR-OHS-019 Explain a result

```
Role: you assist the Knowledge Manager at OmniHealth. Use case: Knowledge Gap Monitor (AIU-OHS-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

### PR-OHS-020 Escalate

```
Role: you assist the Knowledge Manager at OmniHealth. Use case: Knowledge Gap Monitor (AIU-OHS-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or retire an article. Read-only; flags go to the knowledge manager.

Human check: Knowledge Manager reviews the output before any use.

## AIU-OHS-05 Service-Level Risk Monitor (Monitor)

Owner: Service Operations Lead (OHS-R02). Flags cases that are near a service limit or have gone quiet.

### PR-OHS-021 Explain

```
Role: you assist the Service Operations Lead at OmniHealth. Use case: Service-Level Risk Monitor (AIU-OHS-05). Explain in plain words what this use case does for patients and plan members, and list what it must never do.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

### PR-OHS-022 Draft

```
Role: you assist the Service Operations Lead at OmniHealth. Use case: Service-Level Risk Monitor (AIU-OHS-05). Using only the approved inputs below, draft the output for referring physicians and clinics about wellness programme invitations. Mark anything you are unsure of.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

### PR-OHS-023 Check

```
Role: you assist the Service Operations Lead at OmniHealth. Use case: Service-Level Risk Monitor (AIU-OHS-05). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

### PR-OHS-024 Explain a result

```
Role: you assist the Service Operations Lead at OmniHealth. Use case: Service-Level Risk Monitor (AIU-OHS-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

### PR-OHS-025 Escalate

```
Role: you assist the Service Operations Lead at OmniHealth. Use case: Service-Level Risk Monitor (AIU-OHS-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a priority or a limit. Read-only; flags go to the lead.

Human check: Service Operations Lead reviews the output before any use.

## AIU-OHS-06 Escalation Advisor (Recommend)

Owner: Team Leader and Coach (OHS-R04). Proposes an escalation owner and next step with the reason for a leader to accept.

### PR-OHS-026 Explain

```
Role: you assist the Team Leader and Coach at OmniHealth. Use case: Escalation Advisor (AIU-OHS-06). Explain in plain words what this use case does for caregivers and family contacts, and list what it must never do.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

### PR-OHS-027 Draft

```
Role: you assist the Team Leader and Coach at OmniHealth. Use case: Escalation Advisor (AIU-OHS-06). Using only the approved inputs below, draft the output for patients and plan members about preventive-care reminders. Mark anything you are unsure of.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

### PR-OHS-028 Check

```
Role: you assist the Team Leader and Coach at OmniHealth. Use case: Escalation Advisor (AIU-OHS-06). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

### PR-OHS-029 Explain a result

```
Role: you assist the Team Leader and Coach at OmniHealth. Use case: Escalation Advisor (AIU-OHS-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

### PR-OHS-030 Escalate

```
Role: you assist the Team Leader and Coach at OmniHealth. Use case: Escalation Advisor (AIU-OHS-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reassign a case. Suggestions only; the leader decides.

Human check: Team Leader and Coach reviews the output before any use.

## AIU-OHS-07 Technician Dispatch Advisor (Recommend)

Owner: Field Service Manager (OHS-R06). Suggests a technician and time from skills, location and parts, with the reason.

### PR-OHS-031 Explain

```
Role: you assist the Field Service Manager at OmniHealth. Use case: Technician Dispatch Advisor (AIU-OHS-07). Explain in plain words what this use case does for referring physicians and clinics, and list what it must never do.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

### PR-OHS-032 Draft

```
Role: you assist the Field Service Manager at OmniHealth. Use case: Technician Dispatch Advisor (AIU-OHS-07). Using only the approved inputs below, draft the output for caregivers and family contacts about appointment and follow-up outreach. Mark anything you are unsure of.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

### PR-OHS-033 Check

```
Role: you assist the Field Service Manager at OmniHealth. Use case: Technician Dispatch Advisor (AIU-OHS-07). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

### PR-OHS-034 Explain a result

```
Role: you assist the Field Service Manager at OmniHealth. Use case: Technician Dispatch Advisor (AIU-OHS-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

### PR-OHS-035 Escalate

```
Role: you assist the Field Service Manager at OmniHealth. Use case: Technician Dispatch Advisor (AIU-OHS-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: confirm a visit to a customer. Reads schedule and stock data; the manager decides.

Human check: Field Service Manager reviews the output before any use.

## AIU-OHS-08 Self-Service Answer Assistant (Recommend)

Owner: AI Self-Service Assistant Owner (OHS-A04). Offers an answer from approved articles before a case is opened, and hands over when unsure.

### PR-OHS-036 Explain

```
Role: you assist the AI Self-Service Assistant Owner at OmniHealth. Use case: Self-Service Answer Assistant (AIU-OHS-08). Explain in plain words what this use case does for patients and plan members, and list what it must never do.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

### PR-OHS-037 Draft

```
Role: you assist the AI Self-Service Assistant Owner at OmniHealth. Use case: Self-Service Answer Assistant (AIU-OHS-08). Using only the approved inputs below, draft the output for referring physicians and clinics about wellness programme invitations. Mark anything you are unsure of.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

### PR-OHS-038 Check

```
Role: you assist the AI Self-Service Assistant Owner at OmniHealth. Use case: Self-Service Answer Assistant (AIU-OHS-08). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

### PR-OHS-039 Explain a result

```
Role: you assist the AI Self-Service Assistant Owner at OmniHealth. Use case: Self-Service Answer Assistant (AIU-OHS-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

### PR-OHS-040 Escalate

```
Role: you assist the AI Self-Service Assistant Owner at OmniHealth. Use case: Self-Service Answer Assistant (AIU-OHS-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: make a commitment or refund. Stays within approved sources and contact rules; every answer is logged.

Human check: AI Self-Service Assistant Owner reviews the output before any use.

## AIU-OHS-09 Proactive Notice Drafter (Draft)

Owner: Service Operations Lead (OHS-R02). Drafts a notice about a known issue or planned work for review.

### PR-OHS-041 Explain

```
Role: you assist the Service Operations Lead at OmniHealth. Use case: Proactive Notice Drafter (AIU-OHS-09). Explain in plain words what this use case does for caregivers and family contacts, and list what it must never do.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

### PR-OHS-042 Draft

```
Role: you assist the Service Operations Lead at OmniHealth. Use case: Proactive Notice Drafter (AIU-OHS-09). Using only the approved inputs below, draft the output for patients and plan members about preventive-care reminders. Mark anything you are unsure of.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

### PR-OHS-043 Check

```
Role: you assist the Service Operations Lead at OmniHealth. Use case: Proactive Notice Drafter (AIU-OHS-09). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

### PR-OHS-044 Explain a result

```
Role: you assist the Service Operations Lead at OmniHealth. Use case: Proactive Notice Drafter (AIU-OHS-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

### PR-OHS-045 Escalate

```
Role: you assist the Service Operations Lead at OmniHealth. Use case: Proactive Notice Drafter (AIU-OHS-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a notice. Uses the incident record only; an owner approves.

Human check: Service Operations Lead reviews the output before any use.

## AIU-OHS-10 Entitlement Exception Checker (Monitor)

Owner: Contract and Entitlement Analyst (OHS-R07). Watches cases handled outside the customer's entitlement and reports them.

### PR-OHS-046 Explain

```
Role: you assist the Contract and Entitlement Analyst at OmniHealth. Use case: Entitlement Exception Checker (AIU-OHS-10). Explain in plain words what this use case does for referring physicians and clinics, and list what it must never do.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

### PR-OHS-047 Draft

```
Role: you assist the Contract and Entitlement Analyst at OmniHealth. Use case: Entitlement Exception Checker (AIU-OHS-10). Using only the approved inputs below, draft the output for caregivers and family contacts about appointment and follow-up outreach. Mark anything you are unsure of.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

### PR-OHS-048 Check

```
Role: you assist the Contract and Entitlement Analyst at OmniHealth. Use case: Entitlement Exception Checker (AIU-OHS-10). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

### PR-OHS-049 Explain a result

```
Role: you assist the Contract and Entitlement Analyst at OmniHealth. Use case: Entitlement Exception Checker (AIU-OHS-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

### PR-OHS-050 Escalate

```
Role: you assist the Contract and Entitlement Analyst at OmniHealth. Use case: Entitlement Exception Checker (AIU-OHS-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change an entitlement. Read-only; exceptions go to the analyst.

Human check: Contract and Entitlement Analyst reviews the output before any use.

## AIU-OHS-11 Data Hygiene Monitor (Monitor)

Owner: Service Platform Administrator (OHS-R09). Tracks duplicates, missing owners and stale records and reports the trend.

### PR-OHS-051 Explain

```
Role: you assist the Service Platform Administrator at OmniHealth. Use case: Data Hygiene Monitor (AIU-OHS-11). Explain in plain words what this use case does for patients and plan members, and list what it must never do.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

### PR-OHS-052 Draft

```
Role: you assist the Service Platform Administrator at OmniHealth. Use case: Data Hygiene Monitor (AIU-OHS-11). Using only the approved inputs below, draft the output for referring physicians and clinics about wellness programme invitations. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

### PR-OHS-053 Check

```
Role: you assist the Service Platform Administrator at OmniHealth. Use case: Data Hygiene Monitor (AIU-OHS-11). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

### PR-OHS-054 Explain a result

```
Role: you assist the Service Platform Administrator at OmniHealth. Use case: Data Hygiene Monitor (AIU-OHS-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

### PR-OHS-055 Escalate

```
Role: you assist the Service Platform Administrator at OmniHealth. Use case: Data Hygiene Monitor (AIU-OHS-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Service Platform Administrator reviews the output before any use.

## AIU-OHS-12 Fairness and Routing Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OHS-A05). Checks whether routing and priority treat customer groups unevenly and reports findings.

### PR-OHS-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Fairness and Routing Auditor (AIU-OHS-12). Explain in plain words what this use case does for caregivers and family contacts, and list what it must never do.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Fairness and Routing Auditor (AIU-OHS-12). Using only the approved inputs below, draft the output for patients and plan members about preventive-care reminders. Mark anything you are unsure of.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Fairness and Routing Auditor (AIU-OHS-12). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Fairness and Routing Auditor (AIU-OHS-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OHS-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniHealth. Use case: Fairness and Routing Auditor (AIU-OHS-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a route or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
