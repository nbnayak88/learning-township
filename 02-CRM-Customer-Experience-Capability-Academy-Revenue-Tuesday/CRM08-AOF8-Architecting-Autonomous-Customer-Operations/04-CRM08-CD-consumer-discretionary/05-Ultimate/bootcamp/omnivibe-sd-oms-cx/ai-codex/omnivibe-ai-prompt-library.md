# OmniVibe AI prompt library (CRM08)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVC-01 Master Data Quality Monitor (Monitor)

Owner: Customer Master Data Steward (OVC-R03). Tracks duplicates, missing partner functions and stale records and reports the trend.

### PR-OVC-001 Explain

```
Role: you assist the Customer Master Data Steward at OmniVibe. Use case: Master Data Quality Monitor (AIU-OVC-01). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OVC-002 Draft

```
Role: you assist the Customer Master Data Steward at OmniVibe. Use case: Master Data Quality Monitor (AIU-OVC-01). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OVC-003 Check

```
Role: you assist the Customer Master Data Steward at OmniVibe. Use case: Master Data Quality Monitor (AIU-OVC-01). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OVC-004 Explain a result

```
Role: you assist the Customer Master Data Steward at OmniVibe. Use case: Master Data Quality Monitor (AIU-OVC-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OVC-005 Escalate

```
Role: you assist the Customer Master Data Steward at OmniVibe. Use case: Master Data Quality Monitor (AIU-OVC-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

## AIU-OVC-02 Order Rejection Explainer (Draft)

Owner: Order Operations Lead (OVC-R02). Drafts a plain reason for a rejected or held order for an agent to check.

### PR-OVC-006 Explain

```
Role: you assist the Order Operations Lead at OmniVibe. Use case: Order Rejection Explainer (AIU-OVC-02). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OVC-007 Draft

```
Role: you assist the Order Operations Lead at OmniVibe. Use case: Order Rejection Explainer (AIU-OVC-02). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OVC-008 Check

```
Role: you assist the Order Operations Lead at OmniVibe. Use case: Order Rejection Explainer (AIU-OVC-02). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OVC-009 Explain a result

```
Role: you assist the Order Operations Lead at OmniVibe. Use case: Order Rejection Explainer (AIU-OVC-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OVC-010 Escalate

```
Role: you assist the Order Operations Lead at OmniVibe. Use case: Order Rejection Explainer (AIU-OVC-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

## AIU-OVC-03 Duplicate Order Detector (Monitor)

Owner: Integration Lead for Channels, OMS and ERP (OVC-R10). Flags orders that look like repeats of one already accepted.

### PR-OVC-011 Explain

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniVibe. Use case: Duplicate Order Detector (AIU-OVC-03). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OVC-012 Draft

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniVibe. Use case: Duplicate Order Detector (AIU-OVC-03). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OVC-013 Check

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniVibe. Use case: Duplicate Order Detector (AIU-OVC-03). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OVC-014 Explain a result

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniVibe. Use case: Duplicate Order Detector (AIU-OVC-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OVC-015 Escalate

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniVibe. Use case: Duplicate Order Detector (AIU-OVC-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

## AIU-OVC-04 Promise Accuracy Monitor (Monitor)

Owner: Availability and Promise Planner (OVC-R05). Compares promised dates with delivered dates and reports the gap by cause.

### PR-OVC-016 Explain

```
Role: you assist the Availability and Promise Planner at OmniVibe. Use case: Promise Accuracy Monitor (AIU-OVC-04). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OVC-017 Draft

```
Role: you assist the Availability and Promise Planner at OmniVibe. Use case: Promise Accuracy Monitor (AIU-OVC-04). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OVC-018 Check

```
Role: you assist the Availability and Promise Planner at OmniVibe. Use case: Promise Accuracy Monitor (AIU-OVC-04). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OVC-019 Explain a result

```
Role: you assist the Availability and Promise Planner at OmniVibe. Use case: Promise Accuracy Monitor (AIU-OVC-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OVC-020 Escalate

```
Role: you assist the Availability and Promise Planner at OmniVibe. Use case: Promise Accuracy Monitor (AIU-OVC-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

## AIU-OVC-05 Promise Advisor (Recommend)

Owner: AI Promise and Sourcing Steward (OVC-A02). Suggests a delivery date and basis for an order line, for a person to accept.

### PR-OVC-021 Explain

```
Role: you assist the AI Promise and Sourcing Steward at OmniVibe. Use case: Promise Advisor (AIU-OVC-05). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OVC-022 Draft

```
Role: you assist the AI Promise and Sourcing Steward at OmniVibe. Use case: Promise Advisor (AIU-OVC-05). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OVC-023 Check

```
Role: you assist the AI Promise and Sourcing Steward at OmniVibe. Use case: Promise Advisor (AIU-OVC-05). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OVC-024 Explain a result

```
Role: you assist the AI Promise and Sourcing Steward at OmniVibe. Use case: Promise Advisor (AIU-OVC-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OVC-025 Escalate

```
Role: you assist the AI Promise and Sourcing Steward at OmniVibe. Use case: Promise Advisor (AIU-OVC-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

## AIU-OVC-06 Sourcing Rule Simulator (Recommend)

Owner: Sourcing and Fulfilment Planner (OVC-R06). Shows the cost and delivery effect of a sourcing rule change before release, with the assumptions.

### PR-OVC-026 Explain

```
Role: you assist the Sourcing and Fulfilment Planner at OmniVibe. Use case: Sourcing Rule Simulator (AIU-OVC-06). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OVC-027 Draft

```
Role: you assist the Sourcing and Fulfilment Planner at OmniVibe. Use case: Sourcing Rule Simulator (AIU-OVC-06). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OVC-028 Check

```
Role: you assist the Sourcing and Fulfilment Planner at OmniVibe. Use case: Sourcing Rule Simulator (AIU-OVC-06). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OVC-029 Explain a result

```
Role: you assist the Sourcing and Fulfilment Planner at OmniVibe. Use case: Sourcing Rule Simulator (AIU-OVC-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OVC-030 Escalate

```
Role: you assist the Sourcing and Fulfilment Planner at OmniVibe. Use case: Sourcing Rule Simulator (AIU-OVC-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

## AIU-OVC-07 Delay Notice Drafter (Draft)

Owner: AI Status Message Owner (OVC-A04). Drafts a delay message with the new date and the options available, for review.

### PR-OVC-031 Explain

```
Role: you assist the AI Status Message Owner at OmniVibe. Use case: Delay Notice Drafter (AIU-OVC-07). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OVC-032 Draft

```
Role: you assist the AI Status Message Owner at OmniVibe. Use case: Delay Notice Drafter (AIU-OVC-07). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OVC-033 Check

```
Role: you assist the AI Status Message Owner at OmniVibe. Use case: Delay Notice Drafter (AIU-OVC-07). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OVC-034 Explain a result

```
Role: you assist the AI Status Message Owner at OmniVibe. Use case: Delay Notice Drafter (AIU-OVC-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OVC-035 Escalate

```
Role: you assist the AI Status Message Owner at OmniVibe. Use case: Delay Notice Drafter (AIU-OVC-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

## AIU-OVC-08 Return Path Advisor (Recommend)

Owner: Logistics and Returns Coordinator (OVC-R07). Suggests a return path, refund or replacement with the reason, within written rules.

### PR-OVC-036 Explain

```
Role: you assist the Logistics and Returns Coordinator at OmniVibe. Use case: Return Path Advisor (AIU-OVC-08). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OVC-037 Draft

```
Role: you assist the Logistics and Returns Coordinator at OmniVibe. Use case: Return Path Advisor (AIU-OVC-08). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OVC-038 Check

```
Role: you assist the Logistics and Returns Coordinator at OmniVibe. Use case: Return Path Advisor (AIU-OVC-08). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OVC-039 Explain a result

```
Role: you assist the Logistics and Returns Coordinator at OmniVibe. Use case: Return Path Advisor (AIU-OVC-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OVC-040 Escalate

```
Role: you assist the Logistics and Returns Coordinator at OmniVibe. Use case: Return Path Advisor (AIU-OVC-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

## AIU-OVC-09 Credit Block Triage Assistant (Recommend)

Owner: Credit and Billing Controller (OVC-R08). Suggests an owner and a reason for each credit block, for a person to accept.

### PR-OVC-041 Explain

```
Role: you assist the Credit and Billing Controller at OmniVibe. Use case: Credit Block Triage Assistant (AIU-OVC-09). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OVC-042 Draft

```
Role: you assist the Credit and Billing Controller at OmniVibe. Use case: Credit Block Triage Assistant (AIU-OVC-09). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OVC-043 Check

```
Role: you assist the Credit and Billing Controller at OmniVibe. Use case: Credit Block Triage Assistant (AIU-OVC-09). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OVC-044 Explain a result

```
Role: you assist the Credit and Billing Controller at OmniVibe. Use case: Credit Block Triage Assistant (AIU-OVC-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OVC-045 Escalate

```
Role: you assist the Credit and Billing Controller at OmniVibe. Use case: Credit Block Triage Assistant (AIU-OVC-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

## AIU-OVC-10 Order-to-Invoice Reconciler (Monitor)

Owner: Credit and Billing Controller (OVC-R08). Compares orders, deliveries and invoices and reports differences.

### PR-OVC-046 Explain

```
Role: you assist the Credit and Billing Controller at OmniVibe. Use case: Order-to-Invoice Reconciler (AIU-OVC-10). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OVC-047 Draft

```
Role: you assist the Credit and Billing Controller at OmniVibe. Use case: Order-to-Invoice Reconciler (AIU-OVC-10). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OVC-048 Check

```
Role: you assist the Credit and Billing Controller at OmniVibe. Use case: Order-to-Invoice Reconciler (AIU-OVC-10). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OVC-049 Explain a result

```
Role: you assist the Credit and Billing Controller at OmniVibe. Use case: Order-to-Invoice Reconciler (AIU-OVC-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OVC-050 Escalate

```
Role: you assist the Credit and Billing Controller at OmniVibe. Use case: Order-to-Invoice Reconciler (AIU-OVC-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

## AIU-OVC-11 Stuck Order Monitor (Monitor)

Owner: AI Exception Triage Reviewer (OVC-A03). Flags orders that are late, inconsistent between systems or waiting without an owner.

### PR-OVC-051 Explain

```
Role: you assist the AI Exception Triage Reviewer at OmniVibe. Use case: Stuck Order Monitor (AIU-OVC-11). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OVC-052 Draft

```
Role: you assist the AI Exception Triage Reviewer at OmniVibe. Use case: Stuck Order Monitor (AIU-OVC-11). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OVC-053 Check

```
Role: you assist the AI Exception Triage Reviewer at OmniVibe. Use case: Stuck Order Monitor (AIU-OVC-11). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OVC-054 Explain a result

```
Role: you assist the AI Exception Triage Reviewer at OmniVibe. Use case: Stuck Order Monitor (AIU-OVC-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OVC-055 Escalate

```
Role: you assist the AI Exception Triage Reviewer at OmniVibe. Use case: Stuck Order Monitor (AIU-OVC-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

## AIU-OVC-12 Exception Recovery Advisor (Recommend)

Owner: AI Order Agent Owner (OVC-A01). Suggests a substitute, split or cancel with the reason, within written limits, for an agent to accept.

### PR-OVC-056 Explain

```
Role: you assist the AI Order Agent Owner at OmniVibe. Use case: Exception Recovery Advisor (AIU-OVC-12). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OVC-057 Draft

```
Role: you assist the AI Order Agent Owner at OmniVibe. Use case: Exception Recovery Advisor (AIU-OVC-12). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OVC-058 Check

```
Role: you assist the AI Order Agent Owner at OmniVibe. Use case: Exception Recovery Advisor (AIU-OVC-12). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OVC-059 Explain a result

```
Role: you assist the AI Order Agent Owner at OmniVibe. Use case: Exception Recovery Advisor (AIU-OVC-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OVC-060 Escalate

```
Role: you assist the AI Order Agent Owner at OmniVibe. Use case: Exception Recovery Advisor (AIU-OVC-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.
