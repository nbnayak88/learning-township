# OmniDaily AI prompt library (CRM08)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-ODG-01 Master Data Quality Monitor (Monitor)

Owner: Customer Master Data Steward (ODG-R03). Tracks duplicates, missing partner functions and stale records and reports the trend.

### PR-ODG-001 Explain

```
Role: you assist the Customer Master Data Steward at OmniDaily. Use case: Master Data Quality Monitor (AIU-ODG-01). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-ODG-002 Draft

```
Role: you assist the Customer Master Data Steward at OmniDaily. Use case: Master Data Quality Monitor (AIU-ODG-01). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-ODG-003 Check

```
Role: you assist the Customer Master Data Steward at OmniDaily. Use case: Master Data Quality Monitor (AIU-ODG-01). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-ODG-004 Explain a result

```
Role: you assist the Customer Master Data Steward at OmniDaily. Use case: Master Data Quality Monitor (AIU-ODG-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-ODG-005 Escalate

```
Role: you assist the Customer Master Data Steward at OmniDaily. Use case: Master Data Quality Monitor (AIU-ODG-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

## AIU-ODG-02 Order Rejection Explainer (Draft)

Owner: Order Operations Lead (ODG-R02). Drafts a plain reason for a rejected or held order for an agent to check.

### PR-ODG-006 Explain

```
Role: you assist the Order Operations Lead at OmniDaily. Use case: Order Rejection Explainer (AIU-ODG-02). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-ODG-007 Draft

```
Role: you assist the Order Operations Lead at OmniDaily. Use case: Order Rejection Explainer (AIU-ODG-02). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-ODG-008 Check

```
Role: you assist the Order Operations Lead at OmniDaily. Use case: Order Rejection Explainer (AIU-ODG-02). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-ODG-009 Explain a result

```
Role: you assist the Order Operations Lead at OmniDaily. Use case: Order Rejection Explainer (AIU-ODG-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-ODG-010 Escalate

```
Role: you assist the Order Operations Lead at OmniDaily. Use case: Order Rejection Explainer (AIU-ODG-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

## AIU-ODG-03 Duplicate Order Detector (Monitor)

Owner: Integration Lead for Channels, OMS and ERP (ODG-R10). Flags orders that look like repeats of one already accepted.

### PR-ODG-011 Explain

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniDaily. Use case: Duplicate Order Detector (AIU-ODG-03). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-ODG-012 Draft

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniDaily. Use case: Duplicate Order Detector (AIU-ODG-03). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-ODG-013 Check

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniDaily. Use case: Duplicate Order Detector (AIU-ODG-03). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-ODG-014 Explain a result

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniDaily. Use case: Duplicate Order Detector (AIU-ODG-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-ODG-015 Escalate

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniDaily. Use case: Duplicate Order Detector (AIU-ODG-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

## AIU-ODG-04 Promise Accuracy Monitor (Monitor)

Owner: Availability and Promise Planner (ODG-R05). Compares promised dates with delivered dates and reports the gap by cause.

### PR-ODG-016 Explain

```
Role: you assist the Availability and Promise Planner at OmniDaily. Use case: Promise Accuracy Monitor (AIU-ODG-04). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-ODG-017 Draft

```
Role: you assist the Availability and Promise Planner at OmniDaily. Use case: Promise Accuracy Monitor (AIU-ODG-04). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-ODG-018 Check

```
Role: you assist the Availability and Promise Planner at OmniDaily. Use case: Promise Accuracy Monitor (AIU-ODG-04). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-ODG-019 Explain a result

```
Role: you assist the Availability and Promise Planner at OmniDaily. Use case: Promise Accuracy Monitor (AIU-ODG-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-ODG-020 Escalate

```
Role: you assist the Availability and Promise Planner at OmniDaily. Use case: Promise Accuracy Monitor (AIU-ODG-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

## AIU-ODG-05 Promise Advisor (Recommend)

Owner: AI Promise and Sourcing Steward (ODG-A02). Suggests a delivery date and basis for an order line, for a person to accept.

### PR-ODG-021 Explain

```
Role: you assist the AI Promise and Sourcing Steward at OmniDaily. Use case: Promise Advisor (AIU-ODG-05). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-ODG-022 Draft

```
Role: you assist the AI Promise and Sourcing Steward at OmniDaily. Use case: Promise Advisor (AIU-ODG-05). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-ODG-023 Check

```
Role: you assist the AI Promise and Sourcing Steward at OmniDaily. Use case: Promise Advisor (AIU-ODG-05). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-ODG-024 Explain a result

```
Role: you assist the AI Promise and Sourcing Steward at OmniDaily. Use case: Promise Advisor (AIU-ODG-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-ODG-025 Escalate

```
Role: you assist the AI Promise and Sourcing Steward at OmniDaily. Use case: Promise Advisor (AIU-ODG-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

## AIU-ODG-06 Sourcing Rule Simulator (Recommend)

Owner: Sourcing and Fulfilment Planner (ODG-R06). Shows the cost and delivery effect of a sourcing rule change before release, with the assumptions.

### PR-ODG-026 Explain

```
Role: you assist the Sourcing and Fulfilment Planner at OmniDaily. Use case: Sourcing Rule Simulator (AIU-ODG-06). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-ODG-027 Draft

```
Role: you assist the Sourcing and Fulfilment Planner at OmniDaily. Use case: Sourcing Rule Simulator (AIU-ODG-06). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-ODG-028 Check

```
Role: you assist the Sourcing and Fulfilment Planner at OmniDaily. Use case: Sourcing Rule Simulator (AIU-ODG-06). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-ODG-029 Explain a result

```
Role: you assist the Sourcing and Fulfilment Planner at OmniDaily. Use case: Sourcing Rule Simulator (AIU-ODG-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-ODG-030 Escalate

```
Role: you assist the Sourcing and Fulfilment Planner at OmniDaily. Use case: Sourcing Rule Simulator (AIU-ODG-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

## AIU-ODG-07 Delay Notice Drafter (Draft)

Owner: AI Status Message Owner (ODG-A04). Drafts a delay message with the new date and the options available, for review.

### PR-ODG-031 Explain

```
Role: you assist the AI Status Message Owner at OmniDaily. Use case: Delay Notice Drafter (AIU-ODG-07). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-ODG-032 Draft

```
Role: you assist the AI Status Message Owner at OmniDaily. Use case: Delay Notice Drafter (AIU-ODG-07). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-ODG-033 Check

```
Role: you assist the AI Status Message Owner at OmniDaily. Use case: Delay Notice Drafter (AIU-ODG-07). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-ODG-034 Explain a result

```
Role: you assist the AI Status Message Owner at OmniDaily. Use case: Delay Notice Drafter (AIU-ODG-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-ODG-035 Escalate

```
Role: you assist the AI Status Message Owner at OmniDaily. Use case: Delay Notice Drafter (AIU-ODG-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

## AIU-ODG-08 Return Path Advisor (Recommend)

Owner: Logistics and Returns Coordinator (ODG-R07). Suggests a return path, refund or replacement with the reason, within written rules.

### PR-ODG-036 Explain

```
Role: you assist the Logistics and Returns Coordinator at OmniDaily. Use case: Return Path Advisor (AIU-ODG-08). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-ODG-037 Draft

```
Role: you assist the Logistics and Returns Coordinator at OmniDaily. Use case: Return Path Advisor (AIU-ODG-08). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-ODG-038 Check

```
Role: you assist the Logistics and Returns Coordinator at OmniDaily. Use case: Return Path Advisor (AIU-ODG-08). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-ODG-039 Explain a result

```
Role: you assist the Logistics and Returns Coordinator at OmniDaily. Use case: Return Path Advisor (AIU-ODG-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-ODG-040 Escalate

```
Role: you assist the Logistics and Returns Coordinator at OmniDaily. Use case: Return Path Advisor (AIU-ODG-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

## AIU-ODG-09 Credit Block Triage Assistant (Recommend)

Owner: Credit and Billing Controller (ODG-R08). Suggests an owner and a reason for each credit block, for a person to accept.

### PR-ODG-041 Explain

```
Role: you assist the Credit and Billing Controller at OmniDaily. Use case: Credit Block Triage Assistant (AIU-ODG-09). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-ODG-042 Draft

```
Role: you assist the Credit and Billing Controller at OmniDaily. Use case: Credit Block Triage Assistant (AIU-ODG-09). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-ODG-043 Check

```
Role: you assist the Credit and Billing Controller at OmniDaily. Use case: Credit Block Triage Assistant (AIU-ODG-09). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-ODG-044 Explain a result

```
Role: you assist the Credit and Billing Controller at OmniDaily. Use case: Credit Block Triage Assistant (AIU-ODG-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-ODG-045 Escalate

```
Role: you assist the Credit and Billing Controller at OmniDaily. Use case: Credit Block Triage Assistant (AIU-ODG-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

## AIU-ODG-10 Order-to-Invoice Reconciler (Monitor)

Owner: Credit and Billing Controller (ODG-R08). Compares orders, deliveries and invoices and reports differences.

### PR-ODG-046 Explain

```
Role: you assist the Credit and Billing Controller at OmniDaily. Use case: Order-to-Invoice Reconciler (AIU-ODG-10). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-ODG-047 Draft

```
Role: you assist the Credit and Billing Controller at OmniDaily. Use case: Order-to-Invoice Reconciler (AIU-ODG-10). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-ODG-048 Check

```
Role: you assist the Credit and Billing Controller at OmniDaily. Use case: Order-to-Invoice Reconciler (AIU-ODG-10). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-ODG-049 Explain a result

```
Role: you assist the Credit and Billing Controller at OmniDaily. Use case: Order-to-Invoice Reconciler (AIU-ODG-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-ODG-050 Escalate

```
Role: you assist the Credit and Billing Controller at OmniDaily. Use case: Order-to-Invoice Reconciler (AIU-ODG-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

## AIU-ODG-11 Stuck Order Monitor (Monitor)

Owner: AI Exception Triage Reviewer (ODG-A03). Flags orders that are late, inconsistent between systems or waiting without an owner.

### PR-ODG-051 Explain

```
Role: you assist the AI Exception Triage Reviewer at OmniDaily. Use case: Stuck Order Monitor (AIU-ODG-11). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-ODG-052 Draft

```
Role: you assist the AI Exception Triage Reviewer at OmniDaily. Use case: Stuck Order Monitor (AIU-ODG-11). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-ODG-053 Check

```
Role: you assist the AI Exception Triage Reviewer at OmniDaily. Use case: Stuck Order Monitor (AIU-ODG-11). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-ODG-054 Explain a result

```
Role: you assist the AI Exception Triage Reviewer at OmniDaily. Use case: Stuck Order Monitor (AIU-ODG-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-ODG-055 Escalate

```
Role: you assist the AI Exception Triage Reviewer at OmniDaily. Use case: Stuck Order Monitor (AIU-ODG-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

## AIU-ODG-12 Exception Recovery Advisor (Recommend)

Owner: AI Order Agent Owner (ODG-A01). Suggests a substitute, split or cancel with the reason, within written limits, for an agent to accept.

### PR-ODG-056 Explain

```
Role: you assist the AI Order Agent Owner at OmniDaily. Use case: Exception Recovery Advisor (AIU-ODG-12). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-ODG-057 Draft

```
Role: you assist the AI Order Agent Owner at OmniDaily. Use case: Exception Recovery Advisor (AIU-ODG-12). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-ODG-058 Check

```
Role: you assist the AI Order Agent Owner at OmniDaily. Use case: Exception Recovery Advisor (AIU-ODG-12). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-ODG-059 Explain a result

```
Role: you assist the AI Order Agent Owner at OmniDaily. Use case: Exception Recovery Advisor (AIU-ODG-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-ODG-060 Escalate

```
Role: you assist the AI Order Agent Owner at OmniDaily. Use case: Exception Recovery Advisor (AIU-ODG-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.
