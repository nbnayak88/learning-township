# OmniForge AI prompt library (CRM07)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OMF-01 Offer Impact Briefer (Draft)

Owner: Offer and Price Manager (OMF-R02). Drafts a short brief of how a new offer or price affects existing contracts, for the manager to check.

### PR-OMF-001 Explain

```
Role: you assist the Offer and Price Manager at OmniForge. Use case: Offer Impact Briefer (AIU-OMF-01). Explain in plain words what this use case does for specialty chemicals and packaging converters, and list what it must never do.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-OMF-002 Draft

```
Role: you assist the Offer and Price Manager at OmniForge. Use case: Offer Impact Briefer (AIU-OMF-01). Using only the approved inputs below, draft the output for mining and minerals trade accounts about technical-support service plans. Mark anything you are unsure of.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-OMF-003 Check

```
Role: you assist the Offer and Price Manager at OmniForge. Use case: Offer Impact Briefer (AIU-OMF-01). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-OMF-004 Explain a result

```
Role: you assist the Offer and Price Manager at OmniForge. Use case: Offer Impact Briefer (AIU-OMF-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-OMF-005 Escalate

```
Role: you assist the Offer and Price Manager at OmniForge. Use case: Offer Impact Briefer (AIU-OMF-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

## AIU-OMF-02 Renewal Risk Monitor (Monitor)

Owner: Subscription Operations Lead (OMF-R03). Flags contracts near renewal or with a pending change that has no owner.

### PR-OMF-006 Explain

```
Role: you assist the Subscription Operations Lead at OmniForge. Use case: Renewal Risk Monitor (AIU-OMF-02). Explain in plain words what this use case does for construction contractors and ready-mix buyers, and list what it must never do.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-OMF-007 Draft

```
Role: you assist the Subscription Operations Lead at OmniForge. Use case: Renewal Risk Monitor (AIU-OMF-02). Using only the approved inputs below, draft the output for specialty chemicals and packaging converters about specialty compound sample requests. Mark anything you are unsure of.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-OMF-008 Check

```
Role: you assist the Subscription Operations Lead at OmniForge. Use case: Renewal Risk Monitor (AIU-OMF-02). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-OMF-009 Explain a result

```
Role: you assist the Subscription Operations Lead at OmniForge. Use case: Renewal Risk Monitor (AIU-OMF-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-OMF-010 Escalate

```
Role: you assist the Subscription Operations Lead at OmniForge. Use case: Renewal Risk Monitor (AIU-OMF-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

## AIU-OMF-03 Usage Anomaly Monitor (Monitor)

Owner: AI Usage Anomaly Steward (OMF-A02). Flags usage that is unusually high, low, duplicated or late for a contract.

### PR-OMF-011 Explain

```
Role: you assist the AI Usage Anomaly Steward at OmniForge. Use case: Usage Anomaly Monitor (AIU-OMF-03). Explain in plain words what this use case does for mining and minerals trade accounts, and list what it must never do.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-OMF-012 Draft

```
Role: you assist the AI Usage Anomaly Steward at OmniForge. Use case: Usage Anomaly Monitor (AIU-OMF-03). Using only the approved inputs below, draft the output for construction contractors and ready-mix buyers about certified low-carbon cement lines. Mark anything you are unsure of.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-OMF-013 Check

```
Role: you assist the AI Usage Anomaly Steward at OmniForge. Use case: Usage Anomaly Monitor (AIU-OMF-03). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-OMF-014 Explain a result

```
Role: you assist the AI Usage Anomaly Steward at OmniForge. Use case: Usage Anomaly Monitor (AIU-OMF-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-OMF-015 Escalate

```
Role: you assist the AI Usage Anomaly Steward at OmniForge. Use case: Usage Anomaly Monitor (AIU-OMF-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

## AIU-OMF-04 Usage Repair Advisor (Recommend)

Owner: Usage and Mediation Analyst (OMF-R04). Suggests a repair for a rejected usage record with the reason, for a person to accept.

### PR-OMF-016 Explain

```
Role: you assist the Usage and Mediation Analyst at OmniForge. Use case: Usage Repair Advisor (AIU-OMF-04). Explain in plain words what this use case does for specialty chemicals and packaging converters, and list what it must never do.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-OMF-017 Draft

```
Role: you assist the Usage and Mediation Analyst at OmniForge. Use case: Usage Repair Advisor (AIU-OMF-04). Using only the approved inputs below, draft the output for mining and minerals trade accounts about technical-support service plans. Mark anything you are unsure of.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-OMF-018 Check

```
Role: you assist the Usage and Mediation Analyst at OmniForge. Use case: Usage Repair Advisor (AIU-OMF-04). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-OMF-019 Explain a result

```
Role: you assist the Usage and Mediation Analyst at OmniForge. Use case: Usage Repair Advisor (AIU-OMF-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-OMF-020 Escalate

```
Role: you assist the Usage and Mediation Analyst at OmniForge. Use case: Usage Repair Advisor (AIU-OMF-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

## AIU-OMF-05 Rating Result Checker (Monitor)

Owner: Rating and Charging Specialist (OMF-R05). Compares rated results with the price in force and reports differences.

### PR-OMF-021 Explain

```
Role: you assist the Rating and Charging Specialist at OmniForge. Use case: Rating Result Checker (AIU-OMF-05). Explain in plain words what this use case does for construction contractors and ready-mix buyers, and list what it must never do.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-OMF-022 Draft

```
Role: you assist the Rating and Charging Specialist at OmniForge. Use case: Rating Result Checker (AIU-OMF-05). Using only the approved inputs below, draft the output for specialty chemicals and packaging converters about specialty compound sample requests. Mark anything you are unsure of.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-OMF-023 Check

```
Role: you assist the Rating and Charging Specialist at OmniForge. Use case: Rating Result Checker (AIU-OMF-05). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-OMF-024 Explain a result

```
Role: you assist the Rating and Charging Specialist at OmniForge. Use case: Rating Result Checker (AIU-OMF-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-OMF-025 Escalate

```
Role: you assist the Rating and Charging Specialist at OmniForge. Use case: Rating Result Checker (AIU-OMF-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

## AIU-OMF-06 Invoice Explanation Drafter (Draft)

Owner: AI Invoice Explanation Reviewer (OMF-A03). Drafts a plain explanation of an invoice line from the charge on record for an agent to check.

### PR-OMF-026 Explain

```
Role: you assist the AI Invoice Explanation Reviewer at OmniForge. Use case: Invoice Explanation Drafter (AIU-OMF-06). Explain in plain words what this use case does for mining and minerals trade accounts, and list what it must never do.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-OMF-027 Draft

```
Role: you assist the AI Invoice Explanation Reviewer at OmniForge. Use case: Invoice Explanation Drafter (AIU-OMF-06). Using only the approved inputs below, draft the output for construction contractors and ready-mix buyers about certified low-carbon cement lines. Mark anything you are unsure of.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-OMF-028 Check

```
Role: you assist the AI Invoice Explanation Reviewer at OmniForge. Use case: Invoice Explanation Drafter (AIU-OMF-06). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-OMF-029 Explain a result

```
Role: you assist the AI Invoice Explanation Reviewer at OmniForge. Use case: Invoice Explanation Drafter (AIU-OMF-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-OMF-030 Escalate

```
Role: you assist the AI Invoice Explanation Reviewer at OmniForge. Use case: Invoice Explanation Drafter (AIU-OMF-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

## AIU-OMF-07 Held Invoice Triage Assistant (Recommend)

Owner: Billing and Invoicing Lead (OMF-R06). Suggests an owner and a fix for each held invoice, with the reason, for a person to accept.

### PR-OMF-031 Explain

```
Role: you assist the Billing and Invoicing Lead at OmniForge. Use case: Held Invoice Triage Assistant (AIU-OMF-07). Explain in plain words what this use case does for specialty chemicals and packaging converters, and list what it must never do.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-OMF-032 Draft

```
Role: you assist the Billing and Invoicing Lead at OmniForge. Use case: Held Invoice Triage Assistant (AIU-OMF-07). Using only the approved inputs below, draft the output for mining and minerals trade accounts about technical-support service plans. Mark anything you are unsure of.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-OMF-033 Check

```
Role: you assist the Billing and Invoicing Lead at OmniForge. Use case: Held Invoice Triage Assistant (AIU-OMF-07). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-OMF-034 Explain a result

```
Role: you assist the Billing and Invoicing Lead at OmniForge. Use case: Held Invoice Triage Assistant (AIU-OMF-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-OMF-035 Escalate

```
Role: you assist the Billing and Invoicing Lead at OmniForge. Use case: Held Invoice Triage Assistant (AIU-OMF-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

## AIU-OMF-08 Unmatched Payment Matcher (Recommend)

Owner: Receivables and Collections Manager (OMF-R07). Proposes the open items an unmatched payment may belong to, with a confidence note.

### PR-OMF-036 Explain

```
Role: you assist the Receivables and Collections Manager at OmniForge. Use case: Unmatched Payment Matcher (AIU-OMF-08). Explain in plain words what this use case does for construction contractors and ready-mix buyers, and list what it must never do.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-OMF-037 Draft

```
Role: you assist the Receivables and Collections Manager at OmniForge. Use case: Unmatched Payment Matcher (AIU-OMF-08). Using only the approved inputs below, draft the output for specialty chemicals and packaging converters about specialty compound sample requests. Mark anything you are unsure of.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-OMF-038 Check

```
Role: you assist the Receivables and Collections Manager at OmniForge. Use case: Unmatched Payment Matcher (AIU-OMF-08). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-OMF-039 Explain a result

```
Role: you assist the Receivables and Collections Manager at OmniForge. Use case: Unmatched Payment Matcher (AIU-OMF-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-OMF-040 Escalate

```
Role: you assist the Receivables and Collections Manager at OmniForge. Use case: Unmatched Payment Matcher (AIU-OMF-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

## AIU-OMF-09 Collections Priority Advisor (Recommend)

Owner: AI Collections Prioritisation Owner (OMF-A04). Suggests which overdue accounts to contact first, with the reason, within the dunning rules.

### PR-OMF-041 Explain

```
Role: you assist the AI Collections Prioritisation Owner at OmniForge. Use case: Collections Priority Advisor (AIU-OMF-09). Explain in plain words what this use case does for mining and minerals trade accounts, and list what it must never do.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-OMF-042 Draft

```
Role: you assist the AI Collections Prioritisation Owner at OmniForge. Use case: Collections Priority Advisor (AIU-OMF-09). Using only the approved inputs below, draft the output for construction contractors and ready-mix buyers about certified low-carbon cement lines. Mark anything you are unsure of.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-OMF-043 Check

```
Role: you assist the AI Collections Prioritisation Owner at OmniForge. Use case: Collections Priority Advisor (AIU-OMF-09). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-OMF-044 Explain a result

```
Role: you assist the AI Collections Prioritisation Owner at OmniForge. Use case: Collections Priority Advisor (AIU-OMF-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-OMF-045 Escalate

```
Role: you assist the AI Collections Prioritisation Owner at OmniForge. Use case: Collections Priority Advisor (AIU-OMF-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

## AIU-OMF-10 Revenue Reconciliation Monitor (Monitor)

Owner: Revenue Accounting Lead (OMF-R08). Watches billing, receivables and revenue for differences at close and reports them.

### PR-OMF-046 Explain

```
Role: you assist the Revenue Accounting Lead at OmniForge. Use case: Revenue Reconciliation Monitor (AIU-OMF-10). Explain in plain words what this use case does for specialty chemicals and packaging converters, and list what it must never do.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-OMF-047 Draft

```
Role: you assist the Revenue Accounting Lead at OmniForge. Use case: Revenue Reconciliation Monitor (AIU-OMF-10). Using only the approved inputs below, draft the output for mining and minerals trade accounts about technical-support service plans. Mark anything you are unsure of.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-OMF-048 Check

```
Role: you assist the Revenue Accounting Lead at OmniForge. Use case: Revenue Reconciliation Monitor (AIU-OMF-10). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-OMF-049 Explain a result

```
Role: you assist the Revenue Accounting Lead at OmniForge. Use case: Revenue Reconciliation Monitor (AIU-OMF-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-OMF-050 Escalate

```
Role: you assist the Revenue Accounting Lead at OmniForge. Use case: Revenue Reconciliation Monitor (AIU-OMF-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

## AIU-OMF-11 Partner Share Checker (Monitor)

Owner: Partner Settlement Analyst (OMF-R09). Recomputes partner shares from the agreement and flags differences.

### PR-OMF-051 Explain

```
Role: you assist the Partner Settlement Analyst at OmniForge. Use case: Partner Share Checker (AIU-OMF-11). Explain in plain words what this use case does for construction contractors and ready-mix buyers, and list what it must never do.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-OMF-052 Draft

```
Role: you assist the Partner Settlement Analyst at OmniForge. Use case: Partner Share Checker (AIU-OMF-11). Using only the approved inputs below, draft the output for specialty chemicals and packaging converters about specialty compound sample requests. Mark anything you are unsure of.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-OMF-053 Check

```
Role: you assist the Partner Settlement Analyst at OmniForge. Use case: Partner Share Checker (AIU-OMF-11). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-OMF-054 Explain a result

```
Role: you assist the Partner Settlement Analyst at OmniForge. Use case: Partner Share Checker (AIU-OMF-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-OMF-055 Escalate

```
Role: you assist the Partner Settlement Analyst at OmniForge. Use case: Partner Share Checker (AIU-OMF-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

## AIU-OMF-12 Dispute Triage Assistant (Recommend)

Owner: AI Billing Agent Owner (OMF-A01). Suggests a category and next step for an invoice dispute, with the reason, for an agent to accept.

### PR-OMF-056 Explain

```
Role: you assist the AI Billing Agent Owner at OmniForge. Use case: Dispute Triage Assistant (AIU-OMF-12). Explain in plain words what this use case does for mining and minerals trade accounts, and list what it must never do.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-OMF-057 Draft

```
Role: you assist the AI Billing Agent Owner at OmniForge. Use case: Dispute Triage Assistant (AIU-OMF-12). Using only the approved inputs below, draft the output for construction contractors and ready-mix buyers about certified low-carbon cement lines. Mark anything you are unsure of.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-OMF-058 Check

```
Role: you assist the AI Billing Agent Owner at OmniForge. Use case: Dispute Triage Assistant (AIU-OMF-12). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-OMF-059 Explain a result

```
Role: you assist the AI Billing Agent Owner at OmniForge. Use case: Dispute Triage Assistant (AIU-OMF-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-OMF-060 Escalate

```
Role: you assist the AI Billing Agent Owner at OmniForge. Use case: Dispute Triage Assistant (AIU-OMF-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.
