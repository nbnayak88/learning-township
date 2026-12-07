# OmniVerse AI prompt library (CRM08)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVE-01 Master Data Quality Monitor (Monitor)

Owner: Customer Master Data Steward (OVE-R03). Tracks duplicates, missing partner functions and stale records and reports the trend.

### PR-OVE-001 Explain

```
Role: you assist the Customer Master Data Steward at OmniVerse. Use case: Master Data Quality Monitor (AIU-OVE-01). Explain in plain words what this use case does for commercial fuel-card fleet accounts, and list what it must never do.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OVE-002 Draft

```
Role: you assist the Customer Master Data Steward at OmniVerse. Use case: Master Data Quality Monitor (AIU-OVE-01). Using only the approved inputs below, draft the output for industrial power and gas customers about fuel-card loyalty rewards. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OVE-003 Check

```
Role: you assist the Customer Master Data Steward at OmniVerse. Use case: Master Data Quality Monitor (AIU-OVE-01). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OVE-004 Explain a result

```
Role: you assist the Customer Master Data Steward at OmniVerse. Use case: Master Data Quality Monitor (AIU-OVE-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OVE-005 Escalate

```
Role: you assist the Customer Master Data Steward at OmniVerse. Use case: Master Data Quality Monitor (AIU-OVE-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

## AIU-OVE-02 Order Rejection Explainer (Draft)

Owner: Order Operations Lead (OVE-R02). Drafts a plain reason for a rejected or held order for an agent to check.

### PR-OVE-006 Explain

```
Role: you assist the Order Operations Lead at OmniVerse. Use case: Order Rejection Explainer (AIU-OVE-02). Explain in plain words what this use case does for retail energy households, and list what it must never do.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OVE-007 Draft

```
Role: you assist the Order Operations Lead at OmniVerse. Use case: Order Rejection Explainer (AIU-OVE-02). Using only the approved inputs below, draft the output for commercial fuel-card fleet accounts about EV charging subscriptions. Mark anything you are unsure of.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OVE-008 Check

```
Role: you assist the Order Operations Lead at OmniVerse. Use case: Order Rejection Explainer (AIU-OVE-02). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OVE-009 Explain a result

```
Role: you assist the Order Operations Lead at OmniVerse. Use case: Order Rejection Explainer (AIU-OVE-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OVE-010 Escalate

```
Role: you assist the Order Operations Lead at OmniVerse. Use case: Order Rejection Explainer (AIU-OVE-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

## AIU-OVE-03 Duplicate Order Detector (Monitor)

Owner: Integration Lead for Channels, OMS and ERP (OVE-R10). Flags orders that look like repeats of one already accepted.

### PR-OVE-011 Explain

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniVerse. Use case: Duplicate Order Detector (AIU-OVE-03). Explain in plain words what this use case does for industrial power and gas customers, and list what it must never do.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OVE-012 Draft

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniVerse. Use case: Duplicate Order Detector (AIU-OVE-03). Using only the approved inputs below, draft the output for retail energy households about dual-fuel plan upgrades. Mark anything you are unsure of.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OVE-013 Check

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniVerse. Use case: Duplicate Order Detector (AIU-OVE-03). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OVE-014 Explain a result

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniVerse. Use case: Duplicate Order Detector (AIU-OVE-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OVE-015 Escalate

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniVerse. Use case: Duplicate Order Detector (AIU-OVE-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

## AIU-OVE-04 Promise Accuracy Monitor (Monitor)

Owner: Availability and Promise Planner (OVE-R05). Compares promised dates with delivered dates and reports the gap by cause.

### PR-OVE-016 Explain

```
Role: you assist the Availability and Promise Planner at OmniVerse. Use case: Promise Accuracy Monitor (AIU-OVE-04). Explain in plain words what this use case does for commercial fuel-card fleet accounts, and list what it must never do.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OVE-017 Draft

```
Role: you assist the Availability and Promise Planner at OmniVerse. Use case: Promise Accuracy Monitor (AIU-OVE-04). Using only the approved inputs below, draft the output for industrial power and gas customers about fuel-card loyalty rewards. Mark anything you are unsure of.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OVE-018 Check

```
Role: you assist the Availability and Promise Planner at OmniVerse. Use case: Promise Accuracy Monitor (AIU-OVE-04). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OVE-019 Explain a result

```
Role: you assist the Availability and Promise Planner at OmniVerse. Use case: Promise Accuracy Monitor (AIU-OVE-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OVE-020 Escalate

```
Role: you assist the Availability and Promise Planner at OmniVerse. Use case: Promise Accuracy Monitor (AIU-OVE-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

## AIU-OVE-05 Promise Advisor (Recommend)

Owner: AI Promise and Sourcing Steward (OVE-A02). Suggests a delivery date and basis for an order line, for a person to accept.

### PR-OVE-021 Explain

```
Role: you assist the AI Promise and Sourcing Steward at OmniVerse. Use case: Promise Advisor (AIU-OVE-05). Explain in plain words what this use case does for retail energy households, and list what it must never do.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OVE-022 Draft

```
Role: you assist the AI Promise and Sourcing Steward at OmniVerse. Use case: Promise Advisor (AIU-OVE-05). Using only the approved inputs below, draft the output for commercial fuel-card fleet accounts about EV charging subscriptions. Mark anything you are unsure of.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OVE-023 Check

```
Role: you assist the AI Promise and Sourcing Steward at OmniVerse. Use case: Promise Advisor (AIU-OVE-05). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OVE-024 Explain a result

```
Role: you assist the AI Promise and Sourcing Steward at OmniVerse. Use case: Promise Advisor (AIU-OVE-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OVE-025 Escalate

```
Role: you assist the AI Promise and Sourcing Steward at OmniVerse. Use case: Promise Advisor (AIU-OVE-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

## AIU-OVE-06 Sourcing Rule Simulator (Recommend)

Owner: Sourcing and Fulfilment Planner (OVE-R06). Shows the cost and delivery effect of a sourcing rule change before release, with the assumptions.

### PR-OVE-026 Explain

```
Role: you assist the Sourcing and Fulfilment Planner at OmniVerse. Use case: Sourcing Rule Simulator (AIU-OVE-06). Explain in plain words what this use case does for industrial power and gas customers, and list what it must never do.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OVE-027 Draft

```
Role: you assist the Sourcing and Fulfilment Planner at OmniVerse. Use case: Sourcing Rule Simulator (AIU-OVE-06). Using only the approved inputs below, draft the output for retail energy households about dual-fuel plan upgrades. Mark anything you are unsure of.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OVE-028 Check

```
Role: you assist the Sourcing and Fulfilment Planner at OmniVerse. Use case: Sourcing Rule Simulator (AIU-OVE-06). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OVE-029 Explain a result

```
Role: you assist the Sourcing and Fulfilment Planner at OmniVerse. Use case: Sourcing Rule Simulator (AIU-OVE-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OVE-030 Escalate

```
Role: you assist the Sourcing and Fulfilment Planner at OmniVerse. Use case: Sourcing Rule Simulator (AIU-OVE-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

## AIU-OVE-07 Delay Notice Drafter (Draft)

Owner: AI Status Message Owner (OVE-A04). Drafts a delay message with the new date and the options available, for review.

### PR-OVE-031 Explain

```
Role: you assist the AI Status Message Owner at OmniVerse. Use case: Delay Notice Drafter (AIU-OVE-07). Explain in plain words what this use case does for commercial fuel-card fleet accounts, and list what it must never do.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OVE-032 Draft

```
Role: you assist the AI Status Message Owner at OmniVerse. Use case: Delay Notice Drafter (AIU-OVE-07). Using only the approved inputs below, draft the output for industrial power and gas customers about fuel-card loyalty rewards. Mark anything you are unsure of.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OVE-033 Check

```
Role: you assist the AI Status Message Owner at OmniVerse. Use case: Delay Notice Drafter (AIU-OVE-07). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OVE-034 Explain a result

```
Role: you assist the AI Status Message Owner at OmniVerse. Use case: Delay Notice Drafter (AIU-OVE-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OVE-035 Escalate

```
Role: you assist the AI Status Message Owner at OmniVerse. Use case: Delay Notice Drafter (AIU-OVE-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

## AIU-OVE-08 Return Path Advisor (Recommend)

Owner: Logistics and Returns Coordinator (OVE-R07). Suggests a return path, refund or replacement with the reason, within written rules.

### PR-OVE-036 Explain

```
Role: you assist the Logistics and Returns Coordinator at OmniVerse. Use case: Return Path Advisor (AIU-OVE-08). Explain in plain words what this use case does for retail energy households, and list what it must never do.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OVE-037 Draft

```
Role: you assist the Logistics and Returns Coordinator at OmniVerse. Use case: Return Path Advisor (AIU-OVE-08). Using only the approved inputs below, draft the output for commercial fuel-card fleet accounts about EV charging subscriptions. Mark anything you are unsure of.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OVE-038 Check

```
Role: you assist the Logistics and Returns Coordinator at OmniVerse. Use case: Return Path Advisor (AIU-OVE-08). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OVE-039 Explain a result

```
Role: you assist the Logistics and Returns Coordinator at OmniVerse. Use case: Return Path Advisor (AIU-OVE-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OVE-040 Escalate

```
Role: you assist the Logistics and Returns Coordinator at OmniVerse. Use case: Return Path Advisor (AIU-OVE-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

## AIU-OVE-09 Credit Block Triage Assistant (Recommend)

Owner: Credit and Billing Controller (OVE-R08). Suggests an owner and a reason for each credit block, for a person to accept.

### PR-OVE-041 Explain

```
Role: you assist the Credit and Billing Controller at OmniVerse. Use case: Credit Block Triage Assistant (AIU-OVE-09). Explain in plain words what this use case does for industrial power and gas customers, and list what it must never do.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OVE-042 Draft

```
Role: you assist the Credit and Billing Controller at OmniVerse. Use case: Credit Block Triage Assistant (AIU-OVE-09). Using only the approved inputs below, draft the output for retail energy households about dual-fuel plan upgrades. Mark anything you are unsure of.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OVE-043 Check

```
Role: you assist the Credit and Billing Controller at OmniVerse. Use case: Credit Block Triage Assistant (AIU-OVE-09). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OVE-044 Explain a result

```
Role: you assist the Credit and Billing Controller at OmniVerse. Use case: Credit Block Triage Assistant (AIU-OVE-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OVE-045 Escalate

```
Role: you assist the Credit and Billing Controller at OmniVerse. Use case: Credit Block Triage Assistant (AIU-OVE-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

## AIU-OVE-10 Order-to-Invoice Reconciler (Monitor)

Owner: Credit and Billing Controller (OVE-R08). Compares orders, deliveries and invoices and reports differences.

### PR-OVE-046 Explain

```
Role: you assist the Credit and Billing Controller at OmniVerse. Use case: Order-to-Invoice Reconciler (AIU-OVE-10). Explain in plain words what this use case does for commercial fuel-card fleet accounts, and list what it must never do.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OVE-047 Draft

```
Role: you assist the Credit and Billing Controller at OmniVerse. Use case: Order-to-Invoice Reconciler (AIU-OVE-10). Using only the approved inputs below, draft the output for industrial power and gas customers about fuel-card loyalty rewards. Mark anything you are unsure of.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OVE-048 Check

```
Role: you assist the Credit and Billing Controller at OmniVerse. Use case: Order-to-Invoice Reconciler (AIU-OVE-10). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OVE-049 Explain a result

```
Role: you assist the Credit and Billing Controller at OmniVerse. Use case: Order-to-Invoice Reconciler (AIU-OVE-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OVE-050 Escalate

```
Role: you assist the Credit and Billing Controller at OmniVerse. Use case: Order-to-Invoice Reconciler (AIU-OVE-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

## AIU-OVE-11 Stuck Order Monitor (Monitor)

Owner: AI Exception Triage Reviewer (OVE-A03). Flags orders that are late, inconsistent between systems or waiting without an owner.

### PR-OVE-051 Explain

```
Role: you assist the AI Exception Triage Reviewer at OmniVerse. Use case: Stuck Order Monitor (AIU-OVE-11). Explain in plain words what this use case does for retail energy households, and list what it must never do.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OVE-052 Draft

```
Role: you assist the AI Exception Triage Reviewer at OmniVerse. Use case: Stuck Order Monitor (AIU-OVE-11). Using only the approved inputs below, draft the output for commercial fuel-card fleet accounts about EV charging subscriptions. Mark anything you are unsure of.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OVE-053 Check

```
Role: you assist the AI Exception Triage Reviewer at OmniVerse. Use case: Stuck Order Monitor (AIU-OVE-11). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OVE-054 Explain a result

```
Role: you assist the AI Exception Triage Reviewer at OmniVerse. Use case: Stuck Order Monitor (AIU-OVE-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OVE-055 Escalate

```
Role: you assist the AI Exception Triage Reviewer at OmniVerse. Use case: Stuck Order Monitor (AIU-OVE-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

## AIU-OVE-12 Exception Recovery Advisor (Recommend)

Owner: AI Order Agent Owner (OVE-A01). Suggests a substitute, split or cancel with the reason, within written limits, for an agent to accept.

### PR-OVE-056 Explain

```
Role: you assist the AI Order Agent Owner at OmniVerse. Use case: Exception Recovery Advisor (AIU-OVE-12). Explain in plain words what this use case does for industrial power and gas customers, and list what it must never do.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OVE-057 Draft

```
Role: you assist the AI Order Agent Owner at OmniVerse. Use case: Exception Recovery Advisor (AIU-OVE-12). Using only the approved inputs below, draft the output for retail energy households about dual-fuel plan upgrades. Mark anything you are unsure of.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OVE-058 Check

```
Role: you assist the AI Order Agent Owner at OmniVerse. Use case: Exception Recovery Advisor (AIU-OVE-12). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OVE-059 Explain a result

```
Role: you assist the AI Order Agent Owner at OmniVerse. Use case: Exception Recovery Advisor (AIU-OVE-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OVE-060 Escalate

```
Role: you assist the AI Order Agent Owner at OmniVerse. Use case: Exception Recovery Advisor (AIU-OVE-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.
