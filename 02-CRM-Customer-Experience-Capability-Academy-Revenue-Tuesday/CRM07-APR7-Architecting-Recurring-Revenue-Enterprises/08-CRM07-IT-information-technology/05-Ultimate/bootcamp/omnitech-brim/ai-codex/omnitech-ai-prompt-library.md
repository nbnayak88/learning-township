# OmniTech AI prompt library (CRM07)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OTS-01 Offer Impact Briefer (Draft)

Owner: Offer and Price Manager (OTS-R02). Drafts a short brief of how a new offer or price affects existing contracts, for the manager to check.

### PR-OTS-001 Explain

```
Role: you assist the Offer and Price Manager at OmniTech. Use case: Offer Impact Briefer (AIU-OTS-01). Explain in plain words what this use case does for enterprise IT buyers and renewal contacts, and list what it must never do.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-OTS-002 Draft

```
Role: you assist the Offer and Price Manager at OmniTech. Use case: Offer Impact Briefer (AIU-OTS-01). Using only the approved inputs below, draft the output for reseller and partner contacts about product release and security notices. Mark anything you are unsure of.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-OTS-003 Check

```
Role: you assist the Offer and Price Manager at OmniTech. Use case: Offer Impact Briefer (AIU-OTS-01). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-OTS-004 Explain a result

```
Role: you assist the Offer and Price Manager at OmniTech. Use case: Offer Impact Briefer (AIU-OTS-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-OTS-005 Escalate

```
Role: you assist the Offer and Price Manager at OmniTech. Use case: Offer Impact Briefer (AIU-OTS-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

## AIU-OTS-02 Renewal Risk Monitor (Monitor)

Owner: Subscription Operations Lead (OTS-R03). Flags contracts near renewal or with a pending change that has no owner.

### PR-OTS-006 Explain

```
Role: you assist the Subscription Operations Lead at OmniTech. Use case: Renewal Risk Monitor (AIU-OTS-02). Explain in plain words what this use case does for developer and trial users, and list what it must never do.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-OTS-007 Draft

```
Role: you assist the Subscription Operations Lead at OmniTech. Use case: Renewal Risk Monitor (AIU-OTS-02). Using only the approved inputs below, draft the output for enterprise IT buyers and renewal contacts about renewal and expansion offers. Mark anything you are unsure of.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-OTS-008 Check

```
Role: you assist the Subscription Operations Lead at OmniTech. Use case: Renewal Risk Monitor (AIU-OTS-02). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-OTS-009 Explain a result

```
Role: you assist the Subscription Operations Lead at OmniTech. Use case: Renewal Risk Monitor (AIU-OTS-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-OTS-010 Escalate

```
Role: you assist the Subscription Operations Lead at OmniTech. Use case: Renewal Risk Monitor (AIU-OTS-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

## AIU-OTS-03 Usage Anomaly Monitor (Monitor)

Owner: AI Usage Anomaly Steward (OTS-A02). Flags usage that is unusually high, low, duplicated or late for a contract.

### PR-OTS-011 Explain

```
Role: you assist the AI Usage Anomaly Steward at OmniTech. Use case: Usage Anomaly Monitor (AIU-OTS-03). Explain in plain words what this use case does for reseller and partner contacts, and list what it must never do.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-OTS-012 Draft

```
Role: you assist the AI Usage Anomaly Steward at OmniTech. Use case: Usage Anomaly Monitor (AIU-OTS-03). Using only the approved inputs below, draft the output for developer and trial users about trial-to-paid conversion. Mark anything you are unsure of.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-OTS-013 Check

```
Role: you assist the AI Usage Anomaly Steward at OmniTech. Use case: Usage Anomaly Monitor (AIU-OTS-03). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-OTS-014 Explain a result

```
Role: you assist the AI Usage Anomaly Steward at OmniTech. Use case: Usage Anomaly Monitor (AIU-OTS-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-OTS-015 Escalate

```
Role: you assist the AI Usage Anomaly Steward at OmniTech. Use case: Usage Anomaly Monitor (AIU-OTS-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

## AIU-OTS-04 Usage Repair Advisor (Recommend)

Owner: Usage and Mediation Analyst (OTS-R04). Suggests a repair for a rejected usage record with the reason, for a person to accept.

### PR-OTS-016 Explain

```
Role: you assist the Usage and Mediation Analyst at OmniTech. Use case: Usage Repair Advisor (AIU-OTS-04). Explain in plain words what this use case does for enterprise IT buyers and renewal contacts, and list what it must never do.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-OTS-017 Draft

```
Role: you assist the Usage and Mediation Analyst at OmniTech. Use case: Usage Repair Advisor (AIU-OTS-04). Using only the approved inputs below, draft the output for reseller and partner contacts about product release and security notices. Mark anything you are unsure of.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-OTS-018 Check

```
Role: you assist the Usage and Mediation Analyst at OmniTech. Use case: Usage Repair Advisor (AIU-OTS-04). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-OTS-019 Explain a result

```
Role: you assist the Usage and Mediation Analyst at OmniTech. Use case: Usage Repair Advisor (AIU-OTS-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-OTS-020 Escalate

```
Role: you assist the Usage and Mediation Analyst at OmniTech. Use case: Usage Repair Advisor (AIU-OTS-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

## AIU-OTS-05 Rating Result Checker (Monitor)

Owner: Rating and Charging Specialist (OTS-R05). Compares rated results with the price in force and reports differences.

### PR-OTS-021 Explain

```
Role: you assist the Rating and Charging Specialist at OmniTech. Use case: Rating Result Checker (AIU-OTS-05). Explain in plain words what this use case does for developer and trial users, and list what it must never do.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-OTS-022 Draft

```
Role: you assist the Rating and Charging Specialist at OmniTech. Use case: Rating Result Checker (AIU-OTS-05). Using only the approved inputs below, draft the output for enterprise IT buyers and renewal contacts about renewal and expansion offers. Mark anything you are unsure of.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-OTS-023 Check

```
Role: you assist the Rating and Charging Specialist at OmniTech. Use case: Rating Result Checker (AIU-OTS-05). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-OTS-024 Explain a result

```
Role: you assist the Rating and Charging Specialist at OmniTech. Use case: Rating Result Checker (AIU-OTS-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-OTS-025 Escalate

```
Role: you assist the Rating and Charging Specialist at OmniTech. Use case: Rating Result Checker (AIU-OTS-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

## AIU-OTS-06 Invoice Explanation Drafter (Draft)

Owner: AI Invoice Explanation Reviewer (OTS-A03). Drafts a plain explanation of an invoice line from the charge on record for an agent to check.

### PR-OTS-026 Explain

```
Role: you assist the AI Invoice Explanation Reviewer at OmniTech. Use case: Invoice Explanation Drafter (AIU-OTS-06). Explain in plain words what this use case does for reseller and partner contacts, and list what it must never do.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-OTS-027 Draft

```
Role: you assist the AI Invoice Explanation Reviewer at OmniTech. Use case: Invoice Explanation Drafter (AIU-OTS-06). Using only the approved inputs below, draft the output for developer and trial users about trial-to-paid conversion. Mark anything you are unsure of.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-OTS-028 Check

```
Role: you assist the AI Invoice Explanation Reviewer at OmniTech. Use case: Invoice Explanation Drafter (AIU-OTS-06). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-OTS-029 Explain a result

```
Role: you assist the AI Invoice Explanation Reviewer at OmniTech. Use case: Invoice Explanation Drafter (AIU-OTS-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-OTS-030 Escalate

```
Role: you assist the AI Invoice Explanation Reviewer at OmniTech. Use case: Invoice Explanation Drafter (AIU-OTS-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

## AIU-OTS-07 Held Invoice Triage Assistant (Recommend)

Owner: Billing and Invoicing Lead (OTS-R06). Suggests an owner and a fix for each held invoice, with the reason, for a person to accept.

### PR-OTS-031 Explain

```
Role: you assist the Billing and Invoicing Lead at OmniTech. Use case: Held Invoice Triage Assistant (AIU-OTS-07). Explain in plain words what this use case does for enterprise IT buyers and renewal contacts, and list what it must never do.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-OTS-032 Draft

```
Role: you assist the Billing and Invoicing Lead at OmniTech. Use case: Held Invoice Triage Assistant (AIU-OTS-07). Using only the approved inputs below, draft the output for reseller and partner contacts about product release and security notices. Mark anything you are unsure of.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-OTS-033 Check

```
Role: you assist the Billing and Invoicing Lead at OmniTech. Use case: Held Invoice Triage Assistant (AIU-OTS-07). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-OTS-034 Explain a result

```
Role: you assist the Billing and Invoicing Lead at OmniTech. Use case: Held Invoice Triage Assistant (AIU-OTS-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-OTS-035 Escalate

```
Role: you assist the Billing and Invoicing Lead at OmniTech. Use case: Held Invoice Triage Assistant (AIU-OTS-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

## AIU-OTS-08 Unmatched Payment Matcher (Recommend)

Owner: Receivables and Collections Manager (OTS-R07). Proposes the open items an unmatched payment may belong to, with a confidence note.

### PR-OTS-036 Explain

```
Role: you assist the Receivables and Collections Manager at OmniTech. Use case: Unmatched Payment Matcher (AIU-OTS-08). Explain in plain words what this use case does for developer and trial users, and list what it must never do.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-OTS-037 Draft

```
Role: you assist the Receivables and Collections Manager at OmniTech. Use case: Unmatched Payment Matcher (AIU-OTS-08). Using only the approved inputs below, draft the output for enterprise IT buyers and renewal contacts about renewal and expansion offers. Mark anything you are unsure of.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-OTS-038 Check

```
Role: you assist the Receivables and Collections Manager at OmniTech. Use case: Unmatched Payment Matcher (AIU-OTS-08). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-OTS-039 Explain a result

```
Role: you assist the Receivables and Collections Manager at OmniTech. Use case: Unmatched Payment Matcher (AIU-OTS-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-OTS-040 Escalate

```
Role: you assist the Receivables and Collections Manager at OmniTech. Use case: Unmatched Payment Matcher (AIU-OTS-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

## AIU-OTS-09 Collections Priority Advisor (Recommend)

Owner: AI Collections Prioritisation Owner (OTS-A04). Suggests which overdue accounts to contact first, with the reason, within the dunning rules.

### PR-OTS-041 Explain

```
Role: you assist the AI Collections Prioritisation Owner at OmniTech. Use case: Collections Priority Advisor (AIU-OTS-09). Explain in plain words what this use case does for reseller and partner contacts, and list what it must never do.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-OTS-042 Draft

```
Role: you assist the AI Collections Prioritisation Owner at OmniTech. Use case: Collections Priority Advisor (AIU-OTS-09). Using only the approved inputs below, draft the output for developer and trial users about trial-to-paid conversion. Mark anything you are unsure of.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-OTS-043 Check

```
Role: you assist the AI Collections Prioritisation Owner at OmniTech. Use case: Collections Priority Advisor (AIU-OTS-09). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-OTS-044 Explain a result

```
Role: you assist the AI Collections Prioritisation Owner at OmniTech. Use case: Collections Priority Advisor (AIU-OTS-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-OTS-045 Escalate

```
Role: you assist the AI Collections Prioritisation Owner at OmniTech. Use case: Collections Priority Advisor (AIU-OTS-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

## AIU-OTS-10 Revenue Reconciliation Monitor (Monitor)

Owner: Revenue Accounting Lead (OTS-R08). Watches billing, receivables and revenue for differences at close and reports them.

### PR-OTS-046 Explain

```
Role: you assist the Revenue Accounting Lead at OmniTech. Use case: Revenue Reconciliation Monitor (AIU-OTS-10). Explain in plain words what this use case does for enterprise IT buyers and renewal contacts, and list what it must never do.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-OTS-047 Draft

```
Role: you assist the Revenue Accounting Lead at OmniTech. Use case: Revenue Reconciliation Monitor (AIU-OTS-10). Using only the approved inputs below, draft the output for reseller and partner contacts about product release and security notices. Mark anything you are unsure of.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-OTS-048 Check

```
Role: you assist the Revenue Accounting Lead at OmniTech. Use case: Revenue Reconciliation Monitor (AIU-OTS-10). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-OTS-049 Explain a result

```
Role: you assist the Revenue Accounting Lead at OmniTech. Use case: Revenue Reconciliation Monitor (AIU-OTS-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-OTS-050 Escalate

```
Role: you assist the Revenue Accounting Lead at OmniTech. Use case: Revenue Reconciliation Monitor (AIU-OTS-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

## AIU-OTS-11 Partner Share Checker (Monitor)

Owner: Partner Settlement Analyst (OTS-R09). Recomputes partner shares from the agreement and flags differences.

### PR-OTS-051 Explain

```
Role: you assist the Partner Settlement Analyst at OmniTech. Use case: Partner Share Checker (AIU-OTS-11). Explain in plain words what this use case does for developer and trial users, and list what it must never do.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-OTS-052 Draft

```
Role: you assist the Partner Settlement Analyst at OmniTech. Use case: Partner Share Checker (AIU-OTS-11). Using only the approved inputs below, draft the output for enterprise IT buyers and renewal contacts about renewal and expansion offers. Mark anything you are unsure of.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-OTS-053 Check

```
Role: you assist the Partner Settlement Analyst at OmniTech. Use case: Partner Share Checker (AIU-OTS-11). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-OTS-054 Explain a result

```
Role: you assist the Partner Settlement Analyst at OmniTech. Use case: Partner Share Checker (AIU-OTS-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-OTS-055 Escalate

```
Role: you assist the Partner Settlement Analyst at OmniTech. Use case: Partner Share Checker (AIU-OTS-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

## AIU-OTS-12 Dispute Triage Assistant (Recommend)

Owner: AI Billing Agent Owner (OTS-A01). Suggests a category and next step for an invoice dispute, with the reason, for an agent to accept.

### PR-OTS-056 Explain

```
Role: you assist the AI Billing Agent Owner at OmniTech. Use case: Dispute Triage Assistant (AIU-OTS-12). Explain in plain words what this use case does for reseller and partner contacts, and list what it must never do.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-OTS-057 Draft

```
Role: you assist the AI Billing Agent Owner at OmniTech. Use case: Dispute Triage Assistant (AIU-OTS-12). Using only the approved inputs below, draft the output for developer and trial users about trial-to-paid conversion. Mark anything you are unsure of.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-OTS-058 Check

```
Role: you assist the AI Billing Agent Owner at OmniTech. Use case: Dispute Triage Assistant (AIU-OTS-12). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-OTS-059 Explain a result

```
Role: you assist the AI Billing Agent Owner at OmniTech. Use case: Dispute Triage Assistant (AIU-OTS-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-OTS-060 Escalate

```
Role: you assist the AI Billing Agent Owner at OmniTech. Use case: Dispute Triage Assistant (AIU-OTS-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.
