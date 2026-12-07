# OmniConnect AI prompt library (CRM07)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OCN-01 Offer Impact Briefer (Draft)

Owner: Offer and Price Manager (OCN-R02). Drafts a short brief of how a new offer or price affects existing contracts, for the manager to check.

### PR-OCN-001 Explain

```
Role: you assist the Offer and Price Manager at OmniConnect. Use case: Offer Impact Briefer (AIU-OCN-01). Explain in plain words what this use case does for fixed broadband households, and list what it must never do.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-OCN-002 Draft

```
Role: you assist the Offer and Price Manager at OmniConnect. Use case: Offer Impact Briefer (AIU-OCN-01). Using only the approved inputs below, draft the output for enterprise connectivity and media advertisers about device and bundle promotions. Mark anything you are unsure of.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-OCN-003 Check

```
Role: you assist the Offer and Price Manager at OmniConnect. Use case: Offer Impact Briefer (AIU-OCN-01). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-OCN-004 Explain a result

```
Role: you assist the Offer and Price Manager at OmniConnect. Use case: Offer Impact Briefer (AIU-OCN-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-OCN-005 Escalate

```
Role: you assist the Offer and Price Manager at OmniConnect. Use case: Offer Impact Briefer (AIU-OCN-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

## AIU-OCN-02 Renewal Risk Monitor (Monitor)

Owner: Subscription Operations Lead (OCN-R03). Flags contracts near renewal or with a pending change that has no owner.

### PR-OCN-006 Explain

```
Role: you assist the Subscription Operations Lead at OmniConnect. Use case: Renewal Risk Monitor (AIU-OCN-02). Explain in plain words what this use case does for mobile and 5G subscribers, and list what it must never do.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-OCN-007 Draft

```
Role: you assist the Subscription Operations Lead at OmniConnect. Use case: Renewal Risk Monitor (AIU-OCN-02). Using only the approved inputs below, draft the output for fixed broadband households about retention and churn-save offers. Mark anything you are unsure of.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-OCN-008 Check

```
Role: you assist the Subscription Operations Lead at OmniConnect. Use case: Renewal Risk Monitor (AIU-OCN-02). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-OCN-009 Explain a result

```
Role: you assist the Subscription Operations Lead at OmniConnect. Use case: Renewal Risk Monitor (AIU-OCN-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-OCN-010 Escalate

```
Role: you assist the Subscription Operations Lead at OmniConnect. Use case: Renewal Risk Monitor (AIU-OCN-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

## AIU-OCN-03 Usage Anomaly Monitor (Monitor)

Owner: AI Usage Anomaly Steward (OCN-A02). Flags usage that is unusually high, low, duplicated or late for a contract.

### PR-OCN-011 Explain

```
Role: you assist the AI Usage Anomaly Steward at OmniConnect. Use case: Usage Anomaly Monitor (AIU-OCN-03). Explain in plain words what this use case does for enterprise connectivity and media advertisers, and list what it must never do.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-OCN-012 Draft

```
Role: you assist the AI Usage Anomaly Steward at OmniConnect. Use case: Usage Anomaly Monitor (AIU-OCN-03). Using only the approved inputs below, draft the output for mobile and 5G subscribers about plan upgrade offers. Mark anything you are unsure of.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-OCN-013 Check

```
Role: you assist the AI Usage Anomaly Steward at OmniConnect. Use case: Usage Anomaly Monitor (AIU-OCN-03). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-OCN-014 Explain a result

```
Role: you assist the AI Usage Anomaly Steward at OmniConnect. Use case: Usage Anomaly Monitor (AIU-OCN-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-OCN-015 Escalate

```
Role: you assist the AI Usage Anomaly Steward at OmniConnect. Use case: Usage Anomaly Monitor (AIU-OCN-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

## AIU-OCN-04 Usage Repair Advisor (Recommend)

Owner: Usage and Mediation Analyst (OCN-R04). Suggests a repair for a rejected usage record with the reason, for a person to accept.

### PR-OCN-016 Explain

```
Role: you assist the Usage and Mediation Analyst at OmniConnect. Use case: Usage Repair Advisor (AIU-OCN-04). Explain in plain words what this use case does for fixed broadband households, and list what it must never do.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-OCN-017 Draft

```
Role: you assist the Usage and Mediation Analyst at OmniConnect. Use case: Usage Repair Advisor (AIU-OCN-04). Using only the approved inputs below, draft the output for enterprise connectivity and media advertisers about device and bundle promotions. Mark anything you are unsure of.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-OCN-018 Check

```
Role: you assist the Usage and Mediation Analyst at OmniConnect. Use case: Usage Repair Advisor (AIU-OCN-04). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-OCN-019 Explain a result

```
Role: you assist the Usage and Mediation Analyst at OmniConnect. Use case: Usage Repair Advisor (AIU-OCN-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-OCN-020 Escalate

```
Role: you assist the Usage and Mediation Analyst at OmniConnect. Use case: Usage Repair Advisor (AIU-OCN-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

## AIU-OCN-05 Rating Result Checker (Monitor)

Owner: Rating and Charging Specialist (OCN-R05). Compares rated results with the price in force and reports differences.

### PR-OCN-021 Explain

```
Role: you assist the Rating and Charging Specialist at OmniConnect. Use case: Rating Result Checker (AIU-OCN-05). Explain in plain words what this use case does for mobile and 5G subscribers, and list what it must never do.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-OCN-022 Draft

```
Role: you assist the Rating and Charging Specialist at OmniConnect. Use case: Rating Result Checker (AIU-OCN-05). Using only the approved inputs below, draft the output for fixed broadband households about retention and churn-save offers. Mark anything you are unsure of.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-OCN-023 Check

```
Role: you assist the Rating and Charging Specialist at OmniConnect. Use case: Rating Result Checker (AIU-OCN-05). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-OCN-024 Explain a result

```
Role: you assist the Rating and Charging Specialist at OmniConnect. Use case: Rating Result Checker (AIU-OCN-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-OCN-025 Escalate

```
Role: you assist the Rating and Charging Specialist at OmniConnect. Use case: Rating Result Checker (AIU-OCN-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

## AIU-OCN-06 Invoice Explanation Drafter (Draft)

Owner: AI Invoice Explanation Reviewer (OCN-A03). Drafts a plain explanation of an invoice line from the charge on record for an agent to check.

### PR-OCN-026 Explain

```
Role: you assist the AI Invoice Explanation Reviewer at OmniConnect. Use case: Invoice Explanation Drafter (AIU-OCN-06). Explain in plain words what this use case does for enterprise connectivity and media advertisers, and list what it must never do.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-OCN-027 Draft

```
Role: you assist the AI Invoice Explanation Reviewer at OmniConnect. Use case: Invoice Explanation Drafter (AIU-OCN-06). Using only the approved inputs below, draft the output for mobile and 5G subscribers about plan upgrade offers. Mark anything you are unsure of.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-OCN-028 Check

```
Role: you assist the AI Invoice Explanation Reviewer at OmniConnect. Use case: Invoice Explanation Drafter (AIU-OCN-06). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-OCN-029 Explain a result

```
Role: you assist the AI Invoice Explanation Reviewer at OmniConnect. Use case: Invoice Explanation Drafter (AIU-OCN-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-OCN-030 Escalate

```
Role: you assist the AI Invoice Explanation Reviewer at OmniConnect. Use case: Invoice Explanation Drafter (AIU-OCN-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

## AIU-OCN-07 Held Invoice Triage Assistant (Recommend)

Owner: Billing and Invoicing Lead (OCN-R06). Suggests an owner and a fix for each held invoice, with the reason, for a person to accept.

### PR-OCN-031 Explain

```
Role: you assist the Billing and Invoicing Lead at OmniConnect. Use case: Held Invoice Triage Assistant (AIU-OCN-07). Explain in plain words what this use case does for fixed broadband households, and list what it must never do.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-OCN-032 Draft

```
Role: you assist the Billing and Invoicing Lead at OmniConnect. Use case: Held Invoice Triage Assistant (AIU-OCN-07). Using only the approved inputs below, draft the output for enterprise connectivity and media advertisers about device and bundle promotions. Mark anything you are unsure of.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-OCN-033 Check

```
Role: you assist the Billing and Invoicing Lead at OmniConnect. Use case: Held Invoice Triage Assistant (AIU-OCN-07). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-OCN-034 Explain a result

```
Role: you assist the Billing and Invoicing Lead at OmniConnect. Use case: Held Invoice Triage Assistant (AIU-OCN-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-OCN-035 Escalate

```
Role: you assist the Billing and Invoicing Lead at OmniConnect. Use case: Held Invoice Triage Assistant (AIU-OCN-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

## AIU-OCN-08 Unmatched Payment Matcher (Recommend)

Owner: Receivables and Collections Manager (OCN-R07). Proposes the open items an unmatched payment may belong to, with a confidence note.

### PR-OCN-036 Explain

```
Role: you assist the Receivables and Collections Manager at OmniConnect. Use case: Unmatched Payment Matcher (AIU-OCN-08). Explain in plain words what this use case does for mobile and 5G subscribers, and list what it must never do.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-OCN-037 Draft

```
Role: you assist the Receivables and Collections Manager at OmniConnect. Use case: Unmatched Payment Matcher (AIU-OCN-08). Using only the approved inputs below, draft the output for fixed broadband households about retention and churn-save offers. Mark anything you are unsure of.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-OCN-038 Check

```
Role: you assist the Receivables and Collections Manager at OmniConnect. Use case: Unmatched Payment Matcher (AIU-OCN-08). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-OCN-039 Explain a result

```
Role: you assist the Receivables and Collections Manager at OmniConnect. Use case: Unmatched Payment Matcher (AIU-OCN-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-OCN-040 Escalate

```
Role: you assist the Receivables and Collections Manager at OmniConnect. Use case: Unmatched Payment Matcher (AIU-OCN-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

## AIU-OCN-09 Collections Priority Advisor (Recommend)

Owner: AI Collections Prioritisation Owner (OCN-A04). Suggests which overdue accounts to contact first, with the reason, within the dunning rules.

### PR-OCN-041 Explain

```
Role: you assist the AI Collections Prioritisation Owner at OmniConnect. Use case: Collections Priority Advisor (AIU-OCN-09). Explain in plain words what this use case does for enterprise connectivity and media advertisers, and list what it must never do.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-OCN-042 Draft

```
Role: you assist the AI Collections Prioritisation Owner at OmniConnect. Use case: Collections Priority Advisor (AIU-OCN-09). Using only the approved inputs below, draft the output for mobile and 5G subscribers about plan upgrade offers. Mark anything you are unsure of.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-OCN-043 Check

```
Role: you assist the AI Collections Prioritisation Owner at OmniConnect. Use case: Collections Priority Advisor (AIU-OCN-09). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-OCN-044 Explain a result

```
Role: you assist the AI Collections Prioritisation Owner at OmniConnect. Use case: Collections Priority Advisor (AIU-OCN-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-OCN-045 Escalate

```
Role: you assist the AI Collections Prioritisation Owner at OmniConnect. Use case: Collections Priority Advisor (AIU-OCN-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

## AIU-OCN-10 Revenue Reconciliation Monitor (Monitor)

Owner: Revenue Accounting Lead (OCN-R08). Watches billing, receivables and revenue for differences at close and reports them.

### PR-OCN-046 Explain

```
Role: you assist the Revenue Accounting Lead at OmniConnect. Use case: Revenue Reconciliation Monitor (AIU-OCN-10). Explain in plain words what this use case does for fixed broadband households, and list what it must never do.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-OCN-047 Draft

```
Role: you assist the Revenue Accounting Lead at OmniConnect. Use case: Revenue Reconciliation Monitor (AIU-OCN-10). Using only the approved inputs below, draft the output for enterprise connectivity and media advertisers about device and bundle promotions. Mark anything you are unsure of.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-OCN-048 Check

```
Role: you assist the Revenue Accounting Lead at OmniConnect. Use case: Revenue Reconciliation Monitor (AIU-OCN-10). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-OCN-049 Explain a result

```
Role: you assist the Revenue Accounting Lead at OmniConnect. Use case: Revenue Reconciliation Monitor (AIU-OCN-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-OCN-050 Escalate

```
Role: you assist the Revenue Accounting Lead at OmniConnect. Use case: Revenue Reconciliation Monitor (AIU-OCN-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

## AIU-OCN-11 Partner Share Checker (Monitor)

Owner: Partner Settlement Analyst (OCN-R09). Recomputes partner shares from the agreement and flags differences.

### PR-OCN-051 Explain

```
Role: you assist the Partner Settlement Analyst at OmniConnect. Use case: Partner Share Checker (AIU-OCN-11). Explain in plain words what this use case does for mobile and 5G subscribers, and list what it must never do.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-OCN-052 Draft

```
Role: you assist the Partner Settlement Analyst at OmniConnect. Use case: Partner Share Checker (AIU-OCN-11). Using only the approved inputs below, draft the output for fixed broadband households about retention and churn-save offers. Mark anything you are unsure of.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-OCN-053 Check

```
Role: you assist the Partner Settlement Analyst at OmniConnect. Use case: Partner Share Checker (AIU-OCN-11). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-OCN-054 Explain a result

```
Role: you assist the Partner Settlement Analyst at OmniConnect. Use case: Partner Share Checker (AIU-OCN-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-OCN-055 Escalate

```
Role: you assist the Partner Settlement Analyst at OmniConnect. Use case: Partner Share Checker (AIU-OCN-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

## AIU-OCN-12 Dispute Triage Assistant (Recommend)

Owner: AI Billing Agent Owner (OCN-A01). Suggests a category and next step for an invoice dispute, with the reason, for an agent to accept.

### PR-OCN-056 Explain

```
Role: you assist the AI Billing Agent Owner at OmniConnect. Use case: Dispute Triage Assistant (AIU-OCN-12). Explain in plain words what this use case does for enterprise connectivity and media advertisers, and list what it must never do.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-OCN-057 Draft

```
Role: you assist the AI Billing Agent Owner at OmniConnect. Use case: Dispute Triage Assistant (AIU-OCN-12). Using only the approved inputs below, draft the output for mobile and 5G subscribers about plan upgrade offers. Mark anything you are unsure of.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-OCN-058 Check

```
Role: you assist the AI Billing Agent Owner at OmniConnect. Use case: Dispute Triage Assistant (AIU-OCN-12). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-OCN-059 Explain a result

```
Role: you assist the AI Billing Agent Owner at OmniConnect. Use case: Dispute Triage Assistant (AIU-OCN-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-OCN-060 Escalate

```
Role: you assist the AI Billing Agent Owner at OmniConnect. Use case: Dispute Triage Assistant (AIU-OCN-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.
