# OmniTech AI prompt library (CRM08)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OTS-01 Master Data Quality Monitor (Monitor)

Owner: Customer Master Data Steward (OTS-R03). Tracks duplicates, missing partner functions and stale records and reports the trend.

### PR-OTS-001 Explain

```
Role: you assist the Customer Master Data Steward at OmniTech. Use case: Master Data Quality Monitor (AIU-OTS-01). Explain in plain words what this use case does for enterprise IT buyers and renewal contacts, and list what it must never do.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OTS-002 Draft

```
Role: you assist the Customer Master Data Steward at OmniTech. Use case: Master Data Quality Monitor (AIU-OTS-01). Using only the approved inputs below, draft the output for reseller and partner contacts about product release and security notices. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OTS-003 Check

```
Role: you assist the Customer Master Data Steward at OmniTech. Use case: Master Data Quality Monitor (AIU-OTS-01). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OTS-004 Explain a result

```
Role: you assist the Customer Master Data Steward at OmniTech. Use case: Master Data Quality Monitor (AIU-OTS-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OTS-005 Escalate

```
Role: you assist the Customer Master Data Steward at OmniTech. Use case: Master Data Quality Monitor (AIU-OTS-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

## AIU-OTS-02 Order Rejection Explainer (Draft)

Owner: Order Operations Lead (OTS-R02). Drafts a plain reason for a rejected or held order for an agent to check.

### PR-OTS-006 Explain

```
Role: you assist the Order Operations Lead at OmniTech. Use case: Order Rejection Explainer (AIU-OTS-02). Explain in plain words what this use case does for developer and trial users, and list what it must never do.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OTS-007 Draft

```
Role: you assist the Order Operations Lead at OmniTech. Use case: Order Rejection Explainer (AIU-OTS-02). Using only the approved inputs below, draft the output for enterprise IT buyers and renewal contacts about renewal and expansion offers. Mark anything you are unsure of.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OTS-008 Check

```
Role: you assist the Order Operations Lead at OmniTech. Use case: Order Rejection Explainer (AIU-OTS-02). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OTS-009 Explain a result

```
Role: you assist the Order Operations Lead at OmniTech. Use case: Order Rejection Explainer (AIU-OTS-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OTS-010 Escalate

```
Role: you assist the Order Operations Lead at OmniTech. Use case: Order Rejection Explainer (AIU-OTS-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

## AIU-OTS-03 Duplicate Order Detector (Monitor)

Owner: Integration Lead for Channels, OMS and ERP (OTS-R10). Flags orders that look like repeats of one already accepted.

### PR-OTS-011 Explain

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniTech. Use case: Duplicate Order Detector (AIU-OTS-03). Explain in plain words what this use case does for reseller and partner contacts, and list what it must never do.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OTS-012 Draft

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniTech. Use case: Duplicate Order Detector (AIU-OTS-03). Using only the approved inputs below, draft the output for developer and trial users about trial-to-paid conversion. Mark anything you are unsure of.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OTS-013 Check

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniTech. Use case: Duplicate Order Detector (AIU-OTS-03). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OTS-014 Explain a result

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniTech. Use case: Duplicate Order Detector (AIU-OTS-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OTS-015 Escalate

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniTech. Use case: Duplicate Order Detector (AIU-OTS-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

## AIU-OTS-04 Promise Accuracy Monitor (Monitor)

Owner: Availability and Promise Planner (OTS-R05). Compares promised dates with delivered dates and reports the gap by cause.

### PR-OTS-016 Explain

```
Role: you assist the Availability and Promise Planner at OmniTech. Use case: Promise Accuracy Monitor (AIU-OTS-04). Explain in plain words what this use case does for enterprise IT buyers and renewal contacts, and list what it must never do.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OTS-017 Draft

```
Role: you assist the Availability and Promise Planner at OmniTech. Use case: Promise Accuracy Monitor (AIU-OTS-04). Using only the approved inputs below, draft the output for reseller and partner contacts about product release and security notices. Mark anything you are unsure of.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OTS-018 Check

```
Role: you assist the Availability and Promise Planner at OmniTech. Use case: Promise Accuracy Monitor (AIU-OTS-04). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OTS-019 Explain a result

```
Role: you assist the Availability and Promise Planner at OmniTech. Use case: Promise Accuracy Monitor (AIU-OTS-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OTS-020 Escalate

```
Role: you assist the Availability and Promise Planner at OmniTech. Use case: Promise Accuracy Monitor (AIU-OTS-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

## AIU-OTS-05 Promise Advisor (Recommend)

Owner: AI Promise and Sourcing Steward (OTS-A02). Suggests a delivery date and basis for an order line, for a person to accept.

### PR-OTS-021 Explain

```
Role: you assist the AI Promise and Sourcing Steward at OmniTech. Use case: Promise Advisor (AIU-OTS-05). Explain in plain words what this use case does for developer and trial users, and list what it must never do.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OTS-022 Draft

```
Role: you assist the AI Promise and Sourcing Steward at OmniTech. Use case: Promise Advisor (AIU-OTS-05). Using only the approved inputs below, draft the output for enterprise IT buyers and renewal contacts about renewal and expansion offers. Mark anything you are unsure of.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OTS-023 Check

```
Role: you assist the AI Promise and Sourcing Steward at OmniTech. Use case: Promise Advisor (AIU-OTS-05). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OTS-024 Explain a result

```
Role: you assist the AI Promise and Sourcing Steward at OmniTech. Use case: Promise Advisor (AIU-OTS-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OTS-025 Escalate

```
Role: you assist the AI Promise and Sourcing Steward at OmniTech. Use case: Promise Advisor (AIU-OTS-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

## AIU-OTS-06 Sourcing Rule Simulator (Recommend)

Owner: Sourcing and Fulfilment Planner (OTS-R06). Shows the cost and delivery effect of a sourcing rule change before release, with the assumptions.

### PR-OTS-026 Explain

```
Role: you assist the Sourcing and Fulfilment Planner at OmniTech. Use case: Sourcing Rule Simulator (AIU-OTS-06). Explain in plain words what this use case does for reseller and partner contacts, and list what it must never do.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OTS-027 Draft

```
Role: you assist the Sourcing and Fulfilment Planner at OmniTech. Use case: Sourcing Rule Simulator (AIU-OTS-06). Using only the approved inputs below, draft the output for developer and trial users about trial-to-paid conversion. Mark anything you are unsure of.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OTS-028 Check

```
Role: you assist the Sourcing and Fulfilment Planner at OmniTech. Use case: Sourcing Rule Simulator (AIU-OTS-06). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OTS-029 Explain a result

```
Role: you assist the Sourcing and Fulfilment Planner at OmniTech. Use case: Sourcing Rule Simulator (AIU-OTS-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OTS-030 Escalate

```
Role: you assist the Sourcing and Fulfilment Planner at OmniTech. Use case: Sourcing Rule Simulator (AIU-OTS-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

## AIU-OTS-07 Delay Notice Drafter (Draft)

Owner: AI Status Message Owner (OTS-A04). Drafts a delay message with the new date and the options available, for review.

### PR-OTS-031 Explain

```
Role: you assist the AI Status Message Owner at OmniTech. Use case: Delay Notice Drafter (AIU-OTS-07). Explain in plain words what this use case does for enterprise IT buyers and renewal contacts, and list what it must never do.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OTS-032 Draft

```
Role: you assist the AI Status Message Owner at OmniTech. Use case: Delay Notice Drafter (AIU-OTS-07). Using only the approved inputs below, draft the output for reseller and partner contacts about product release and security notices. Mark anything you are unsure of.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OTS-033 Check

```
Role: you assist the AI Status Message Owner at OmniTech. Use case: Delay Notice Drafter (AIU-OTS-07). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OTS-034 Explain a result

```
Role: you assist the AI Status Message Owner at OmniTech. Use case: Delay Notice Drafter (AIU-OTS-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OTS-035 Escalate

```
Role: you assist the AI Status Message Owner at OmniTech. Use case: Delay Notice Drafter (AIU-OTS-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

## AIU-OTS-08 Return Path Advisor (Recommend)

Owner: Logistics and Returns Coordinator (OTS-R07). Suggests a return path, refund or replacement with the reason, within written rules.

### PR-OTS-036 Explain

```
Role: you assist the Logistics and Returns Coordinator at OmniTech. Use case: Return Path Advisor (AIU-OTS-08). Explain in plain words what this use case does for developer and trial users, and list what it must never do.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OTS-037 Draft

```
Role: you assist the Logistics and Returns Coordinator at OmniTech. Use case: Return Path Advisor (AIU-OTS-08). Using only the approved inputs below, draft the output for enterprise IT buyers and renewal contacts about renewal and expansion offers. Mark anything you are unsure of.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OTS-038 Check

```
Role: you assist the Logistics and Returns Coordinator at OmniTech. Use case: Return Path Advisor (AIU-OTS-08). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OTS-039 Explain a result

```
Role: you assist the Logistics and Returns Coordinator at OmniTech. Use case: Return Path Advisor (AIU-OTS-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OTS-040 Escalate

```
Role: you assist the Logistics and Returns Coordinator at OmniTech. Use case: Return Path Advisor (AIU-OTS-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

## AIU-OTS-09 Credit Block Triage Assistant (Recommend)

Owner: Credit and Billing Controller (OTS-R08). Suggests an owner and a reason for each credit block, for a person to accept.

### PR-OTS-041 Explain

```
Role: you assist the Credit and Billing Controller at OmniTech. Use case: Credit Block Triage Assistant (AIU-OTS-09). Explain in plain words what this use case does for reseller and partner contacts, and list what it must never do.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OTS-042 Draft

```
Role: you assist the Credit and Billing Controller at OmniTech. Use case: Credit Block Triage Assistant (AIU-OTS-09). Using only the approved inputs below, draft the output for developer and trial users about trial-to-paid conversion. Mark anything you are unsure of.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OTS-043 Check

```
Role: you assist the Credit and Billing Controller at OmniTech. Use case: Credit Block Triage Assistant (AIU-OTS-09). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OTS-044 Explain a result

```
Role: you assist the Credit and Billing Controller at OmniTech. Use case: Credit Block Triage Assistant (AIU-OTS-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OTS-045 Escalate

```
Role: you assist the Credit and Billing Controller at OmniTech. Use case: Credit Block Triage Assistant (AIU-OTS-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

## AIU-OTS-10 Order-to-Invoice Reconciler (Monitor)

Owner: Credit and Billing Controller (OTS-R08). Compares orders, deliveries and invoices and reports differences.

### PR-OTS-046 Explain

```
Role: you assist the Credit and Billing Controller at OmniTech. Use case: Order-to-Invoice Reconciler (AIU-OTS-10). Explain in plain words what this use case does for enterprise IT buyers and renewal contacts, and list what it must never do.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OTS-047 Draft

```
Role: you assist the Credit and Billing Controller at OmniTech. Use case: Order-to-Invoice Reconciler (AIU-OTS-10). Using only the approved inputs below, draft the output for reseller and partner contacts about product release and security notices. Mark anything you are unsure of.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OTS-048 Check

```
Role: you assist the Credit and Billing Controller at OmniTech. Use case: Order-to-Invoice Reconciler (AIU-OTS-10). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OTS-049 Explain a result

```
Role: you assist the Credit and Billing Controller at OmniTech. Use case: Order-to-Invoice Reconciler (AIU-OTS-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OTS-050 Escalate

```
Role: you assist the Credit and Billing Controller at OmniTech. Use case: Order-to-Invoice Reconciler (AIU-OTS-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

## AIU-OTS-11 Stuck Order Monitor (Monitor)

Owner: AI Exception Triage Reviewer (OTS-A03). Flags orders that are late, inconsistent between systems or waiting without an owner.

### PR-OTS-051 Explain

```
Role: you assist the AI Exception Triage Reviewer at OmniTech. Use case: Stuck Order Monitor (AIU-OTS-11). Explain in plain words what this use case does for developer and trial users, and list what it must never do.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OTS-052 Draft

```
Role: you assist the AI Exception Triage Reviewer at OmniTech. Use case: Stuck Order Monitor (AIU-OTS-11). Using only the approved inputs below, draft the output for enterprise IT buyers and renewal contacts about renewal and expansion offers. Mark anything you are unsure of.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OTS-053 Check

```
Role: you assist the AI Exception Triage Reviewer at OmniTech. Use case: Stuck Order Monitor (AIU-OTS-11). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OTS-054 Explain a result

```
Role: you assist the AI Exception Triage Reviewer at OmniTech. Use case: Stuck Order Monitor (AIU-OTS-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OTS-055 Escalate

```
Role: you assist the AI Exception Triage Reviewer at OmniTech. Use case: Stuck Order Monitor (AIU-OTS-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

## AIU-OTS-12 Exception Recovery Advisor (Recommend)

Owner: AI Order Agent Owner (OTS-A01). Suggests a substitute, split or cancel with the reason, within written limits, for an agent to accept.

### PR-OTS-056 Explain

```
Role: you assist the AI Order Agent Owner at OmniTech. Use case: Exception Recovery Advisor (AIU-OTS-12). Explain in plain words what this use case does for reseller and partner contacts, and list what it must never do.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OTS-057 Draft

```
Role: you assist the AI Order Agent Owner at OmniTech. Use case: Exception Recovery Advisor (AIU-OTS-12). Using only the approved inputs below, draft the output for developer and trial users about trial-to-paid conversion. Mark anything you are unsure of.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OTS-058 Check

```
Role: you assist the AI Order Agent Owner at OmniTech. Use case: Exception Recovery Advisor (AIU-OTS-12). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OTS-059 Explain a result

```
Role: you assist the AI Order Agent Owner at OmniTech. Use case: Exception Recovery Advisor (AIU-OTS-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OTS-060 Escalate

```
Role: you assist the AI Order Agent Owner at OmniTech. Use case: Exception Recovery Advisor (AIU-OTS-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.
