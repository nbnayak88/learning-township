# OmniSpace AI prompt library (CRM08)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OSP-01 Master Data Quality Monitor (Monitor)

Owner: Customer Master Data Steward (OSP-R03). Tracks duplicates, missing partner functions and stale records and reports the trend.

### PR-OSP-001 Explain

```
Role: you assist the Customer Master Data Steward at OmniSpace. Use case: Master Data Quality Monitor (AIU-OSP-01). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OSP-002 Draft

```
Role: you assist the Customer Master Data Steward at OmniSpace. Use case: Master Data Quality Monitor (AIU-OSP-01). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OSP-003 Check

```
Role: you assist the Customer Master Data Steward at OmniSpace. Use case: Master Data Quality Monitor (AIU-OSP-01). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OSP-004 Explain a result

```
Role: you assist the Customer Master Data Steward at OmniSpace. Use case: Master Data Quality Monitor (AIU-OSP-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OSP-005 Escalate

```
Role: you assist the Customer Master Data Steward at OmniSpace. Use case: Master Data Quality Monitor (AIU-OSP-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Customer Master Data Steward reviews the output before any use.

## AIU-OSP-02 Order Rejection Explainer (Draft)

Owner: Order Operations Lead (OSP-R02). Drafts a plain reason for a rejected or held order for an agent to check.

### PR-OSP-006 Explain

```
Role: you assist the Order Operations Lead at OmniSpace. Use case: Order Rejection Explainer (AIU-OSP-02). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OSP-007 Draft

```
Role: you assist the Order Operations Lead at OmniSpace. Use case: Order Rejection Explainer (AIU-OSP-02). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OSP-008 Check

```
Role: you assist the Order Operations Lead at OmniSpace. Use case: Order Rejection Explainer (AIU-OSP-02). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OSP-009 Explain a result

```
Role: you assist the Order Operations Lead at OmniSpace. Use case: Order Rejection Explainer (AIU-OSP-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

### PR-OSP-010 Escalate

```
Role: you assist the Order Operations Lead at OmniSpace. Use case: Order Rejection Explainer (AIU-OSP-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release or cancel an order. Uses supplied records only; marks anything unsure.

Human check: Order Operations Lead reviews the output before any use.

## AIU-OSP-03 Duplicate Order Detector (Monitor)

Owner: Integration Lead for Channels, OMS and ERP (OSP-R10). Flags orders that look like repeats of one already accepted.

### PR-OSP-011 Explain

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniSpace. Use case: Duplicate Order Detector (AIU-OSP-03). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OSP-012 Draft

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniSpace. Use case: Duplicate Order Detector (AIU-OSP-03). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OSP-013 Check

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniSpace. Use case: Duplicate Order Detector (AIU-OSP-03). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OSP-014 Explain a result

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniSpace. Use case: Duplicate Order Detector (AIU-OSP-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

### PR-OSP-015 Escalate

```
Role: you assist the Integration Lead for Channels, OMS and ERP at OmniSpace. Use case: Duplicate Order Detector (AIU-OSP-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: cancel or merge orders. Read-only; flags go to the integration lead.

Human check: Integration Lead for Channels, OMS and ERP reviews the output before any use.

## AIU-OSP-04 Promise Accuracy Monitor (Monitor)

Owner: Availability and Promise Planner (OSP-R05). Compares promised dates with delivered dates and reports the gap by cause.

### PR-OSP-016 Explain

```
Role: you assist the Availability and Promise Planner at OmniSpace. Use case: Promise Accuracy Monitor (AIU-OSP-04). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OSP-017 Draft

```
Role: you assist the Availability and Promise Planner at OmniSpace. Use case: Promise Accuracy Monitor (AIU-OSP-04). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OSP-018 Check

```
Role: you assist the Availability and Promise Planner at OmniSpace. Use case: Promise Accuracy Monitor (AIU-OSP-04). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OSP-019 Explain a result

```
Role: you assist the Availability and Promise Planner at OmniSpace. Use case: Promise Accuracy Monitor (AIU-OSP-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

### PR-OSP-020 Escalate

```
Role: you assist the Availability and Promise Planner at OmniSpace. Use case: Promise Accuracy Monitor (AIU-OSP-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a promise. Read-only; reports go to the planner.

Human check: Availability and Promise Planner reviews the output before any use.

## AIU-OSP-05 Promise Advisor (Recommend)

Owner: AI Promise and Sourcing Steward (OSP-A02). Suggests a delivery date and basis for an order line, for a person to accept.

### PR-OSP-021 Explain

```
Role: you assist the AI Promise and Sourcing Steward at OmniSpace. Use case: Promise Advisor (AIU-OSP-05). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OSP-022 Draft

```
Role: you assist the AI Promise and Sourcing Steward at OmniSpace. Use case: Promise Advisor (AIU-OSP-05). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OSP-023 Check

```
Role: you assist the AI Promise and Sourcing Steward at OmniSpace. Use case: Promise Advisor (AIU-OSP-05). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OSP-024 Explain a result

```
Role: you assist the AI Promise and Sourcing Steward at OmniSpace. Use case: Promise Advisor (AIU-OSP-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

### PR-OSP-025 Escalate

```
Role: you assist the AI Promise and Sourcing Steward at OmniSpace. Use case: Promise Advisor (AIU-OSP-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: commit a date to a customer. Reads stock and capacity data; the planner decides.

Human check: AI Promise and Sourcing Steward reviews the output before any use.

## AIU-OSP-06 Sourcing Rule Simulator (Recommend)

Owner: Sourcing and Fulfilment Planner (OSP-R06). Shows the cost and delivery effect of a sourcing rule change before release, with the assumptions.

### PR-OSP-026 Explain

```
Role: you assist the Sourcing and Fulfilment Planner at OmniSpace. Use case: Sourcing Rule Simulator (AIU-OSP-06). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OSP-027 Draft

```
Role: you assist the Sourcing and Fulfilment Planner at OmniSpace. Use case: Sourcing Rule Simulator (AIU-OSP-06). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OSP-028 Check

```
Role: you assist the Sourcing and Fulfilment Planner at OmniSpace. Use case: Sourcing Rule Simulator (AIU-OSP-06). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OSP-029 Explain a result

```
Role: you assist the Sourcing and Fulfilment Planner at OmniSpace. Use case: Sourcing Rule Simulator (AIU-OSP-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

### PR-OSP-030 Escalate

```
Role: you assist the Sourcing and Fulfilment Planner at OmniSpace. Use case: Sourcing Rule Simulator (AIU-OSP-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a sourcing rule. Suggestions only; the planner decides.

Human check: Sourcing and Fulfilment Planner reviews the output before any use.

## AIU-OSP-07 Delay Notice Drafter (Draft)

Owner: AI Status Message Owner (OSP-A04). Drafts a delay message with the new date and the options available, for review.

### PR-OSP-031 Explain

```
Role: you assist the AI Status Message Owner at OmniSpace. Use case: Delay Notice Drafter (AIU-OSP-07). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OSP-032 Draft

```
Role: you assist the AI Status Message Owner at OmniSpace. Use case: Delay Notice Drafter (AIU-OSP-07). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OSP-033 Check

```
Role: you assist the AI Status Message Owner at OmniSpace. Use case: Delay Notice Drafter (AIU-OSP-07). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OSP-034 Explain a result

```
Role: you assist the AI Status Message Owner at OmniSpace. Use case: Delay Notice Drafter (AIU-OSP-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

### PR-OSP-035 Escalate

```
Role: you assist the AI Status Message Owner at OmniSpace. Use case: Delay Notice Drafter (AIU-OSP-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message to a customer. Uses the shipment record only; an agent approves.

Human check: AI Status Message Owner reviews the output before any use.

## AIU-OSP-08 Return Path Advisor (Recommend)

Owner: Logistics and Returns Coordinator (OSP-R07). Suggests a return path, refund or replacement with the reason, within written rules.

### PR-OSP-036 Explain

```
Role: you assist the Logistics and Returns Coordinator at OmniSpace. Use case: Return Path Advisor (AIU-OSP-08). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OSP-037 Draft

```
Role: you assist the Logistics and Returns Coordinator at OmniSpace. Use case: Return Path Advisor (AIU-OSP-08). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OSP-038 Check

```
Role: you assist the Logistics and Returns Coordinator at OmniSpace. Use case: Return Path Advisor (AIU-OSP-08). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OSP-039 Explain a result

```
Role: you assist the Logistics and Returns Coordinator at OmniSpace. Use case: Return Path Advisor (AIU-OSP-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

### PR-OSP-040 Escalate

```
Role: you assist the Logistics and Returns Coordinator at OmniSpace. Use case: Return Path Advisor (AIU-OSP-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: issue a refund. Suggestions only; the coordinator decides.

Human check: Logistics and Returns Coordinator reviews the output before any use.

## AIU-OSP-09 Credit Block Triage Assistant (Recommend)

Owner: Credit and Billing Controller (OSP-R08). Suggests an owner and a reason for each credit block, for a person to accept.

### PR-OSP-041 Explain

```
Role: you assist the Credit and Billing Controller at OmniSpace. Use case: Credit Block Triage Assistant (AIU-OSP-09). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OSP-042 Draft

```
Role: you assist the Credit and Billing Controller at OmniSpace. Use case: Credit Block Triage Assistant (AIU-OSP-09). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OSP-043 Check

```
Role: you assist the Credit and Billing Controller at OmniSpace. Use case: Credit Block Triage Assistant (AIU-OSP-09). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OSP-044 Explain a result

```
Role: you assist the Credit and Billing Controller at OmniSpace. Use case: Credit Block Triage Assistant (AIU-OSP-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OSP-045 Escalate

```
Role: you assist the Credit and Billing Controller at OmniSpace. Use case: Credit Block Triage Assistant (AIU-OSP-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release or reject a block. Reads credit fields with a recorded purpose; the controller decides.

Human check: Credit and Billing Controller reviews the output before any use.

## AIU-OSP-10 Order-to-Invoice Reconciler (Monitor)

Owner: Credit and Billing Controller (OSP-R08). Compares orders, deliveries and invoices and reports differences.

### PR-OSP-046 Explain

```
Role: you assist the Credit and Billing Controller at OmniSpace. Use case: Order-to-Invoice Reconciler (AIU-OSP-10). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OSP-047 Draft

```
Role: you assist the Credit and Billing Controller at OmniSpace. Use case: Order-to-Invoice Reconciler (AIU-OSP-10). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OSP-048 Check

```
Role: you assist the Credit and Billing Controller at OmniSpace. Use case: Order-to-Invoice Reconciler (AIU-OSP-10). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OSP-049 Explain a result

```
Role: you assist the Credit and Billing Controller at OmniSpace. Use case: Order-to-Invoice Reconciler (AIU-OSP-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

### PR-OSP-050 Escalate

```
Role: you assist the Credit and Billing Controller at OmniSpace. Use case: Order-to-Invoice Reconciler (AIU-OSP-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit an order or invoice. Read-only; differences go to the controller.

Human check: Credit and Billing Controller reviews the output before any use.

## AIU-OSP-11 Stuck Order Monitor (Monitor)

Owner: AI Exception Triage Reviewer (OSP-A03). Flags orders that are late, inconsistent between systems or waiting without an owner.

### PR-OSP-051 Explain

```
Role: you assist the AI Exception Triage Reviewer at OmniSpace. Use case: Stuck Order Monitor (AIU-OSP-11). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OSP-052 Draft

```
Role: you assist the AI Exception Triage Reviewer at OmniSpace. Use case: Stuck Order Monitor (AIU-OSP-11). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OSP-053 Check

```
Role: you assist the AI Exception Triage Reviewer at OmniSpace. Use case: Stuck Order Monitor (AIU-OSP-11). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OSP-054 Explain a result

```
Role: you assist the AI Exception Triage Reviewer at OmniSpace. Use case: Stuck Order Monitor (AIU-OSP-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

### PR-OSP-055 Escalate

```
Role: you assist the AI Exception Triage Reviewer at OmniSpace. Use case: Stuck Order Monitor (AIU-OSP-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or cancel an order. Read-only; flags go to the operations lead.

Human check: AI Exception Triage Reviewer reviews the output before any use.

## AIU-OSP-12 Exception Recovery Advisor (Recommend)

Owner: AI Order Agent Owner (OSP-A01). Suggests a substitute, split or cancel with the reason, within written limits, for an agent to accept.

### PR-OSP-056 Explain

```
Role: you assist the AI Order Agent Owner at OmniSpace. Use case: Exception Recovery Advisor (AIU-OSP-12). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OSP-057 Draft

```
Role: you assist the AI Order Agent Owner at OmniSpace. Use case: Exception Recovery Advisor (AIU-OSP-12). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OSP-058 Check

```
Role: you assist the AI Order Agent Owner at OmniSpace. Use case: Exception Recovery Advisor (AIU-OSP-12). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OSP-059 Explain a result

```
Role: you assist the AI Order Agent Owner at OmniSpace. Use case: Exception Recovery Advisor (AIU-OSP-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.

### PR-OSP-060 Escalate

```
Role: you assist the AI Order Agent Owner at OmniSpace. Use case: Exception Recovery Advisor (AIU-OSP-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: execute a recovery. Suggestions only; the agent decides within limits.

Human check: AI Order Agent Owner reviews the output before any use.
