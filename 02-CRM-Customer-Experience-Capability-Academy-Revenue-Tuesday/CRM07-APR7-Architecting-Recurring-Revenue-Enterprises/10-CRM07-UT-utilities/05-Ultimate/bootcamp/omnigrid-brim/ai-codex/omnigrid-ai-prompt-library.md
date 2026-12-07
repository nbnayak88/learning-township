# OmniGrid AI prompt library (CRM07)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OGU-01 Offer Impact Briefer (Draft)

Owner: Offer and Price Manager (OGU-R02). Drafts a short brief of how a new offer or price affects existing contracts, for the manager to check.

### PR-OGU-001 Explain

```
Role: you assist the Offer and Price Manager at OmniGrid. Use case: Offer Impact Briefer (AIU-OGU-01). Explain in plain words what this use case does for commercial and municipal accounts, and list what it must never do.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-OGU-002 Draft

```
Role: you assist the Offer and Price Manager at OmniGrid. Use case: Offer Impact Briefer (AIU-OGU-01). Using only the approved inputs below, draft the output for rooftop-solar and EV prosumers about energy-efficiency and solar programmes. Mark anything you are unsure of.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-OGU-003 Check

```
Role: you assist the Offer and Price Manager at OmniGrid. Use case: Offer Impact Briefer (AIU-OGU-01). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-OGU-004 Explain a result

```
Role: you assist the Offer and Price Manager at OmniGrid. Use case: Offer Impact Briefer (AIU-OGU-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-OGU-005 Escalate

```
Role: you assist the Offer and Price Manager at OmniGrid. Use case: Offer Impact Briefer (AIU-OGU-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

## AIU-OGU-02 Renewal Risk Monitor (Monitor)

Owner: Subscription Operations Lead (OGU-R03). Flags contracts near renewal or with a pending change that has no owner.

### PR-OGU-006 Explain

```
Role: you assist the Subscription Operations Lead at OmniGrid. Use case: Renewal Risk Monitor (AIU-OGU-02). Explain in plain words what this use case does for residential electricity and water customers, and list what it must never do.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-OGU-007 Draft

```
Role: you assist the Subscription Operations Lead at OmniGrid. Use case: Renewal Risk Monitor (AIU-OGU-02). Using only the approved inputs below, draft the output for commercial and municipal accounts about payment-plan and assistance programmes. Mark anything you are unsure of.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-OGU-008 Check

```
Role: you assist the Subscription Operations Lead at OmniGrid. Use case: Renewal Risk Monitor (AIU-OGU-02). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-OGU-009 Explain a result

```
Role: you assist the Subscription Operations Lead at OmniGrid. Use case: Renewal Risk Monitor (AIU-OGU-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-OGU-010 Escalate

```
Role: you assist the Subscription Operations Lead at OmniGrid. Use case: Renewal Risk Monitor (AIU-OGU-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

## AIU-OGU-03 Usage Anomaly Monitor (Monitor)

Owner: AI Usage Anomaly Steward (OGU-A02). Flags usage that is unusually high, low, duplicated or late for a contract.

### PR-OGU-011 Explain

```
Role: you assist the AI Usage Anomaly Steward at OmniGrid. Use case: Usage Anomaly Monitor (AIU-OGU-03). Explain in plain words what this use case does for rooftop-solar and EV prosumers, and list what it must never do.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-OGU-012 Draft

```
Role: you assist the AI Usage Anomaly Steward at OmniGrid. Use case: Usage Anomaly Monitor (AIU-OGU-03). Using only the approved inputs below, draft the output for residential electricity and water customers about demand-response programme enrolment. Mark anything you are unsure of.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-OGU-013 Check

```
Role: you assist the AI Usage Anomaly Steward at OmniGrid. Use case: Usage Anomaly Monitor (AIU-OGU-03). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-OGU-014 Explain a result

```
Role: you assist the AI Usage Anomaly Steward at OmniGrid. Use case: Usage Anomaly Monitor (AIU-OGU-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-OGU-015 Escalate

```
Role: you assist the AI Usage Anomaly Steward at OmniGrid. Use case: Usage Anomaly Monitor (AIU-OGU-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

## AIU-OGU-04 Usage Repair Advisor (Recommend)

Owner: Usage and Mediation Analyst (OGU-R04). Suggests a repair for a rejected usage record with the reason, for a person to accept.

### PR-OGU-016 Explain

```
Role: you assist the Usage and Mediation Analyst at OmniGrid. Use case: Usage Repair Advisor (AIU-OGU-04). Explain in plain words what this use case does for commercial and municipal accounts, and list what it must never do.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-OGU-017 Draft

```
Role: you assist the Usage and Mediation Analyst at OmniGrid. Use case: Usage Repair Advisor (AIU-OGU-04). Using only the approved inputs below, draft the output for rooftop-solar and EV prosumers about energy-efficiency and solar programmes. Mark anything you are unsure of.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-OGU-018 Check

```
Role: you assist the Usage and Mediation Analyst at OmniGrid. Use case: Usage Repair Advisor (AIU-OGU-04). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-OGU-019 Explain a result

```
Role: you assist the Usage and Mediation Analyst at OmniGrid. Use case: Usage Repair Advisor (AIU-OGU-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-OGU-020 Escalate

```
Role: you assist the Usage and Mediation Analyst at OmniGrid. Use case: Usage Repair Advisor (AIU-OGU-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

## AIU-OGU-05 Rating Result Checker (Monitor)

Owner: Rating and Charging Specialist (OGU-R05). Compares rated results with the price in force and reports differences.

### PR-OGU-021 Explain

```
Role: you assist the Rating and Charging Specialist at OmniGrid. Use case: Rating Result Checker (AIU-OGU-05). Explain in plain words what this use case does for residential electricity and water customers, and list what it must never do.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-OGU-022 Draft

```
Role: you assist the Rating and Charging Specialist at OmniGrid. Use case: Rating Result Checker (AIU-OGU-05). Using only the approved inputs below, draft the output for commercial and municipal accounts about payment-plan and assistance programmes. Mark anything you are unsure of.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-OGU-023 Check

```
Role: you assist the Rating and Charging Specialist at OmniGrid. Use case: Rating Result Checker (AIU-OGU-05). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-OGU-024 Explain a result

```
Role: you assist the Rating and Charging Specialist at OmniGrid. Use case: Rating Result Checker (AIU-OGU-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-OGU-025 Escalate

```
Role: you assist the Rating and Charging Specialist at OmniGrid. Use case: Rating Result Checker (AIU-OGU-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

## AIU-OGU-06 Invoice Explanation Drafter (Draft)

Owner: AI Invoice Explanation Reviewer (OGU-A03). Drafts a plain explanation of an invoice line from the charge on record for an agent to check.

### PR-OGU-026 Explain

```
Role: you assist the AI Invoice Explanation Reviewer at OmniGrid. Use case: Invoice Explanation Drafter (AIU-OGU-06). Explain in plain words what this use case does for rooftop-solar and EV prosumers, and list what it must never do.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-OGU-027 Draft

```
Role: you assist the AI Invoice Explanation Reviewer at OmniGrid. Use case: Invoice Explanation Drafter (AIU-OGU-06). Using only the approved inputs below, draft the output for residential electricity and water customers about demand-response programme enrolment. Mark anything you are unsure of.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-OGU-028 Check

```
Role: you assist the AI Invoice Explanation Reviewer at OmniGrid. Use case: Invoice Explanation Drafter (AIU-OGU-06). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-OGU-029 Explain a result

```
Role: you assist the AI Invoice Explanation Reviewer at OmniGrid. Use case: Invoice Explanation Drafter (AIU-OGU-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-OGU-030 Escalate

```
Role: you assist the AI Invoice Explanation Reviewer at OmniGrid. Use case: Invoice Explanation Drafter (AIU-OGU-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

## AIU-OGU-07 Held Invoice Triage Assistant (Recommend)

Owner: Billing and Invoicing Lead (OGU-R06). Suggests an owner and a fix for each held invoice, with the reason, for a person to accept.

### PR-OGU-031 Explain

```
Role: you assist the Billing and Invoicing Lead at OmniGrid. Use case: Held Invoice Triage Assistant (AIU-OGU-07). Explain in plain words what this use case does for commercial and municipal accounts, and list what it must never do.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-OGU-032 Draft

```
Role: you assist the Billing and Invoicing Lead at OmniGrid. Use case: Held Invoice Triage Assistant (AIU-OGU-07). Using only the approved inputs below, draft the output for rooftop-solar and EV prosumers about energy-efficiency and solar programmes. Mark anything you are unsure of.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-OGU-033 Check

```
Role: you assist the Billing and Invoicing Lead at OmniGrid. Use case: Held Invoice Triage Assistant (AIU-OGU-07). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-OGU-034 Explain a result

```
Role: you assist the Billing and Invoicing Lead at OmniGrid. Use case: Held Invoice Triage Assistant (AIU-OGU-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-OGU-035 Escalate

```
Role: you assist the Billing and Invoicing Lead at OmniGrid. Use case: Held Invoice Triage Assistant (AIU-OGU-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

## AIU-OGU-08 Unmatched Payment Matcher (Recommend)

Owner: Receivables and Collections Manager (OGU-R07). Proposes the open items an unmatched payment may belong to, with a confidence note.

### PR-OGU-036 Explain

```
Role: you assist the Receivables and Collections Manager at OmniGrid. Use case: Unmatched Payment Matcher (AIU-OGU-08). Explain in plain words what this use case does for residential electricity and water customers, and list what it must never do.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-OGU-037 Draft

```
Role: you assist the Receivables and Collections Manager at OmniGrid. Use case: Unmatched Payment Matcher (AIU-OGU-08). Using only the approved inputs below, draft the output for commercial and municipal accounts about payment-plan and assistance programmes. Mark anything you are unsure of.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-OGU-038 Check

```
Role: you assist the Receivables and Collections Manager at OmniGrid. Use case: Unmatched Payment Matcher (AIU-OGU-08). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-OGU-039 Explain a result

```
Role: you assist the Receivables and Collections Manager at OmniGrid. Use case: Unmatched Payment Matcher (AIU-OGU-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-OGU-040 Escalate

```
Role: you assist the Receivables and Collections Manager at OmniGrid. Use case: Unmatched Payment Matcher (AIU-OGU-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

## AIU-OGU-09 Collections Priority Advisor (Recommend)

Owner: AI Collections Prioritisation Owner (OGU-A04). Suggests which overdue accounts to contact first, with the reason, within the dunning rules.

### PR-OGU-041 Explain

```
Role: you assist the AI Collections Prioritisation Owner at OmniGrid. Use case: Collections Priority Advisor (AIU-OGU-09). Explain in plain words what this use case does for rooftop-solar and EV prosumers, and list what it must never do.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-OGU-042 Draft

```
Role: you assist the AI Collections Prioritisation Owner at OmniGrid. Use case: Collections Priority Advisor (AIU-OGU-09). Using only the approved inputs below, draft the output for residential electricity and water customers about demand-response programme enrolment. Mark anything you are unsure of.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-OGU-043 Check

```
Role: you assist the AI Collections Prioritisation Owner at OmniGrid. Use case: Collections Priority Advisor (AIU-OGU-09). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-OGU-044 Explain a result

```
Role: you assist the AI Collections Prioritisation Owner at OmniGrid. Use case: Collections Priority Advisor (AIU-OGU-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-OGU-045 Escalate

```
Role: you assist the AI Collections Prioritisation Owner at OmniGrid. Use case: Collections Priority Advisor (AIU-OGU-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

## AIU-OGU-10 Revenue Reconciliation Monitor (Monitor)

Owner: Revenue Accounting Lead (OGU-R08). Watches billing, receivables and revenue for differences at close and reports them.

### PR-OGU-046 Explain

```
Role: you assist the Revenue Accounting Lead at OmniGrid. Use case: Revenue Reconciliation Monitor (AIU-OGU-10). Explain in plain words what this use case does for commercial and municipal accounts, and list what it must never do.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-OGU-047 Draft

```
Role: you assist the Revenue Accounting Lead at OmniGrid. Use case: Revenue Reconciliation Monitor (AIU-OGU-10). Using only the approved inputs below, draft the output for rooftop-solar and EV prosumers about energy-efficiency and solar programmes. Mark anything you are unsure of.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-OGU-048 Check

```
Role: you assist the Revenue Accounting Lead at OmniGrid. Use case: Revenue Reconciliation Monitor (AIU-OGU-10). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-OGU-049 Explain a result

```
Role: you assist the Revenue Accounting Lead at OmniGrid. Use case: Revenue Reconciliation Monitor (AIU-OGU-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-OGU-050 Escalate

```
Role: you assist the Revenue Accounting Lead at OmniGrid. Use case: Revenue Reconciliation Monitor (AIU-OGU-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

## AIU-OGU-11 Partner Share Checker (Monitor)

Owner: Partner Settlement Analyst (OGU-R09). Recomputes partner shares from the agreement and flags differences.

### PR-OGU-051 Explain

```
Role: you assist the Partner Settlement Analyst at OmniGrid. Use case: Partner Share Checker (AIU-OGU-11). Explain in plain words what this use case does for residential electricity and water customers, and list what it must never do.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-OGU-052 Draft

```
Role: you assist the Partner Settlement Analyst at OmniGrid. Use case: Partner Share Checker (AIU-OGU-11). Using only the approved inputs below, draft the output for commercial and municipal accounts about payment-plan and assistance programmes. Mark anything you are unsure of.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-OGU-053 Check

```
Role: you assist the Partner Settlement Analyst at OmniGrid. Use case: Partner Share Checker (AIU-OGU-11). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-OGU-054 Explain a result

```
Role: you assist the Partner Settlement Analyst at OmniGrid. Use case: Partner Share Checker (AIU-OGU-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-OGU-055 Escalate

```
Role: you assist the Partner Settlement Analyst at OmniGrid. Use case: Partner Share Checker (AIU-OGU-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

## AIU-OGU-12 Dispute Triage Assistant (Recommend)

Owner: AI Billing Agent Owner (OGU-A01). Suggests a category and next step for an invoice dispute, with the reason, for an agent to accept.

### PR-OGU-056 Explain

```
Role: you assist the AI Billing Agent Owner at OmniGrid. Use case: Dispute Triage Assistant (AIU-OGU-12). Explain in plain words what this use case does for rooftop-solar and EV prosumers, and list what it must never do.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-OGU-057 Draft

```
Role: you assist the AI Billing Agent Owner at OmniGrid. Use case: Dispute Triage Assistant (AIU-OGU-12). Using only the approved inputs below, draft the output for residential electricity and water customers about demand-response programme enrolment. Mark anything you are unsure of.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-OGU-058 Check

```
Role: you assist the AI Billing Agent Owner at OmniGrid. Use case: Dispute Triage Assistant (AIU-OGU-12). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-OGU-059 Explain a result

```
Role: you assist the AI Billing Agent Owner at OmniGrid. Use case: Dispute Triage Assistant (AIU-OGU-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-OGU-060 Escalate

```
Role: you assist the AI Billing Agent Owner at OmniGrid. Use case: Dispute Triage Assistant (AIU-OGU-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.
