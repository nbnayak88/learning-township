# OmniForge AI prompt library (CRM08)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OMF-01 Master Data Quality Monitor (Monitor)

Owner: Customer Master Data Steward (OMF-R03). Tracks duplicates, missing partner functions and stale records and reports the trend.

### PR-OMF-001 Explain

```
Role: you assist the Customer Master Data Steward at OmniForge. Use case: Master Data Quality Monitor (AIU-OMF-01). Explain in plain words what this use case does for specialty chemicals and packaging converters, and list what it must never do.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OMF-002 Draft

```
Role: you assist the Customer Master Data Steward at OmniForge. Use case: Master Data Quality Monitor (AIU-OMF-01). Using only the approved inputs below, draft the output for mining and minerals trade accounts about technical-support service plans. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OMF-003 Check

```
Role: you assist the Customer Master Data Steward at OmniForge. Use case: Master Data Quality Monitor (AIU-OMF-01). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OMF-004 Explain a result

```
Role: you assist the Customer Master Data Steward at OmniForge. Use case: Master Data Quality Monitor (AIU-OMF-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OMF-005 Escalate

```
Role: you assist the Customer Master Data Steward at OmniForge. Use case: Master Data Quality Monitor (AIU-OMF-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

## AIU-OMF-02 Order Rejection Explainer (Draft)

Owner: Order Operations Lead (OMF-R02). Drafts a plain reason for a rejected or held order for an agent to check.

### PR-OMF-006 Explain

```
Role: you assist the Order Operations Lead at OmniForge. Use case: Order Rejection Explainer (AIU-OMF-02). Explain in plain words what this use case does for construction contractors and ready-mix buyers, and list what it must never do.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OMF-007 Draft

```
Role: you assist the Order Operations Lead at OmniForge. Use case: Order Rejection Explainer (AIU-OMF-02). Using only the approved inputs below, draft the output for specialty chemicals and packaging converters about specialty compound sample requests. Mark anything you are unsure of.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OMF-008 Check

```
Role: you assist the Order Operations Lead at OmniForge. Use case: Order Rejection Explainer (AIU-OMF-02). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OMF-009 Explain a result

```
Role: you assist the Order Operations Lead at OmniForge. Use case: Order Rejection Explainer (AIU-OMF-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OMF-010 Escalate

```
Role: you assist the Order Operations Lead at OmniForge. Use case: Order Rejection Explainer (AIU-OMF-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

## AIU-OMF-03 Duplicate Order Detector (Monitor)

Owner: Integration Lead for Channels, OMS and ERP (OMF-R10). Flags orders that look like repeats of one already accepted.

### PR-OMF-011 Explain

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniForge. Use case: Duplicate Order Detector (AIU-OMF-03). Explain in plain words what this use case does for mining and minerals trade accounts, and list what it must never do.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OMF-012 Draft

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniForge. Use case: Duplicate Order Detector (AIU-OMF-03). Using only the approved inputs below, draft the output for construction contractors and ready-mix buyers about certified low-carbon cement lines. Mark anything you are unsure of.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OMF-013 Check

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniForge. Use case: Duplicate Order Detector (AIU-OMF-03). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OMF-014 Explain a result

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniForge. Use case: Duplicate Order Detector (AIU-OMF-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OMF-015 Escalate

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniForge. Use case: Duplicate Order Detector (AIU-OMF-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

## AIU-OMF-04 Promise Accuracy Monitor (Monitor)

Owner: Availability and Promise Planner (OMF-R05). Compares promised dates with delivered dates and reports the gap by cause.

### PR-OMF-016 Explain

```
Role: you assist the Availability and Promise Planner at OmniForge. Use case: Promise Accuracy Monitor (AIU-OMF-04). Explain in plain words what this use case does for specialty chemicals and packaging converters, and list what it must never do.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OMF-017 Draft

```
Role: you assist the Availability and Promise Planner at OmniForge. Use case: Promise Accuracy Monitor (AIU-OMF-04). Using only the approved inputs below, draft the output for mining and minerals trade accounts about technical-support service plans. Mark anything you are unsure of.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OMF-018 Check

```
Role: you assist the Availability and Promise Planner at OmniForge. Use case: Promise Accuracy Monitor (AIU-OMF-04). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OMF-019 Explain a result

```
Role: you assist the Availability and Promise Planner at OmniForge. Use case: Promise Accuracy Monitor (AIU-OMF-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OMF-020 Escalate

```
Role: you assist the Availability and Promise Planner at OmniForge. Use case: Promise Accuracy Monitor (AIU-OMF-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

## AIU-OMF-05 Promise Advisor (Recommend)

Owner: AI Promise and Sourcing Steward (OMF-A02). Suggests a delivery date and basis for an order line, for a person to accept.

### PR-OMF-021 Explain

```
Role: you assist the AI Promise and Sourcing Steward at OmniForge. Use case: Promise Advisor (AIU-OMF-05). Explain in plain words what this use case does for construction contractors and ready-mix buyers, and list what it must never do.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OMF-022 Draft

```
Role: you assist the AI Promise and Sourcing Steward at OmniForge. Use case: Promise Advisor (AIU-OMF-05). Using only the approved inputs below, draft the output for specialty chemicals and packaging converters about specialty compound sample requests. Mark anything you are unsure of.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OMF-023 Check

```
Role: you assist the AI Promise and Sourcing Steward at OmniForge. Use case: Promise Advisor (AIU-OMF-05). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OMF-024 Explain a result

```
Role: you assist the AI Promise and Sourcing Steward at OmniForge. Use case: Promise Advisor (AIU-OMF-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OMF-025 Escalate

```
Role: you assist the AI Promise and Sourcing Steward at OmniForge. Use case: Promise Advisor (AIU-OMF-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

## AIU-OMF-06 Sourcing Rule Simulator (Recommend)

Owner: Sourcing and Fulfilment Planner (OMF-R06). Shows the cost and delivery effect of a sourcing rule change before release, with the assumptions.

### PR-OMF-026 Explain

```
Role: you assist the Sourcing and Fulfilment Planner at OmniForge. Use case: Sourcing Rule Simulator (AIU-OMF-06). Explain in plain words what this use case does for mining and minerals trade accounts, and list what it must never do.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OMF-027 Draft

```
Role: you assist the Sourcing and Fulfilment Planner at OmniForge. Use case: Sourcing Rule Simulator (AIU-OMF-06). Using only the approved inputs below, draft the output for construction contractors and ready-mix buyers about certified low-carbon cement lines. Mark anything you are unsure of.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OMF-028 Check

```
Role: you assist the Sourcing and Fulfilment Planner at OmniForge. Use case: Sourcing Rule Simulator (AIU-OMF-06). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OMF-029 Explain a result

```
Role: you assist the Sourcing and Fulfilment Planner at OmniForge. Use case: Sourcing Rule Simulator (AIU-OMF-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OMF-030 Escalate

```
Role: you assist the Sourcing and Fulfilment Planner at OmniForge. Use case: Sourcing Rule Simulator (AIU-OMF-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

## AIU-OMF-07 Delay Notice Drafter (Draft)

Owner: AI Status Message Owner (OMF-A04). Drafts a delay message with the new date and the options available, for review.

### PR-OMF-031 Explain

```
Role: you assist the AI Status Message Owner at OmniForge. Use case: Delay Notice Drafter (AIU-OMF-07). Explain in plain words what this use case does for specialty chemicals and packaging converters, and list what it must never do.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OMF-032 Draft

```
Role: you assist the AI Status Message Owner at OmniForge. Use case: Delay Notice Drafter (AIU-OMF-07). Using only the approved inputs below, draft the output for mining and minerals trade accounts about technical-support service plans. Mark anything you are unsure of.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OMF-033 Check

```
Role: you assist the AI Status Message Owner at OmniForge. Use case: Delay Notice Drafter (AIU-OMF-07). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OMF-034 Explain a result

```
Role: you assist the AI Status Message Owner at OmniForge. Use case: Delay Notice Drafter (AIU-OMF-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OMF-035 Escalate

```
Role: you assist the AI Status Message Owner at OmniForge. Use case: Delay Notice Drafter (AIU-OMF-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

## AIU-OMF-08 Return Path Advisor (Recommend)

Owner: Logistics and Returns Coordinator (OMF-R07). Suggests a return path, refund or replacement with the reason, within written rules.

### PR-OMF-036 Explain

```
Role: you assist the Logistics and Returns Coordinator at OmniForge. Use case: Return Path Advisor (AIU-OMF-08). Explain in plain words what this use case does for construction contractors and ready-mix buyers, and list what it must never do.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OMF-037 Draft

```
Role: you assist the Logistics and Returns Coordinator at OmniForge. Use case: Return Path Advisor (AIU-OMF-08). Using only the approved inputs below, draft the output for specialty chemicals and packaging converters about specialty compound sample requests. Mark anything you are unsure of.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OMF-038 Check

```
Role: you assist the Logistics and Returns Coordinator at OmniForge. Use case: Return Path Advisor (AIU-OMF-08). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OMF-039 Explain a result

```
Role: you assist the Logistics and Returns Coordinator at OmniForge. Use case: Return Path Advisor (AIU-OMF-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OMF-040 Escalate

```
Role: you assist the Logistics and Returns Coordinator at OmniForge. Use case: Return Path Advisor (AIU-OMF-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

## AIU-OMF-09 Credit Block Triage Assistant (Recommend)

Owner: Credit and Billing Controller (OMF-R08). Suggests an owner and a reason for each credit block, for a person to accept.

### PR-OMF-041 Explain

```
Role: you assist the Credit and Billing Controller at OmniForge. Use case: Credit Block Triage Assistant (AIU-OMF-09). Explain in plain words what this use case does for mining and minerals trade accounts, and list what it must never do.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OMF-042 Draft

```
Role: you assist the Credit and Billing Controller at OmniForge. Use case: Credit Block Triage Assistant (AIU-OMF-09). Using only the approved inputs below, draft the output for construction contractors and ready-mix buyers about certified low-carbon cement lines. Mark anything you are unsure of.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OMF-043 Check

```
Role: you assist the Credit and Billing Controller at OmniForge. Use case: Credit Block Triage Assistant (AIU-OMF-09). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OMF-044 Explain a result

```
Role: you assist the Credit and Billing Controller at OmniForge. Use case: Credit Block Triage Assistant (AIU-OMF-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OMF-045 Escalate

```
Role: you assist the Credit and Billing Controller at OmniForge. Use case: Credit Block Triage Assistant (AIU-OMF-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

## AIU-OMF-10 Order-to-Invoice Reconciler (Monitor)

Owner: Credit and Billing Controller (OMF-R08). Compares orders, deliveries and invoices and reports differences.

### PR-OMF-046 Explain

```
Role: you assist the Credit and Billing Controller at OmniForge. Use case: Order-to-Invoice Reconciler (AIU-OMF-10). Explain in plain words what this use case does for specialty chemicals and packaging converters, and list what it must never do.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OMF-047 Draft

```
Role: you assist the Credit and Billing Controller at OmniForge. Use case: Order-to-Invoice Reconciler (AIU-OMF-10). Using only the approved inputs below, draft the output for mining and minerals trade accounts about technical-support service plans. Mark anything you are unsure of.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OMF-048 Check

```
Role: you assist the Credit and Billing Controller at OmniForge. Use case: Order-to-Invoice Reconciler (AIU-OMF-10). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OMF-049 Explain a result

```
Role: you assist the Credit and Billing Controller at OmniForge. Use case: Order-to-Invoice Reconciler (AIU-OMF-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OMF-050 Escalate

```
Role: you assist the Credit and Billing Controller at OmniForge. Use case: Order-to-Invoice Reconciler (AIU-OMF-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

## AIU-OMF-11 Stuck Order Monitor (Monitor)

Owner: AI Exception Triage Reviewer (OMF-A03). Flags orders that are late, inconsistent between systems or waiting without an owner.

### PR-OMF-051 Explain

```
Role: you assist the AI Exception Triage Reviewer at OmniForge. Use case: Stuck Order Monitor (AIU-OMF-11). Explain in plain words what this use case does for construction contractors and ready-mix buyers, and list what it must never do.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OMF-052 Draft

```
Role: you assist the AI Exception Triage Reviewer at OmniForge. Use case: Stuck Order Monitor (AIU-OMF-11). Using only the approved inputs below, draft the output for specialty chemicals and packaging converters about specialty compound sample requests. Mark anything you are unsure of.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OMF-053 Check

```
Role: you assist the AI Exception Triage Reviewer at OmniForge. Use case: Stuck Order Monitor (AIU-OMF-11). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OMF-054 Explain a result

```
Role: you assist the AI Exception Triage Reviewer at OmniForge. Use case: Stuck Order Monitor (AIU-OMF-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OMF-055 Escalate

```
Role: you assist the AI Exception Triage Reviewer at OmniForge. Use case: Stuck Order Monitor (AIU-OMF-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

## AIU-OMF-12 Exception Recovery Advisor (Recommend)

Owner: AI Order Agent Owner (OMF-A01). Suggests a substitute, split or cancel with the reason, within written limits, for an agent to accept.

### PR-OMF-056 Explain

```
Role: you assist the AI Order Agent Owner at OmniForge. Use case: Exception Recovery Advisor (AIU-OMF-12). Explain in plain words what this use case does for mining and minerals trade accounts, and list what it must never do.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OMF-057 Draft

```
Role: you assist the AI Order Agent Owner at OmniForge. Use case: Exception Recovery Advisor (AIU-OMF-12). Using only the approved inputs below, draft the output for construction contractors and ready-mix buyers about certified low-carbon cement lines. Mark anything you are unsure of.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OMF-058 Check

```
Role: you assist the AI Order Agent Owner at OmniForge. Use case: Exception Recovery Advisor (AIU-OMF-12). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OMF-059 Explain a result

```
Role: you assist the AI Order Agent Owner at OmniForge. Use case: Exception Recovery Advisor (AIU-OMF-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OMF-060 Escalate

```
Role: you assist the AI Order Agent Owner at OmniForge. Use case: Exception Recovery Advisor (AIU-OMF-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.
