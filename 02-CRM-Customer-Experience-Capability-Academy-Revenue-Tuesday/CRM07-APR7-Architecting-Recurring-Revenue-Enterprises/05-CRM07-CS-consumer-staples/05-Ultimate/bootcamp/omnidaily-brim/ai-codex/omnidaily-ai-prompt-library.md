# OmniDaily AI prompt library (CRM07)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-ODG-01 Offer Impact Briefer (Draft)

Owner: Offer and Price Manager (ODG-R02). Drafts a short brief of how a new offer or price affects existing contracts, for the manager to check.

### PR-ODG-001 Explain

```
Role: you assist the Offer and Price Manager at OmniDaily. Use case: Offer Impact Briefer (AIU-ODG-01). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-ODG-002 Draft

```
Role: you assist the Offer and Price Manager at OmniDaily. Use case: Offer Impact Briefer (AIU-ODG-01). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-ODG-003 Check

```
Role: you assist the Offer and Price Manager at OmniDaily. Use case: Offer Impact Briefer (AIU-ODG-01). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-ODG-004 Explain a result

```
Role: you assist the Offer and Price Manager at OmniDaily. Use case: Offer Impact Briefer (AIU-ODG-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-ODG-005 Escalate

```
Role: you assist the Offer and Price Manager at OmniDaily. Use case: Offer Impact Briefer (AIU-ODG-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

## AIU-ODG-02 Renewal Risk Monitor (Monitor)

Owner: Subscription Operations Lead (ODG-R03). Flags contracts near renewal or with a pending change that has no owner.

### PR-ODG-006 Explain

```
Role: you assist the Subscription Operations Lead at OmniDaily. Use case: Renewal Risk Monitor (AIU-ODG-02). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-ODG-007 Draft

```
Role: you assist the Subscription Operations Lead at OmniDaily. Use case: Renewal Risk Monitor (AIU-ODG-02). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-ODG-008 Check

```
Role: you assist the Subscription Operations Lead at OmniDaily. Use case: Renewal Risk Monitor (AIU-ODG-02). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-ODG-009 Explain a result

```
Role: you assist the Subscription Operations Lead at OmniDaily. Use case: Renewal Risk Monitor (AIU-ODG-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-ODG-010 Escalate

```
Role: you assist the Subscription Operations Lead at OmniDaily. Use case: Renewal Risk Monitor (AIU-ODG-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

## AIU-ODG-03 Usage Anomaly Monitor (Monitor)

Owner: AI Usage Anomaly Steward (ODG-A02). Flags usage that is unusually high, low, duplicated or late for a contract.

### PR-ODG-011 Explain

```
Role: you assist the AI Usage Anomaly Steward at OmniDaily. Use case: Usage Anomaly Monitor (AIU-ODG-03). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-ODG-012 Draft

```
Role: you assist the AI Usage Anomaly Steward at OmniDaily. Use case: Usage Anomaly Monitor (AIU-ODG-03). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-ODG-013 Check

```
Role: you assist the AI Usage Anomaly Steward at OmniDaily. Use case: Usage Anomaly Monitor (AIU-ODG-03). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-ODG-014 Explain a result

```
Role: you assist the AI Usage Anomaly Steward at OmniDaily. Use case: Usage Anomaly Monitor (AIU-ODG-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-ODG-015 Escalate

```
Role: you assist the AI Usage Anomaly Steward at OmniDaily. Use case: Usage Anomaly Monitor (AIU-ODG-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

## AIU-ODG-04 Usage Repair Advisor (Recommend)

Owner: Usage and Mediation Analyst (ODG-R04). Suggests a repair for a rejected usage record with the reason, for a person to accept.

### PR-ODG-016 Explain

```
Role: you assist the Usage and Mediation Analyst at OmniDaily. Use case: Usage Repair Advisor (AIU-ODG-04). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-ODG-017 Draft

```
Role: you assist the Usage and Mediation Analyst at OmniDaily. Use case: Usage Repair Advisor (AIU-ODG-04). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-ODG-018 Check

```
Role: you assist the Usage and Mediation Analyst at OmniDaily. Use case: Usage Repair Advisor (AIU-ODG-04). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-ODG-019 Explain a result

```
Role: you assist the Usage and Mediation Analyst at OmniDaily. Use case: Usage Repair Advisor (AIU-ODG-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-ODG-020 Escalate

```
Role: you assist the Usage and Mediation Analyst at OmniDaily. Use case: Usage Repair Advisor (AIU-ODG-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

## AIU-ODG-05 Rating Result Checker (Monitor)

Owner: Rating and Charging Specialist (ODG-R05). Compares rated results with the price in force and reports differences.

### PR-ODG-021 Explain

```
Role: you assist the Rating and Charging Specialist at OmniDaily. Use case: Rating Result Checker (AIU-ODG-05). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-ODG-022 Draft

```
Role: you assist the Rating and Charging Specialist at OmniDaily. Use case: Rating Result Checker (AIU-ODG-05). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-ODG-023 Check

```
Role: you assist the Rating and Charging Specialist at OmniDaily. Use case: Rating Result Checker (AIU-ODG-05). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-ODG-024 Explain a result

```
Role: you assist the Rating and Charging Specialist at OmniDaily. Use case: Rating Result Checker (AIU-ODG-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-ODG-025 Escalate

```
Role: you assist the Rating and Charging Specialist at OmniDaily. Use case: Rating Result Checker (AIU-ODG-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

## AIU-ODG-06 Invoice Explanation Drafter (Draft)

Owner: AI Invoice Explanation Reviewer (ODG-A03). Drafts a plain explanation of an invoice line from the charge on record for an agent to check.

### PR-ODG-026 Explain

```
Role: you assist the AI Invoice Explanation Reviewer at OmniDaily. Use case: Invoice Explanation Drafter (AIU-ODG-06). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-ODG-027 Draft

```
Role: you assist the AI Invoice Explanation Reviewer at OmniDaily. Use case: Invoice Explanation Drafter (AIU-ODG-06). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-ODG-028 Check

```
Role: you assist the AI Invoice Explanation Reviewer at OmniDaily. Use case: Invoice Explanation Drafter (AIU-ODG-06). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-ODG-029 Explain a result

```
Role: you assist the AI Invoice Explanation Reviewer at OmniDaily. Use case: Invoice Explanation Drafter (AIU-ODG-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-ODG-030 Escalate

```
Role: you assist the AI Invoice Explanation Reviewer at OmniDaily. Use case: Invoice Explanation Drafter (AIU-ODG-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

## AIU-ODG-07 Held Invoice Triage Assistant (Recommend)

Owner: Billing and Invoicing Lead (ODG-R06). Suggests an owner and a fix for each held invoice, with the reason, for a person to accept.

### PR-ODG-031 Explain

```
Role: you assist the Billing and Invoicing Lead at OmniDaily. Use case: Held Invoice Triage Assistant (AIU-ODG-07). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-ODG-032 Draft

```
Role: you assist the Billing and Invoicing Lead at OmniDaily. Use case: Held Invoice Triage Assistant (AIU-ODG-07). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-ODG-033 Check

```
Role: you assist the Billing and Invoicing Lead at OmniDaily. Use case: Held Invoice Triage Assistant (AIU-ODG-07). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-ODG-034 Explain a result

```
Role: you assist the Billing and Invoicing Lead at OmniDaily. Use case: Held Invoice Triage Assistant (AIU-ODG-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-ODG-035 Escalate

```
Role: you assist the Billing and Invoicing Lead at OmniDaily. Use case: Held Invoice Triage Assistant (AIU-ODG-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

## AIU-ODG-08 Unmatched Payment Matcher (Recommend)

Owner: Receivables and Collections Manager (ODG-R07). Proposes the open items an unmatched payment may belong to, with a confidence note.

### PR-ODG-036 Explain

```
Role: you assist the Receivables and Collections Manager at OmniDaily. Use case: Unmatched Payment Matcher (AIU-ODG-08). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-ODG-037 Draft

```
Role: you assist the Receivables and Collections Manager at OmniDaily. Use case: Unmatched Payment Matcher (AIU-ODG-08). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-ODG-038 Check

```
Role: you assist the Receivables and Collections Manager at OmniDaily. Use case: Unmatched Payment Matcher (AIU-ODG-08). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-ODG-039 Explain a result

```
Role: you assist the Receivables and Collections Manager at OmniDaily. Use case: Unmatched Payment Matcher (AIU-ODG-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-ODG-040 Escalate

```
Role: you assist the Receivables and Collections Manager at OmniDaily. Use case: Unmatched Payment Matcher (AIU-ODG-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

## AIU-ODG-09 Collections Priority Advisor (Recommend)

Owner: AI Collections Prioritisation Owner (ODG-A04). Suggests which overdue accounts to contact first, with the reason, within the dunning rules.

### PR-ODG-041 Explain

```
Role: you assist the AI Collections Prioritisation Owner at OmniDaily. Use case: Collections Priority Advisor (AIU-ODG-09). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-ODG-042 Draft

```
Role: you assist the AI Collections Prioritisation Owner at OmniDaily. Use case: Collections Priority Advisor (AIU-ODG-09). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-ODG-043 Check

```
Role: you assist the AI Collections Prioritisation Owner at OmniDaily. Use case: Collections Priority Advisor (AIU-ODG-09). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-ODG-044 Explain a result

```
Role: you assist the AI Collections Prioritisation Owner at OmniDaily. Use case: Collections Priority Advisor (AIU-ODG-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-ODG-045 Escalate

```
Role: you assist the AI Collections Prioritisation Owner at OmniDaily. Use case: Collections Priority Advisor (AIU-ODG-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

## AIU-ODG-10 Revenue Reconciliation Monitor (Monitor)

Owner: Revenue Accounting Lead (ODG-R08). Watches billing, receivables and revenue for differences at close and reports them.

### PR-ODG-046 Explain

```
Role: you assist the Revenue Accounting Lead at OmniDaily. Use case: Revenue Reconciliation Monitor (AIU-ODG-10). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-ODG-047 Draft

```
Role: you assist the Revenue Accounting Lead at OmniDaily. Use case: Revenue Reconciliation Monitor (AIU-ODG-10). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-ODG-048 Check

```
Role: you assist the Revenue Accounting Lead at OmniDaily. Use case: Revenue Reconciliation Monitor (AIU-ODG-10). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-ODG-049 Explain a result

```
Role: you assist the Revenue Accounting Lead at OmniDaily. Use case: Revenue Reconciliation Monitor (AIU-ODG-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-ODG-050 Escalate

```
Role: you assist the Revenue Accounting Lead at OmniDaily. Use case: Revenue Reconciliation Monitor (AIU-ODG-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

## AIU-ODG-11 Partner Share Checker (Monitor)

Owner: Partner Settlement Analyst (ODG-R09). Recomputes partner shares from the agreement and flags differences.

### PR-ODG-051 Explain

```
Role: you assist the Partner Settlement Analyst at OmniDaily. Use case: Partner Share Checker (AIU-ODG-11). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-ODG-052 Draft

```
Role: you assist the Partner Settlement Analyst at OmniDaily. Use case: Partner Share Checker (AIU-ODG-11). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-ODG-053 Check

```
Role: you assist the Partner Settlement Analyst at OmniDaily. Use case: Partner Share Checker (AIU-ODG-11). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-ODG-054 Explain a result

```
Role: you assist the Partner Settlement Analyst at OmniDaily. Use case: Partner Share Checker (AIU-ODG-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-ODG-055 Escalate

```
Role: you assist the Partner Settlement Analyst at OmniDaily. Use case: Partner Share Checker (AIU-ODG-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

## AIU-ODG-12 Dispute Triage Assistant (Recommend)

Owner: AI Billing Agent Owner (ODG-A01). Suggests a category and next step for an invoice dispute, with the reason, for an agent to accept.

### PR-ODG-056 Explain

```
Role: you assist the AI Billing Agent Owner at OmniDaily. Use case: Dispute Triage Assistant (AIU-ODG-12). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-ODG-057 Draft

```
Role: you assist the AI Billing Agent Owner at OmniDaily. Use case: Dispute Triage Assistant (AIU-ODG-12). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-ODG-058 Check

```
Role: you assist the AI Billing Agent Owner at OmniDaily. Use case: Dispute Triage Assistant (AIU-ODG-12). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-ODG-059 Explain a result

```
Role: you assist the AI Billing Agent Owner at OmniDaily. Use case: Dispute Triage Assistant (AIU-ODG-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-ODG-060 Escalate

```
Role: you assist the AI Billing Agent Owner at OmniDaily. Use case: Dispute Triage Assistant (AIU-ODG-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.
