# OmniGrid AI prompt library (CRM08)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OGU-01 Master Data Quality Monitor (Monitor)

Owner: Customer Master Data Steward (OGU-R03). Tracks duplicates, missing partner functions and stale records and reports the trend.

### PR-OGU-001 Explain

```
Role: you assist the Customer Master Data Steward at OmniGrid. Use case: Master Data Quality Monitor (AIU-OGU-01). Explain in plain words what this use case does for commercial and municipal accounts, and list what it must never do.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OGU-002 Draft

```
Role: you assist the Customer Master Data Steward at OmniGrid. Use case: Master Data Quality Monitor (AIU-OGU-01). Using only the approved inputs below, draft the output for rooftop-solar and EV prosumers about energy-efficiency and solar programmes. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OGU-003 Check

```
Role: you assist the Customer Master Data Steward at OmniGrid. Use case: Master Data Quality Monitor (AIU-OGU-01). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OGU-004 Explain a result

```
Role: you assist the Customer Master Data Steward at OmniGrid. Use case: Master Data Quality Monitor (AIU-OGU-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OGU-005 Escalate

```
Role: you assist the Customer Master Data Steward at OmniGrid. Use case: Master Data Quality Monitor (AIU-OGU-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

## AIU-OGU-02 Order Rejection Explainer (Draft)

Owner: Order Operations Lead (OGU-R02). Drafts a plain reason for a rejected or held order for an agent to check.

### PR-OGU-006 Explain

```
Role: you assist the Order Operations Lead at OmniGrid. Use case: Order Rejection Explainer (AIU-OGU-02). Explain in plain words what this use case does for residential electricity and water customers, and list what it must never do.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OGU-007 Draft

```
Role: you assist the Order Operations Lead at OmniGrid. Use case: Order Rejection Explainer (AIU-OGU-02). Using only the approved inputs below, draft the output for commercial and municipal accounts about payment-plan and assistance programmes. Mark anything you are unsure of.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OGU-008 Check

```
Role: you assist the Order Operations Lead at OmniGrid. Use case: Order Rejection Explainer (AIU-OGU-02). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OGU-009 Explain a result

```
Role: you assist the Order Operations Lead at OmniGrid. Use case: Order Rejection Explainer (AIU-OGU-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OGU-010 Escalate

```
Role: you assist the Order Operations Lead at OmniGrid. Use case: Order Rejection Explainer (AIU-OGU-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

## AIU-OGU-03 Duplicate Order Detector (Monitor)

Owner: Integration Lead for Channels, OMS and ERP (OGU-R10). Flags orders that look like repeats of one already accepted.

### PR-OGU-011 Explain

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniGrid. Use case: Duplicate Order Detector (AIU-OGU-03). Explain in plain words what this use case does for rooftop-solar and EV prosumers, and list what it must never do.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OGU-012 Draft

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniGrid. Use case: Duplicate Order Detector (AIU-OGU-03). Using only the approved inputs below, draft the output for residential electricity and water customers about demand-response programme enrolment. Mark anything you are unsure of.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OGU-013 Check

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniGrid. Use case: Duplicate Order Detector (AIU-OGU-03). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OGU-014 Explain a result

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniGrid. Use case: Duplicate Order Detector (AIU-OGU-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OGU-015 Escalate

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniGrid. Use case: Duplicate Order Detector (AIU-OGU-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

## AIU-OGU-04 Promise Accuracy Monitor (Monitor)

Owner: Availability and Promise Planner (OGU-R05). Compares promised dates with delivered dates and reports the gap by cause.

### PR-OGU-016 Explain

```
Role: you assist the Availability and Promise Planner at OmniGrid. Use case: Promise Accuracy Monitor (AIU-OGU-04). Explain in plain words what this use case does for commercial and municipal accounts, and list what it must never do.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OGU-017 Draft

```
Role: you assist the Availability and Promise Planner at OmniGrid. Use case: Promise Accuracy Monitor (AIU-OGU-04). Using only the approved inputs below, draft the output for rooftop-solar and EV prosumers about energy-efficiency and solar programmes. Mark anything you are unsure of.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OGU-018 Check

```
Role: you assist the Availability and Promise Planner at OmniGrid. Use case: Promise Accuracy Monitor (AIU-OGU-04). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OGU-019 Explain a result

```
Role: you assist the Availability and Promise Planner at OmniGrid. Use case: Promise Accuracy Monitor (AIU-OGU-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OGU-020 Escalate

```
Role: you assist the Availability and Promise Planner at OmniGrid. Use case: Promise Accuracy Monitor (AIU-OGU-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

## AIU-OGU-05 Promise Advisor (Recommend)

Owner: AI Promise and Sourcing Steward (OGU-A02). Suggests a delivery date and basis for an order line, for a person to accept.

### PR-OGU-021 Explain

```
Role: you assist the AI Promise and Sourcing Steward at OmniGrid. Use case: Promise Advisor (AIU-OGU-05). Explain in plain words what this use case does for residential electricity and water customers, and list what it must never do.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OGU-022 Draft

```
Role: you assist the AI Promise and Sourcing Steward at OmniGrid. Use case: Promise Advisor (AIU-OGU-05). Using only the approved inputs below, draft the output for commercial and municipal accounts about payment-plan and assistance programmes. Mark anything you are unsure of.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OGU-023 Check

```
Role: you assist the AI Promise and Sourcing Steward at OmniGrid. Use case: Promise Advisor (AIU-OGU-05). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OGU-024 Explain a result

```
Role: you assist the AI Promise and Sourcing Steward at OmniGrid. Use case: Promise Advisor (AIU-OGU-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OGU-025 Escalate

```
Role: you assist the AI Promise and Sourcing Steward at OmniGrid. Use case: Promise Advisor (AIU-OGU-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

## AIU-OGU-06 Sourcing Rule Simulator (Recommend)

Owner: Sourcing and Fulfilment Planner (OGU-R06). Shows the cost and delivery effect of a sourcing rule change before release, with the assumptions.

### PR-OGU-026 Explain

```
Role: you assist the Sourcing and Fulfilment Planner at OmniGrid. Use case: Sourcing Rule Simulator (AIU-OGU-06). Explain in plain words what this use case does for rooftop-solar and EV prosumers, and list what it must never do.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OGU-027 Draft

```
Role: you assist the Sourcing and Fulfilment Planner at OmniGrid. Use case: Sourcing Rule Simulator (AIU-OGU-06). Using only the approved inputs below, draft the output for residential electricity and water customers about demand-response programme enrolment. Mark anything you are unsure of.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OGU-028 Check

```
Role: you assist the Sourcing and Fulfilment Planner at OmniGrid. Use case: Sourcing Rule Simulator (AIU-OGU-06). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OGU-029 Explain a result

```
Role: you assist the Sourcing and Fulfilment Planner at OmniGrid. Use case: Sourcing Rule Simulator (AIU-OGU-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OGU-030 Escalate

```
Role: you assist the Sourcing and Fulfilment Planner at OmniGrid. Use case: Sourcing Rule Simulator (AIU-OGU-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

## AIU-OGU-07 Delay Notice Drafter (Draft)

Owner: AI Status Message Owner (OGU-A04). Drafts a delay message with the new date and the options available, for review.

### PR-OGU-031 Explain

```
Role: you assist the AI Status Message Owner at OmniGrid. Use case: Delay Notice Drafter (AIU-OGU-07). Explain in plain words what this use case does for commercial and municipal accounts, and list what it must never do.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OGU-032 Draft

```
Role: you assist the AI Status Message Owner at OmniGrid. Use case: Delay Notice Drafter (AIU-OGU-07). Using only the approved inputs below, draft the output for rooftop-solar and EV prosumers about energy-efficiency and solar programmes. Mark anything you are unsure of.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OGU-033 Check

```
Role: you assist the AI Status Message Owner at OmniGrid. Use case: Delay Notice Drafter (AIU-OGU-07). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OGU-034 Explain a result

```
Role: you assist the AI Status Message Owner at OmniGrid. Use case: Delay Notice Drafter (AIU-OGU-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OGU-035 Escalate

```
Role: you assist the AI Status Message Owner at OmniGrid. Use case: Delay Notice Drafter (AIU-OGU-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

## AIU-OGU-08 Return Path Advisor (Recommend)

Owner: Logistics and Returns Coordinator (OGU-R07). Suggests a return path, refund or replacement with the reason, within written rules.

### PR-OGU-036 Explain

```
Role: you assist the Logistics and Returns Coordinator at OmniGrid. Use case: Return Path Advisor (AIU-OGU-08). Explain in plain words what this use case does for residential electricity and water customers, and list what it must never do.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OGU-037 Draft

```
Role: you assist the Logistics and Returns Coordinator at OmniGrid. Use case: Return Path Advisor (AIU-OGU-08). Using only the approved inputs below, draft the output for commercial and municipal accounts about payment-plan and assistance programmes. Mark anything you are unsure of.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OGU-038 Check

```
Role: you assist the Logistics and Returns Coordinator at OmniGrid. Use case: Return Path Advisor (AIU-OGU-08). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OGU-039 Explain a result

```
Role: you assist the Logistics and Returns Coordinator at OmniGrid. Use case: Return Path Advisor (AIU-OGU-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OGU-040 Escalate

```
Role: you assist the Logistics and Returns Coordinator at OmniGrid. Use case: Return Path Advisor (AIU-OGU-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

## AIU-OGU-09 Credit Block Triage Assistant (Recommend)

Owner: Credit and Billing Controller (OGU-R08). Suggests an owner and a reason for each credit block, for a person to accept.

### PR-OGU-041 Explain

```
Role: you assist the Credit and Billing Controller at OmniGrid. Use case: Credit Block Triage Assistant (AIU-OGU-09). Explain in plain words what this use case does for rooftop-solar and EV prosumers, and list what it must never do.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OGU-042 Draft

```
Role: you assist the Credit and Billing Controller at OmniGrid. Use case: Credit Block Triage Assistant (AIU-OGU-09). Using only the approved inputs below, draft the output for residential electricity and water customers about demand-response programme enrolment. Mark anything you are unsure of.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OGU-043 Check

```
Role: you assist the Credit and Billing Controller at OmniGrid. Use case: Credit Block Triage Assistant (AIU-OGU-09). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OGU-044 Explain a result

```
Role: you assist the Credit and Billing Controller at OmniGrid. Use case: Credit Block Triage Assistant (AIU-OGU-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OGU-045 Escalate

```
Role: you assist the Credit and Billing Controller at OmniGrid. Use case: Credit Block Triage Assistant (AIU-OGU-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

## AIU-OGU-10 Order-to-Invoice Reconciler (Monitor)

Owner: Credit and Billing Controller (OGU-R08). Compares orders, deliveries and invoices and reports differences.

### PR-OGU-046 Explain

```
Role: you assist the Credit and Billing Controller at OmniGrid. Use case: Order-to-Invoice Reconciler (AIU-OGU-10). Explain in plain words what this use case does for commercial and municipal accounts, and list what it must never do.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OGU-047 Draft

```
Role: you assist the Credit and Billing Controller at OmniGrid. Use case: Order-to-Invoice Reconciler (AIU-OGU-10). Using only the approved inputs below, draft the output for rooftop-solar and EV prosumers about energy-efficiency and solar programmes. Mark anything you are unsure of.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OGU-048 Check

```
Role: you assist the Credit and Billing Controller at OmniGrid. Use case: Order-to-Invoice Reconciler (AIU-OGU-10). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OGU-049 Explain a result

```
Role: you assist the Credit and Billing Controller at OmniGrid. Use case: Order-to-Invoice Reconciler (AIU-OGU-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OGU-050 Escalate

```
Role: you assist the Credit and Billing Controller at OmniGrid. Use case: Order-to-Invoice Reconciler (AIU-OGU-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

## AIU-OGU-11 Stuck Order Monitor (Monitor)

Owner: AI Exception Triage Reviewer (OGU-A03). Flags orders that are late, inconsistent between systems or waiting without an owner.

### PR-OGU-051 Explain

```
Role: you assist the AI Exception Triage Reviewer at OmniGrid. Use case: Stuck Order Monitor (AIU-OGU-11). Explain in plain words what this use case does for residential electricity and water customers, and list what it must never do.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OGU-052 Draft

```
Role: you assist the AI Exception Triage Reviewer at OmniGrid. Use case: Stuck Order Monitor (AIU-OGU-11). Using only the approved inputs below, draft the output for commercial and municipal accounts about payment-plan and assistance programmes. Mark anything you are unsure of.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OGU-053 Check

```
Role: you assist the AI Exception Triage Reviewer at OmniGrid. Use case: Stuck Order Monitor (AIU-OGU-11). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OGU-054 Explain a result

```
Role: you assist the AI Exception Triage Reviewer at OmniGrid. Use case: Stuck Order Monitor (AIU-OGU-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OGU-055 Escalate

```
Role: you assist the AI Exception Triage Reviewer at OmniGrid. Use case: Stuck Order Monitor (AIU-OGU-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

## AIU-OGU-12 Exception Recovery Advisor (Recommend)

Owner: AI Order Agent Owner (OGU-A01). Suggests a substitute, split or cancel with the reason, within written limits, for an agent to accept.

### PR-OGU-056 Explain

```
Role: you assist the AI Order Agent Owner at OmniGrid. Use case: Exception Recovery Advisor (AIU-OGU-12). Explain in plain words what this use case does for rooftop-solar and EV prosumers, and list what it must never do.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OGU-057 Draft

```
Role: you assist the AI Order Agent Owner at OmniGrid. Use case: Exception Recovery Advisor (AIU-OGU-12). Using only the approved inputs below, draft the output for residential electricity and water customers about demand-response programme enrolment. Mark anything you are unsure of.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OGU-058 Check

```
Role: you assist the AI Order Agent Owner at OmniGrid. Use case: Exception Recovery Advisor (AIU-OGU-12). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OGU-059 Explain a result

```
Role: you assist the AI Order Agent Owner at OmniGrid. Use case: Exception Recovery Advisor (AIU-OGU-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OGU-060 Escalate

```
Role: you assist the AI Order Agent Owner at OmniGrid. Use case: Exception Recovery Advisor (AIU-OGU-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.
