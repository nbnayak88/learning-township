# OmniCapital AI prompt library (CRM07)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OCF-01 Offer Impact Briefer (Draft)

Owner: Offer and Price Manager (OCF-R02). Drafts a short brief of how a new offer or price affects existing contracts, for the manager to check.

### PR-OCF-001 Explain

```
Role: you assist the Offer and Price Manager at OmniCapital. Use case: Offer Impact Briefer (AIU-OCF-01). Explain in plain words what this use case does for small-business account holders, and list what it must never do.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-OCF-002 Draft

```
Role: you assist the Offer and Price Manager at OmniCapital. Use case: Offer Impact Briefer (AIU-OCF-01). Using only the approved inputs below, draft the output for wealth and insurance clients about insurance renewal and cover reviews. Mark anything you are unsure of.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-OCF-003 Check

```
Role: you assist the Offer and Price Manager at OmniCapital. Use case: Offer Impact Briefer (AIU-OCF-01). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-OCF-004 Explain a result

```
Role: you assist the Offer and Price Manager at OmniCapital. Use case: Offer Impact Briefer (AIU-OCF-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-OCF-005 Escalate

```
Role: you assist the Offer and Price Manager at OmniCapital. Use case: Offer Impact Briefer (AIU-OCF-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

## AIU-OCF-02 Renewal Risk Monitor (Monitor)

Owner: Subscription Operations Lead (OCF-R03). Flags contracts near renewal or with a pending change that has no owner.

### PR-OCF-006 Explain

```
Role: you assist the Subscription Operations Lead at OmniCapital. Use case: Renewal Risk Monitor (AIU-OCF-02). Explain in plain words what this use case does for retail banking customers, and list what it must never do.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-OCF-007 Draft

```
Role: you assist the Subscription Operations Lead at OmniCapital. Use case: Renewal Risk Monitor (AIU-OCF-02). Using only the approved inputs below, draft the output for small-business account holders about card and payment features. Mark anything you are unsure of.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-OCF-008 Check

```
Role: you assist the Subscription Operations Lead at OmniCapital. Use case: Renewal Risk Monitor (AIU-OCF-02). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-OCF-009 Explain a result

```
Role: you assist the Subscription Operations Lead at OmniCapital. Use case: Renewal Risk Monitor (AIU-OCF-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-OCF-010 Escalate

```
Role: you assist the Subscription Operations Lead at OmniCapital. Use case: Renewal Risk Monitor (AIU-OCF-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

## AIU-OCF-03 Usage Anomaly Monitor (Monitor)

Owner: AI Usage Anomaly Steward (OCF-A02). Flags usage that is unusually high, low, duplicated or late for a contract.

### PR-OCF-011 Explain

```
Role: you assist the AI Usage Anomaly Steward at OmniCapital. Use case: Usage Anomaly Monitor (AIU-OCF-03). Explain in plain words what this use case does for wealth and insurance clients, and list what it must never do.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-OCF-012 Draft

```
Role: you assist the AI Usage Anomaly Steward at OmniCapital. Use case: Usage Anomaly Monitor (AIU-OCF-03). Using only the approved inputs below, draft the output for retail banking customers about savings and deposit offers. Mark anything you are unsure of.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-OCF-013 Check

```
Role: you assist the AI Usage Anomaly Steward at OmniCapital. Use case: Usage Anomaly Monitor (AIU-OCF-03). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-OCF-014 Explain a result

```
Role: you assist the AI Usage Anomaly Steward at OmniCapital. Use case: Usage Anomaly Monitor (AIU-OCF-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-OCF-015 Escalate

```
Role: you assist the AI Usage Anomaly Steward at OmniCapital. Use case: Usage Anomaly Monitor (AIU-OCF-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

## AIU-OCF-04 Usage Repair Advisor (Recommend)

Owner: Usage and Mediation Analyst (OCF-R04). Suggests a repair for a rejected usage record with the reason, for a person to accept.

### PR-OCF-016 Explain

```
Role: you assist the Usage and Mediation Analyst at OmniCapital. Use case: Usage Repair Advisor (AIU-OCF-04). Explain in plain words what this use case does for small-business account holders, and list what it must never do.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-OCF-017 Draft

```
Role: you assist the Usage and Mediation Analyst at OmniCapital. Use case: Usage Repair Advisor (AIU-OCF-04). Using only the approved inputs below, draft the output for wealth and insurance clients about insurance renewal and cover reviews. Mark anything you are unsure of.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-OCF-018 Check

```
Role: you assist the Usage and Mediation Analyst at OmniCapital. Use case: Usage Repair Advisor (AIU-OCF-04). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-OCF-019 Explain a result

```
Role: you assist the Usage and Mediation Analyst at OmniCapital. Use case: Usage Repair Advisor (AIU-OCF-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-OCF-020 Escalate

```
Role: you assist the Usage and Mediation Analyst at OmniCapital. Use case: Usage Repair Advisor (AIU-OCF-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

## AIU-OCF-05 Rating Result Checker (Monitor)

Owner: Rating and Charging Specialist (OCF-R05). Compares rated results with the price in force and reports differences.

### PR-OCF-021 Explain

```
Role: you assist the Rating and Charging Specialist at OmniCapital. Use case: Rating Result Checker (AIU-OCF-05). Explain in plain words what this use case does for retail banking customers, and list what it must never do.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-OCF-022 Draft

```
Role: you assist the Rating and Charging Specialist at OmniCapital. Use case: Rating Result Checker (AIU-OCF-05). Using only the approved inputs below, draft the output for small-business account holders about card and payment features. Mark anything you are unsure of.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-OCF-023 Check

```
Role: you assist the Rating and Charging Specialist at OmniCapital. Use case: Rating Result Checker (AIU-OCF-05). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-OCF-024 Explain a result

```
Role: you assist the Rating and Charging Specialist at OmniCapital. Use case: Rating Result Checker (AIU-OCF-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-OCF-025 Escalate

```
Role: you assist the Rating and Charging Specialist at OmniCapital. Use case: Rating Result Checker (AIU-OCF-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

## AIU-OCF-06 Invoice Explanation Drafter (Draft)

Owner: AI Invoice Explanation Reviewer (OCF-A03). Drafts a plain explanation of an invoice line from the charge on record for an agent to check.

### PR-OCF-026 Explain

```
Role: you assist the AI Invoice Explanation Reviewer at OmniCapital. Use case: Invoice Explanation Drafter (AIU-OCF-06). Explain in plain words what this use case does for wealth and insurance clients, and list what it must never do.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-OCF-027 Draft

```
Role: you assist the AI Invoice Explanation Reviewer at OmniCapital. Use case: Invoice Explanation Drafter (AIU-OCF-06). Using only the approved inputs below, draft the output for retail banking customers about savings and deposit offers. Mark anything you are unsure of.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-OCF-028 Check

```
Role: you assist the AI Invoice Explanation Reviewer at OmniCapital. Use case: Invoice Explanation Drafter (AIU-OCF-06). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-OCF-029 Explain a result

```
Role: you assist the AI Invoice Explanation Reviewer at OmniCapital. Use case: Invoice Explanation Drafter (AIU-OCF-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-OCF-030 Escalate

```
Role: you assist the AI Invoice Explanation Reviewer at OmniCapital. Use case: Invoice Explanation Drafter (AIU-OCF-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

## AIU-OCF-07 Held Invoice Triage Assistant (Recommend)

Owner: Billing and Invoicing Lead (OCF-R06). Suggests an owner and a fix for each held invoice, with the reason, for a person to accept.

### PR-OCF-031 Explain

```
Role: you assist the Billing and Invoicing Lead at OmniCapital. Use case: Held Invoice Triage Assistant (AIU-OCF-07). Explain in plain words what this use case does for small-business account holders, and list what it must never do.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-OCF-032 Draft

```
Role: you assist the Billing and Invoicing Lead at OmniCapital. Use case: Held Invoice Triage Assistant (AIU-OCF-07). Using only the approved inputs below, draft the output for wealth and insurance clients about insurance renewal and cover reviews. Mark anything you are unsure of.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-OCF-033 Check

```
Role: you assist the Billing and Invoicing Lead at OmniCapital. Use case: Held Invoice Triage Assistant (AIU-OCF-07). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-OCF-034 Explain a result

```
Role: you assist the Billing and Invoicing Lead at OmniCapital. Use case: Held Invoice Triage Assistant (AIU-OCF-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-OCF-035 Escalate

```
Role: you assist the Billing and Invoicing Lead at OmniCapital. Use case: Held Invoice Triage Assistant (AIU-OCF-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

## AIU-OCF-08 Unmatched Payment Matcher (Recommend)

Owner: Receivables and Collections Manager (OCF-R07). Proposes the open items an unmatched payment may belong to, with a confidence note.

### PR-OCF-036 Explain

```
Role: you assist the Receivables and Collections Manager at OmniCapital. Use case: Unmatched Payment Matcher (AIU-OCF-08). Explain in plain words what this use case does for retail banking customers, and list what it must never do.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-OCF-037 Draft

```
Role: you assist the Receivables and Collections Manager at OmniCapital. Use case: Unmatched Payment Matcher (AIU-OCF-08). Using only the approved inputs below, draft the output for small-business account holders about card and payment features. Mark anything you are unsure of.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-OCF-038 Check

```
Role: you assist the Receivables and Collections Manager at OmniCapital. Use case: Unmatched Payment Matcher (AIU-OCF-08). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-OCF-039 Explain a result

```
Role: you assist the Receivables and Collections Manager at OmniCapital. Use case: Unmatched Payment Matcher (AIU-OCF-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-OCF-040 Escalate

```
Role: you assist the Receivables and Collections Manager at OmniCapital. Use case: Unmatched Payment Matcher (AIU-OCF-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

## AIU-OCF-09 Collections Priority Advisor (Recommend)

Owner: AI Collections Prioritisation Owner (OCF-A04). Suggests which overdue accounts to contact first, with the reason, within the dunning rules.

### PR-OCF-041 Explain

```
Role: you assist the AI Collections Prioritisation Owner at OmniCapital. Use case: Collections Priority Advisor (AIU-OCF-09). Explain in plain words what this use case does for wealth and insurance clients, and list what it must never do.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-OCF-042 Draft

```
Role: you assist the AI Collections Prioritisation Owner at OmniCapital. Use case: Collections Priority Advisor (AIU-OCF-09). Using only the approved inputs below, draft the output for retail banking customers about savings and deposit offers. Mark anything you are unsure of.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-OCF-043 Check

```
Role: you assist the AI Collections Prioritisation Owner at OmniCapital. Use case: Collections Priority Advisor (AIU-OCF-09). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-OCF-044 Explain a result

```
Role: you assist the AI Collections Prioritisation Owner at OmniCapital. Use case: Collections Priority Advisor (AIU-OCF-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-OCF-045 Escalate

```
Role: you assist the AI Collections Prioritisation Owner at OmniCapital. Use case: Collections Priority Advisor (AIU-OCF-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

## AIU-OCF-10 Revenue Reconciliation Monitor (Monitor)

Owner: Revenue Accounting Lead (OCF-R08). Watches billing, receivables and revenue for differences at close and reports them.

### PR-OCF-046 Explain

```
Role: you assist the Revenue Accounting Lead at OmniCapital. Use case: Revenue Reconciliation Monitor (AIU-OCF-10). Explain in plain words what this use case does for small-business account holders, and list what it must never do.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-OCF-047 Draft

```
Role: you assist the Revenue Accounting Lead at OmniCapital. Use case: Revenue Reconciliation Monitor (AIU-OCF-10). Using only the approved inputs below, draft the output for wealth and insurance clients about insurance renewal and cover reviews. Mark anything you are unsure of.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-OCF-048 Check

```
Role: you assist the Revenue Accounting Lead at OmniCapital. Use case: Revenue Reconciliation Monitor (AIU-OCF-10). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-OCF-049 Explain a result

```
Role: you assist the Revenue Accounting Lead at OmniCapital. Use case: Revenue Reconciliation Monitor (AIU-OCF-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-OCF-050 Escalate

```
Role: you assist the Revenue Accounting Lead at OmniCapital. Use case: Revenue Reconciliation Monitor (AIU-OCF-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

## AIU-OCF-11 Partner Share Checker (Monitor)

Owner: Partner Settlement Analyst (OCF-R09). Recomputes partner shares from the agreement and flags differences.

### PR-OCF-051 Explain

```
Role: you assist the Partner Settlement Analyst at OmniCapital. Use case: Partner Share Checker (AIU-OCF-11). Explain in plain words what this use case does for retail banking customers, and list what it must never do.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-OCF-052 Draft

```
Role: you assist the Partner Settlement Analyst at OmniCapital. Use case: Partner Share Checker (AIU-OCF-11). Using only the approved inputs below, draft the output for small-business account holders about card and payment features. Mark anything you are unsure of.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-OCF-053 Check

```
Role: you assist the Partner Settlement Analyst at OmniCapital. Use case: Partner Share Checker (AIU-OCF-11). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-OCF-054 Explain a result

```
Role: you assist the Partner Settlement Analyst at OmniCapital. Use case: Partner Share Checker (AIU-OCF-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-OCF-055 Escalate

```
Role: you assist the Partner Settlement Analyst at OmniCapital. Use case: Partner Share Checker (AIU-OCF-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

## AIU-OCF-12 Dispute Triage Assistant (Recommend)

Owner: AI Billing Agent Owner (OCF-A01). Suggests a category and next step for an invoice dispute, with the reason, for an agent to accept.

### PR-OCF-056 Explain

```
Role: you assist the AI Billing Agent Owner at OmniCapital. Use case: Dispute Triage Assistant (AIU-OCF-12). Explain in plain words what this use case does for wealth and insurance clients, and list what it must never do.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-OCF-057 Draft

```
Role: you assist the AI Billing Agent Owner at OmniCapital. Use case: Dispute Triage Assistant (AIU-OCF-12). Using only the approved inputs below, draft the output for retail banking customers about savings and deposit offers. Mark anything you are unsure of.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-OCF-058 Check

```
Role: you assist the AI Billing Agent Owner at OmniCapital. Use case: Dispute Triage Assistant (AIU-OCF-12). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-OCF-059 Explain a result

```
Role: you assist the AI Billing Agent Owner at OmniCapital. Use case: Dispute Triage Assistant (AIU-OCF-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-OCF-060 Escalate

```
Role: you assist the AI Billing Agent Owner at OmniCapital. Use case: Dispute Triage Assistant (AIU-OCF-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.
