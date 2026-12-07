# OmniHealth AI prompt library (CRM08)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OHS-01 Master Data Quality Monitor (Monitor)

Owner: Customer Master Data Steward (OHS-R03). Tracks duplicates, missing partner functions and stale records and reports the trend.

### PR-OHS-001 Explain

```
Role: you assist the Customer Master Data Steward at OmniHealth. Use case: Master Data Quality Monitor (AIU-OHS-01). Explain in plain words what this use case does for referring physicians and clinics, and list what it must never do.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OHS-002 Draft

```
Role: you assist the Customer Master Data Steward at OmniHealth. Use case: Master Data Quality Monitor (AIU-OHS-01). Using only the approved inputs below, draft the output for caregivers and family contacts about appointment and follow-up outreach. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OHS-003 Check

```
Role: you assist the Customer Master Data Steward at OmniHealth. Use case: Master Data Quality Monitor (AIU-OHS-01). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OHS-004 Explain a result

```
Role: you assist the Customer Master Data Steward at OmniHealth. Use case: Master Data Quality Monitor (AIU-OHS-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OHS-005 Escalate

```
Role: you assist the Customer Master Data Steward at OmniHealth. Use case: Master Data Quality Monitor (AIU-OHS-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

## AIU-OHS-02 Order Rejection Explainer (Draft)

Owner: Order Operations Lead (OHS-R02). Drafts a plain reason for a rejected or held order for an agent to check.

### PR-OHS-006 Explain

```
Role: you assist the Order Operations Lead at OmniHealth. Use case: Order Rejection Explainer (AIU-OHS-02). Explain in plain words what this use case does for patients and plan members, and list what it must never do.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OHS-007 Draft

```
Role: you assist the Order Operations Lead at OmniHealth. Use case: Order Rejection Explainer (AIU-OHS-02). Using only the approved inputs below, draft the output for referring physicians and clinics about wellness programme invitations. Mark anything you are unsure of.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OHS-008 Check

```
Role: you assist the Order Operations Lead at OmniHealth. Use case: Order Rejection Explainer (AIU-OHS-02). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OHS-009 Explain a result

```
Role: you assist the Order Operations Lead at OmniHealth. Use case: Order Rejection Explainer (AIU-OHS-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OHS-010 Escalate

```
Role: you assist the Order Operations Lead at OmniHealth. Use case: Order Rejection Explainer (AIU-OHS-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

## AIU-OHS-03 Duplicate Order Detector (Monitor)

Owner: Integration Lead for Channels, OMS and ERP (OHS-R10). Flags orders that look like repeats of one already accepted.

### PR-OHS-011 Explain

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniHealth. Use case: Duplicate Order Detector (AIU-OHS-03). Explain in plain words what this use case does for caregivers and family contacts, and list what it must never do.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OHS-012 Draft

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniHealth. Use case: Duplicate Order Detector (AIU-OHS-03). Using only the approved inputs below, draft the output for patients and plan members about preventive-care reminders. Mark anything you are unsure of.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OHS-013 Check

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniHealth. Use case: Duplicate Order Detector (AIU-OHS-03). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OHS-014 Explain a result

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniHealth. Use case: Duplicate Order Detector (AIU-OHS-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OHS-015 Escalate

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniHealth. Use case: Duplicate Order Detector (AIU-OHS-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

## AIU-OHS-04 Promise Accuracy Monitor (Monitor)

Owner: Availability and Promise Planner (OHS-R05). Compares promised dates with delivered dates and reports the gap by cause.

### PR-OHS-016 Explain

```
Role: you assist the Availability and Promise Planner at OmniHealth. Use case: Promise Accuracy Monitor (AIU-OHS-04). Explain in plain words what this use case does for referring physicians and clinics, and list what it must never do.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OHS-017 Draft

```
Role: you assist the Availability and Promise Planner at OmniHealth. Use case: Promise Accuracy Monitor (AIU-OHS-04). Using only the approved inputs below, draft the output for caregivers and family contacts about appointment and follow-up outreach. Mark anything you are unsure of.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OHS-018 Check

```
Role: you assist the Availability and Promise Planner at OmniHealth. Use case: Promise Accuracy Monitor (AIU-OHS-04). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OHS-019 Explain a result

```
Role: you assist the Availability and Promise Planner at OmniHealth. Use case: Promise Accuracy Monitor (AIU-OHS-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OHS-020 Escalate

```
Role: you assist the Availability and Promise Planner at OmniHealth. Use case: Promise Accuracy Monitor (AIU-OHS-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

## AIU-OHS-05 Promise Advisor (Recommend)

Owner: AI Promise and Sourcing Steward (OHS-A02). Suggests a delivery date and basis for an order line, for a person to accept.

### PR-OHS-021 Explain

```
Role: you assist the AI Promise and Sourcing Steward at OmniHealth. Use case: Promise Advisor (AIU-OHS-05). Explain in plain words what this use case does for patients and plan members, and list what it must never do.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OHS-022 Draft

```
Role: you assist the AI Promise and Sourcing Steward at OmniHealth. Use case: Promise Advisor (AIU-OHS-05). Using only the approved inputs below, draft the output for referring physicians and clinics about wellness programme invitations. Mark anything you are unsure of.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OHS-023 Check

```
Role: you assist the AI Promise and Sourcing Steward at OmniHealth. Use case: Promise Advisor (AIU-OHS-05). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OHS-024 Explain a result

```
Role: you assist the AI Promise and Sourcing Steward at OmniHealth. Use case: Promise Advisor (AIU-OHS-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OHS-025 Escalate

```
Role: you assist the AI Promise and Sourcing Steward at OmniHealth. Use case: Promise Advisor (AIU-OHS-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

## AIU-OHS-06 Sourcing Rule Simulator (Recommend)

Owner: Sourcing and Fulfilment Planner (OHS-R06). Shows the cost and delivery effect of a sourcing rule change before release, with the assumptions.

### PR-OHS-026 Explain

```
Role: you assist the Sourcing and Fulfilment Planner at OmniHealth. Use case: Sourcing Rule Simulator (AIU-OHS-06). Explain in plain words what this use case does for caregivers and family contacts, and list what it must never do.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OHS-027 Draft

```
Role: you assist the Sourcing and Fulfilment Planner at OmniHealth. Use case: Sourcing Rule Simulator (AIU-OHS-06). Using only the approved inputs below, draft the output for patients and plan members about preventive-care reminders. Mark anything you are unsure of.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OHS-028 Check

```
Role: you assist the Sourcing and Fulfilment Planner at OmniHealth. Use case: Sourcing Rule Simulator (AIU-OHS-06). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OHS-029 Explain a result

```
Role: you assist the Sourcing and Fulfilment Planner at OmniHealth. Use case: Sourcing Rule Simulator (AIU-OHS-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OHS-030 Escalate

```
Role: you assist the Sourcing and Fulfilment Planner at OmniHealth. Use case: Sourcing Rule Simulator (AIU-OHS-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

## AIU-OHS-07 Delay Notice Drafter (Draft)

Owner: AI Status Message Owner (OHS-A04). Drafts a delay message with the new date and the options available, for review.

### PR-OHS-031 Explain

```
Role: you assist the AI Status Message Owner at OmniHealth. Use case: Delay Notice Drafter (AIU-OHS-07). Explain in plain words what this use case does for referring physicians and clinics, and list what it must never do.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OHS-032 Draft

```
Role: you assist the AI Status Message Owner at OmniHealth. Use case: Delay Notice Drafter (AIU-OHS-07). Using only the approved inputs below, draft the output for caregivers and family contacts about appointment and follow-up outreach. Mark anything you are unsure of.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OHS-033 Check

```
Role: you assist the AI Status Message Owner at OmniHealth. Use case: Delay Notice Drafter (AIU-OHS-07). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OHS-034 Explain a result

```
Role: you assist the AI Status Message Owner at OmniHealth. Use case: Delay Notice Drafter (AIU-OHS-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OHS-035 Escalate

```
Role: you assist the AI Status Message Owner at OmniHealth. Use case: Delay Notice Drafter (AIU-OHS-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

## AIU-OHS-08 Return Path Advisor (Recommend)

Owner: Logistics and Returns Coordinator (OHS-R07). Suggests a return path, refund or replacement with the reason, within written rules.

### PR-OHS-036 Explain

```
Role: you assist the Logistics and Returns Coordinator at OmniHealth. Use case: Return Path Advisor (AIU-OHS-08). Explain in plain words what this use case does for patients and plan members, and list what it must never do.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OHS-037 Draft

```
Role: you assist the Logistics and Returns Coordinator at OmniHealth. Use case: Return Path Advisor (AIU-OHS-08). Using only the approved inputs below, draft the output for referring physicians and clinics about wellness programme invitations. Mark anything you are unsure of.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OHS-038 Check

```
Role: you assist the Logistics and Returns Coordinator at OmniHealth. Use case: Return Path Advisor (AIU-OHS-08). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OHS-039 Explain a result

```
Role: you assist the Logistics and Returns Coordinator at OmniHealth. Use case: Return Path Advisor (AIU-OHS-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OHS-040 Escalate

```
Role: you assist the Logistics and Returns Coordinator at OmniHealth. Use case: Return Path Advisor (AIU-OHS-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

## AIU-OHS-09 Credit Block Triage Assistant (Recommend)

Owner: Credit and Billing Controller (OHS-R08). Suggests an owner and a reason for each credit block, for a person to accept.

### PR-OHS-041 Explain

```
Role: you assist the Credit and Billing Controller at OmniHealth. Use case: Credit Block Triage Assistant (AIU-OHS-09). Explain in plain words what this use case does for caregivers and family contacts, and list what it must never do.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OHS-042 Draft

```
Role: you assist the Credit and Billing Controller at OmniHealth. Use case: Credit Block Triage Assistant (AIU-OHS-09). Using only the approved inputs below, draft the output for patients and plan members about preventive-care reminders. Mark anything you are unsure of.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OHS-043 Check

```
Role: you assist the Credit and Billing Controller at OmniHealth. Use case: Credit Block Triage Assistant (AIU-OHS-09). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OHS-044 Explain a result

```
Role: you assist the Credit and Billing Controller at OmniHealth. Use case: Credit Block Triage Assistant (AIU-OHS-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OHS-045 Escalate

```
Role: you assist the Credit and Billing Controller at OmniHealth. Use case: Credit Block Triage Assistant (AIU-OHS-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

## AIU-OHS-10 Order-to-Invoice Reconciler (Monitor)

Owner: Credit and Billing Controller (OHS-R08). Compares orders, deliveries and invoices and reports differences.

### PR-OHS-046 Explain

```
Role: you assist the Credit and Billing Controller at OmniHealth. Use case: Order-to-Invoice Reconciler (AIU-OHS-10). Explain in plain words what this use case does for referring physicians and clinics, and list what it must never do.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OHS-047 Draft

```
Role: you assist the Credit and Billing Controller at OmniHealth. Use case: Order-to-Invoice Reconciler (AIU-OHS-10). Using only the approved inputs below, draft the output for caregivers and family contacts about appointment and follow-up outreach. Mark anything you are unsure of.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OHS-048 Check

```
Role: you assist the Credit and Billing Controller at OmniHealth. Use case: Order-to-Invoice Reconciler (AIU-OHS-10). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OHS-049 Explain a result

```
Role: you assist the Credit and Billing Controller at OmniHealth. Use case: Order-to-Invoice Reconciler (AIU-OHS-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OHS-050 Escalate

```
Role: you assist the Credit and Billing Controller at OmniHealth. Use case: Order-to-Invoice Reconciler (AIU-OHS-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

## AIU-OHS-11 Stuck Order Monitor (Monitor)

Owner: AI Exception Triage Reviewer (OHS-A03). Flags orders that are late, inconsistent between systems or waiting without an owner.

### PR-OHS-051 Explain

```
Role: you assist the AI Exception Triage Reviewer at OmniHealth. Use case: Stuck Order Monitor (AIU-OHS-11). Explain in plain words what this use case does for patients and plan members, and list what it must never do.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OHS-052 Draft

```
Role: you assist the AI Exception Triage Reviewer at OmniHealth. Use case: Stuck Order Monitor (AIU-OHS-11). Using only the approved inputs below, draft the output for referring physicians and clinics about wellness programme invitations. Mark anything you are unsure of.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OHS-053 Check

```
Role: you assist the AI Exception Triage Reviewer at OmniHealth. Use case: Stuck Order Monitor (AIU-OHS-11). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OHS-054 Explain a result

```
Role: you assist the AI Exception Triage Reviewer at OmniHealth. Use case: Stuck Order Monitor (AIU-OHS-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OHS-055 Escalate

```
Role: you assist the AI Exception Triage Reviewer at OmniHealth. Use case: Stuck Order Monitor (AIU-OHS-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

## AIU-OHS-12 Exception Recovery Advisor (Recommend)

Owner: AI Order Agent Owner (OHS-A01). Suggests a substitute, split or cancel with the reason, within written limits, for an agent to accept.

### PR-OHS-056 Explain

```
Role: you assist the AI Order Agent Owner at OmniHealth. Use case: Exception Recovery Advisor (AIU-OHS-12). Explain in plain words what this use case does for caregivers and family contacts, and list what it must never do.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OHS-057 Draft

```
Role: you assist the AI Order Agent Owner at OmniHealth. Use case: Exception Recovery Advisor (AIU-OHS-12). Using only the approved inputs below, draft the output for patients and plan members about preventive-care reminders. Mark anything you are unsure of.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OHS-058 Check

```
Role: you assist the AI Order Agent Owner at OmniHealth. Use case: Exception Recovery Advisor (AIU-OHS-12). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OHS-059 Explain a result

```
Role: you assist the AI Order Agent Owner at OmniHealth. Use case: Exception Recovery Advisor (AIU-OHS-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OHS-060 Escalate

```
Role: you assist the AI Order Agent Owner at OmniHealth. Use case: Exception Recovery Advisor (AIU-OHS-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.
