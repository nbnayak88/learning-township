# OmniConnect AI prompt library (CRM08)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OCN-01 Master Data Quality Monitor (Monitor)

Owner: Customer Master Data Steward (OCN-R03). Tracks duplicates, missing partner functions and stale records and reports the trend.

### PR-OCN-001 Explain

```
Role: you assist the Customer Master Data Steward at OmniConnect. Use case: Master Data Quality Monitor (AIU-OCN-01). Explain in plain words what this use case does for fixed broadband households, and list what it must never do.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OCN-002 Draft

```
Role: you assist the Customer Master Data Steward at OmniConnect. Use case: Master Data Quality Monitor (AIU-OCN-01). Using only the approved inputs below, draft the output for enterprise connectivity and media advertisers about device and bundle promotions. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OCN-003 Check

```
Role: you assist the Customer Master Data Steward at OmniConnect. Use case: Master Data Quality Monitor (AIU-OCN-01). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OCN-004 Explain a result

```
Role: you assist the Customer Master Data Steward at OmniConnect. Use case: Master Data Quality Monitor (AIU-OCN-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OCN-005 Escalate

```
Role: you assist the Customer Master Data Steward at OmniConnect. Use case: Master Data Quality Monitor (AIU-OCN-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

## AIU-OCN-02 Order Rejection Explainer (Draft)

Owner: Order Operations Lead (OCN-R02). Drafts a plain reason for a rejected or held order for an agent to check.

### PR-OCN-006 Explain

```
Role: you assist the Order Operations Lead at OmniConnect. Use case: Order Rejection Explainer (AIU-OCN-02). Explain in plain words what this use case does for mobile and 5G subscribers, and list what it must never do.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OCN-007 Draft

```
Role: you assist the Order Operations Lead at OmniConnect. Use case: Order Rejection Explainer (AIU-OCN-02). Using only the approved inputs below, draft the output for fixed broadband households about retention and churn-save offers. Mark anything you are unsure of.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OCN-008 Check

```
Role: you assist the Order Operations Lead at OmniConnect. Use case: Order Rejection Explainer (AIU-OCN-02). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OCN-009 Explain a result

```
Role: you assist the Order Operations Lead at OmniConnect. Use case: Order Rejection Explainer (AIU-OCN-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OCN-010 Escalate

```
Role: you assist the Order Operations Lead at OmniConnect. Use case: Order Rejection Explainer (AIU-OCN-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

## AIU-OCN-03 Duplicate Order Detector (Monitor)

Owner: Integration Lead for Channels, OMS and ERP (OCN-R10). Flags orders that look like repeats of one already accepted.

### PR-OCN-011 Explain

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniConnect. Use case: Duplicate Order Detector (AIU-OCN-03). Explain in plain words what this use case does for enterprise connectivity and media advertisers, and list what it must never do.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OCN-012 Draft

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniConnect. Use case: Duplicate Order Detector (AIU-OCN-03). Using only the approved inputs below, draft the output for mobile and 5G subscribers about plan upgrade offers. Mark anything you are unsure of.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OCN-013 Check

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniConnect. Use case: Duplicate Order Detector (AIU-OCN-03). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OCN-014 Explain a result

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniConnect. Use case: Duplicate Order Detector (AIU-OCN-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OCN-015 Escalate

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniConnect. Use case: Duplicate Order Detector (AIU-OCN-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

## AIU-OCN-04 Promise Accuracy Monitor (Monitor)

Owner: Availability and Promise Planner (OCN-R05). Compares promised dates with delivered dates and reports the gap by cause.

### PR-OCN-016 Explain

```
Role: you assist the Availability and Promise Planner at OmniConnect. Use case: Promise Accuracy Monitor (AIU-OCN-04). Explain in plain words what this use case does for fixed broadband households, and list what it must never do.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OCN-017 Draft

```
Role: you assist the Availability and Promise Planner at OmniConnect. Use case: Promise Accuracy Monitor (AIU-OCN-04). Using only the approved inputs below, draft the output for enterprise connectivity and media advertisers about device and bundle promotions. Mark anything you are unsure of.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OCN-018 Check

```
Role: you assist the Availability and Promise Planner at OmniConnect. Use case: Promise Accuracy Monitor (AIU-OCN-04). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OCN-019 Explain a result

```
Role: you assist the Availability and Promise Planner at OmniConnect. Use case: Promise Accuracy Monitor (AIU-OCN-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OCN-020 Escalate

```
Role: you assist the Availability and Promise Planner at OmniConnect. Use case: Promise Accuracy Monitor (AIU-OCN-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

## AIU-OCN-05 Promise Advisor (Recommend)

Owner: AI Promise and Sourcing Steward (OCN-A02). Suggests a delivery date and basis for an order line, for a person to accept.

### PR-OCN-021 Explain

```
Role: you assist the AI Promise and Sourcing Steward at OmniConnect. Use case: Promise Advisor (AIU-OCN-05). Explain in plain words what this use case does for mobile and 5G subscribers, and list what it must never do.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OCN-022 Draft

```
Role: you assist the AI Promise and Sourcing Steward at OmniConnect. Use case: Promise Advisor (AIU-OCN-05). Using only the approved inputs below, draft the output for fixed broadband households about retention and churn-save offers. Mark anything you are unsure of.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OCN-023 Check

```
Role: you assist the AI Promise and Sourcing Steward at OmniConnect. Use case: Promise Advisor (AIU-OCN-05). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OCN-024 Explain a result

```
Role: you assist the AI Promise and Sourcing Steward at OmniConnect. Use case: Promise Advisor (AIU-OCN-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OCN-025 Escalate

```
Role: you assist the AI Promise and Sourcing Steward at OmniConnect. Use case: Promise Advisor (AIU-OCN-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

## AIU-OCN-06 Sourcing Rule Simulator (Recommend)

Owner: Sourcing and Fulfilment Planner (OCN-R06). Shows the cost and delivery effect of a sourcing rule change before release, with the assumptions.

### PR-OCN-026 Explain

```
Role: you assist the Sourcing and Fulfilment Planner at OmniConnect. Use case: Sourcing Rule Simulator (AIU-OCN-06). Explain in plain words what this use case does for enterprise connectivity and media advertisers, and list what it must never do.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OCN-027 Draft

```
Role: you assist the Sourcing and Fulfilment Planner at OmniConnect. Use case: Sourcing Rule Simulator (AIU-OCN-06). Using only the approved inputs below, draft the output for mobile and 5G subscribers about plan upgrade offers. Mark anything you are unsure of.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OCN-028 Check

```
Role: you assist the Sourcing and Fulfilment Planner at OmniConnect. Use case: Sourcing Rule Simulator (AIU-OCN-06). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OCN-029 Explain a result

```
Role: you assist the Sourcing and Fulfilment Planner at OmniConnect. Use case: Sourcing Rule Simulator (AIU-OCN-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OCN-030 Escalate

```
Role: you assist the Sourcing and Fulfilment Planner at OmniConnect. Use case: Sourcing Rule Simulator (AIU-OCN-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

## AIU-OCN-07 Delay Notice Drafter (Draft)

Owner: AI Status Message Owner (OCN-A04). Drafts a delay message with the new date and the options available, for review.

### PR-OCN-031 Explain

```
Role: you assist the AI Status Message Owner at OmniConnect. Use case: Delay Notice Drafter (AIU-OCN-07). Explain in plain words what this use case does for fixed broadband households, and list what it must never do.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OCN-032 Draft

```
Role: you assist the AI Status Message Owner at OmniConnect. Use case: Delay Notice Drafter (AIU-OCN-07). Using only the approved inputs below, draft the output for enterprise connectivity and media advertisers about device and bundle promotions. Mark anything you are unsure of.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OCN-033 Check

```
Role: you assist the AI Status Message Owner at OmniConnect. Use case: Delay Notice Drafter (AIU-OCN-07). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OCN-034 Explain a result

```
Role: you assist the AI Status Message Owner at OmniConnect. Use case: Delay Notice Drafter (AIU-OCN-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OCN-035 Escalate

```
Role: you assist the AI Status Message Owner at OmniConnect. Use case: Delay Notice Drafter (AIU-OCN-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

## AIU-OCN-08 Return Path Advisor (Recommend)

Owner: Logistics and Returns Coordinator (OCN-R07). Suggests a return path, refund or replacement with the reason, within written rules.

### PR-OCN-036 Explain

```
Role: you assist the Logistics and Returns Coordinator at OmniConnect. Use case: Return Path Advisor (AIU-OCN-08). Explain in plain words what this use case does for mobile and 5G subscribers, and list what it must never do.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OCN-037 Draft

```
Role: you assist the Logistics and Returns Coordinator at OmniConnect. Use case: Return Path Advisor (AIU-OCN-08). Using only the approved inputs below, draft the output for fixed broadband households about retention and churn-save offers. Mark anything you are unsure of.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OCN-038 Check

```
Role: you assist the Logistics and Returns Coordinator at OmniConnect. Use case: Return Path Advisor (AIU-OCN-08). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OCN-039 Explain a result

```
Role: you assist the Logistics and Returns Coordinator at OmniConnect. Use case: Return Path Advisor (AIU-OCN-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OCN-040 Escalate

```
Role: you assist the Logistics and Returns Coordinator at OmniConnect. Use case: Return Path Advisor (AIU-OCN-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

## AIU-OCN-09 Credit Block Triage Assistant (Recommend)

Owner: Credit and Billing Controller (OCN-R08). Suggests an owner and a reason for each credit block, for a person to accept.

### PR-OCN-041 Explain

```
Role: you assist the Credit and Billing Controller at OmniConnect. Use case: Credit Block Triage Assistant (AIU-OCN-09). Explain in plain words what this use case does for enterprise connectivity and media advertisers, and list what it must never do.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OCN-042 Draft

```
Role: you assist the Credit and Billing Controller at OmniConnect. Use case: Credit Block Triage Assistant (AIU-OCN-09). Using only the approved inputs below, draft the output for mobile and 5G subscribers about plan upgrade offers. Mark anything you are unsure of.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OCN-043 Check

```
Role: you assist the Credit and Billing Controller at OmniConnect. Use case: Credit Block Triage Assistant (AIU-OCN-09). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OCN-044 Explain a result

```
Role: you assist the Credit and Billing Controller at OmniConnect. Use case: Credit Block Triage Assistant (AIU-OCN-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OCN-045 Escalate

```
Role: you assist the Credit and Billing Controller at OmniConnect. Use case: Credit Block Triage Assistant (AIU-OCN-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

## AIU-OCN-10 Order-to-Invoice Reconciler (Monitor)

Owner: Credit and Billing Controller (OCN-R08). Compares orders, deliveries and invoices and reports differences.

### PR-OCN-046 Explain

```
Role: you assist the Credit and Billing Controller at OmniConnect. Use case: Order-to-Invoice Reconciler (AIU-OCN-10). Explain in plain words what this use case does for fixed broadband households, and list what it must never do.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OCN-047 Draft

```
Role: you assist the Credit and Billing Controller at OmniConnect. Use case: Order-to-Invoice Reconciler (AIU-OCN-10). Using only the approved inputs below, draft the output for enterprise connectivity and media advertisers about device and bundle promotions. Mark anything you are unsure of.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OCN-048 Check

```
Role: you assist the Credit and Billing Controller at OmniConnect. Use case: Order-to-Invoice Reconciler (AIU-OCN-10). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OCN-049 Explain a result

```
Role: you assist the Credit and Billing Controller at OmniConnect. Use case: Order-to-Invoice Reconciler (AIU-OCN-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OCN-050 Escalate

```
Role: you assist the Credit and Billing Controller at OmniConnect. Use case: Order-to-Invoice Reconciler (AIU-OCN-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

## AIU-OCN-11 Stuck Order Monitor (Monitor)

Owner: AI Exception Triage Reviewer (OCN-A03). Flags orders that are late, inconsistent between systems or waiting without an owner.

### PR-OCN-051 Explain

```
Role: you assist the AI Exception Triage Reviewer at OmniConnect. Use case: Stuck Order Monitor (AIU-OCN-11). Explain in plain words what this use case does for mobile and 5G subscribers, and list what it must never do.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OCN-052 Draft

```
Role: you assist the AI Exception Triage Reviewer at OmniConnect. Use case: Stuck Order Monitor (AIU-OCN-11). Using only the approved inputs below, draft the output for fixed broadband households about retention and churn-save offers. Mark anything you are unsure of.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OCN-053 Check

```
Role: you assist the AI Exception Triage Reviewer at OmniConnect. Use case: Stuck Order Monitor (AIU-OCN-11). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OCN-054 Explain a result

```
Role: you assist the AI Exception Triage Reviewer at OmniConnect. Use case: Stuck Order Monitor (AIU-OCN-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OCN-055 Escalate

```
Role: you assist the AI Exception Triage Reviewer at OmniConnect. Use case: Stuck Order Monitor (AIU-OCN-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

## AIU-OCN-12 Exception Recovery Advisor (Recommend)

Owner: AI Order Agent Owner (OCN-A01). Suggests a substitute, split or cancel with the reason, within written limits, for an agent to accept.

### PR-OCN-056 Explain

```
Role: you assist the AI Order Agent Owner at OmniConnect. Use case: Exception Recovery Advisor (AIU-OCN-12). Explain in plain words what this use case does for enterprise connectivity and media advertisers, and list what it must never do.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OCN-057 Draft

```
Role: you assist the AI Order Agent Owner at OmniConnect. Use case: Exception Recovery Advisor (AIU-OCN-12). Using only the approved inputs below, draft the output for mobile and 5G subscribers about plan upgrade offers. Mark anything you are unsure of.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OCN-058 Check

```
Role: you assist the AI Order Agent Owner at OmniConnect. Use case: Exception Recovery Advisor (AIU-OCN-12). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OCN-059 Explain a result

```
Role: you assist the AI Order Agent Owner at OmniConnect. Use case: Exception Recovery Advisor (AIU-OCN-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OCN-060 Escalate

```
Role: you assist the AI Order Agent Owner at OmniConnect. Use case: Exception Recovery Advisor (AIU-OCN-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.
