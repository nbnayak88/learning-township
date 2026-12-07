# OmniSpace AI prompt library (CRM07)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OSP-01 Offer Impact Briefer (Draft)

Owner: Offer and Price Manager (OSP-R02). Drafts a short brief of how a new offer or price affects existing contracts, for the manager to check.

### PR-OSP-001 Explain

```
Role: you assist the Offer and Price Manager at OmniSpace. Use case: Offer Impact Briefer (AIU-OSP-01). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-OSP-002 Draft

```
Role: you assist the Offer and Price Manager at OmniSpace. Use case: Offer Impact Briefer (AIU-OSP-01). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-OSP-003 Check

```
Role: you assist the Offer and Price Manager at OmniSpace. Use case: Offer Impact Briefer (AIU-OSP-01). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-OSP-004 Explain a result

```
Role: you assist the Offer and Price Manager at OmniSpace. Use case: Offer Impact Briefer (AIU-OSP-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

### PR-OSP-005 Escalate

```
Role: you assist the Offer and Price Manager at OmniSpace. Use case: Offer Impact Briefer (AIU-OSP-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or change an offer. Uses supplied records only; marks anything unsure.

Human check: Offer and Price Manager reviews the output before any use.

## AIU-OSP-02 Renewal Risk Monitor (Monitor)

Owner: Subscription Operations Lead (OSP-R03). Flags contracts near renewal or with a pending change that has no owner.

### PR-OSP-006 Explain

```
Role: you assist the Subscription Operations Lead at OmniSpace. Use case: Renewal Risk Monitor (AIU-OSP-02). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-OSP-007 Draft

```
Role: you assist the Subscription Operations Lead at OmniSpace. Use case: Renewal Risk Monitor (AIU-OSP-02). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-OSP-008 Check

```
Role: you assist the Subscription Operations Lead at OmniSpace. Use case: Renewal Risk Monitor (AIU-OSP-02). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-OSP-009 Explain a result

```
Role: you assist the Subscription Operations Lead at OmniSpace. Use case: Renewal Risk Monitor (AIU-OSP-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

### PR-OSP-010 Escalate

```
Role: you assist the Subscription Operations Lead at OmniSpace. Use case: Renewal Risk Monitor (AIU-OSP-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or cancel a contract. Read-only; flags go to the lead.

Human check: Subscription Operations Lead reviews the output before any use.

## AIU-OSP-03 Usage Anomaly Monitor (Monitor)

Owner: AI Usage Anomaly Steward (OSP-A02). Flags usage that is unusually high, low, duplicated or late for a contract.

### PR-OSP-011 Explain

```
Role: you assist the AI Usage Anomaly Steward at OmniSpace. Use case: Usage Anomaly Monitor (AIU-OSP-03). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-OSP-012 Draft

```
Role: you assist the AI Usage Anomaly Steward at OmniSpace. Use case: Usage Anomaly Monitor (AIU-OSP-03). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-OSP-013 Check

```
Role: you assist the AI Usage Anomaly Steward at OmniSpace. Use case: Usage Anomaly Monitor (AIU-OSP-03). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-OSP-014 Explain a result

```
Role: you assist the AI Usage Anomaly Steward at OmniSpace. Use case: Usage Anomaly Monitor (AIU-OSP-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

### PR-OSP-015 Escalate

```
Role: you assist the AI Usage Anomaly Steward at OmniSpace. Use case: Usage Anomaly Monitor (AIU-OSP-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reject or edit usage. Read-only; flags go to the usage analyst.

Human check: AI Usage Anomaly Steward reviews the output before any use.

## AIU-OSP-04 Usage Repair Advisor (Recommend)

Owner: Usage and Mediation Analyst (OSP-R04). Suggests a repair for a rejected usage record with the reason, for a person to accept.

### PR-OSP-016 Explain

```
Role: you assist the Usage and Mediation Analyst at OmniSpace. Use case: Usage Repair Advisor (AIU-OSP-04). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-OSP-017 Draft

```
Role: you assist the Usage and Mediation Analyst at OmniSpace. Use case: Usage Repair Advisor (AIU-OSP-04). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-OSP-018 Check

```
Role: you assist the Usage and Mediation Analyst at OmniSpace. Use case: Usage Repair Advisor (AIU-OSP-04). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-OSP-019 Explain a result

```
Role: you assist the Usage and Mediation Analyst at OmniSpace. Use case: Usage Repair Advisor (AIU-OSP-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

### PR-OSP-020 Escalate

```
Role: you assist the Usage and Mediation Analyst at OmniSpace. Use case: Usage Repair Advisor (AIU-OSP-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a usage record. Suggestions only; the analyst decides.

Human check: Usage and Mediation Analyst reviews the output before any use.

## AIU-OSP-05 Rating Result Checker (Monitor)

Owner: Rating and Charging Specialist (OSP-R05). Compares rated results with the price in force and reports differences.

### PR-OSP-021 Explain

```
Role: you assist the Rating and Charging Specialist at OmniSpace. Use case: Rating Result Checker (AIU-OSP-05). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-OSP-022 Draft

```
Role: you assist the Rating and Charging Specialist at OmniSpace. Use case: Rating Result Checker (AIU-OSP-05). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-OSP-023 Check

```
Role: you assist the Rating and Charging Specialist at OmniSpace. Use case: Rating Result Checker (AIU-OSP-05). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-OSP-024 Explain a result

```
Role: you assist the Rating and Charging Specialist at OmniSpace. Use case: Rating Result Checker (AIU-OSP-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

### PR-OSP-025 Escalate

```
Role: you assist the Rating and Charging Specialist at OmniSpace. Use case: Rating Result Checker (AIU-OSP-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: re-rate or change a price. Read-only; differences go to the specialist.

Human check: Rating and Charging Specialist reviews the output before any use.

## AIU-OSP-06 Invoice Explanation Drafter (Draft)

Owner: AI Invoice Explanation Reviewer (OSP-A03). Drafts a plain explanation of an invoice line from the charge on record for an agent to check.

### PR-OSP-026 Explain

```
Role: you assist the AI Invoice Explanation Reviewer at OmniSpace. Use case: Invoice Explanation Drafter (AIU-OSP-06). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-OSP-027 Draft

```
Role: you assist the AI Invoice Explanation Reviewer at OmniSpace. Use case: Invoice Explanation Drafter (AIU-OSP-06). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-OSP-028 Check

```
Role: you assist the AI Invoice Explanation Reviewer at OmniSpace. Use case: Invoice Explanation Drafter (AIU-OSP-06). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-OSP-029 Explain a result

```
Role: you assist the AI Invoice Explanation Reviewer at OmniSpace. Use case: Invoice Explanation Drafter (AIU-OSP-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

### PR-OSP-030 Escalate

```
Role: you assist the AI Invoice Explanation Reviewer at OmniSpace. Use case: Invoice Explanation Drafter (AIU-OSP-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send an explanation to a customer. Uses supplied records only; an agent approves.

Human check: AI Invoice Explanation Reviewer reviews the output before any use.

## AIU-OSP-07 Held Invoice Triage Assistant (Recommend)

Owner: Billing and Invoicing Lead (OSP-R06). Suggests an owner and a fix for each held invoice, with the reason, for a person to accept.

### PR-OSP-031 Explain

```
Role: you assist the Billing and Invoicing Lead at OmniSpace. Use case: Held Invoice Triage Assistant (AIU-OSP-07). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-OSP-032 Draft

```
Role: you assist the Billing and Invoicing Lead at OmniSpace. Use case: Held Invoice Triage Assistant (AIU-OSP-07). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-OSP-033 Check

```
Role: you assist the Billing and Invoicing Lead at OmniSpace. Use case: Held Invoice Triage Assistant (AIU-OSP-07). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-OSP-034 Explain a result

```
Role: you assist the Billing and Invoicing Lead at OmniSpace. Use case: Held Invoice Triage Assistant (AIU-OSP-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

### PR-OSP-035 Escalate

```
Role: you assist the Billing and Invoicing Lead at OmniSpace. Use case: Held Invoice Triage Assistant (AIU-OSP-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release or delete an invoice. Reads invoice fields with a recorded purpose; the lead decides.

Human check: Billing and Invoicing Lead reviews the output before any use.

## AIU-OSP-08 Unmatched Payment Matcher (Recommend)

Owner: Receivables and Collections Manager (OSP-R07). Proposes the open items an unmatched payment may belong to, with a confidence note.

### PR-OSP-036 Explain

```
Role: you assist the Receivables and Collections Manager at OmniSpace. Use case: Unmatched Payment Matcher (AIU-OSP-08). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-OSP-037 Draft

```
Role: you assist the Receivables and Collections Manager at OmniSpace. Use case: Unmatched Payment Matcher (AIU-OSP-08). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-OSP-038 Check

```
Role: you assist the Receivables and Collections Manager at OmniSpace. Use case: Unmatched Payment Matcher (AIU-OSP-08). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-OSP-039 Explain a result

```
Role: you assist the Receivables and Collections Manager at OmniSpace. Use case: Unmatched Payment Matcher (AIU-OSP-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

### PR-OSP-040 Escalate

```
Role: you assist the Receivables and Collections Manager at OmniSpace. Use case: Unmatched Payment Matcher (AIU-OSP-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post a payment. Suggestions only; a person posts.

Human check: Receivables and Collections Manager reviews the output before any use.

## AIU-OSP-09 Collections Priority Advisor (Recommend)

Owner: AI Collections Prioritisation Owner (OSP-A04). Suggests which overdue accounts to contact first, with the reason, within the dunning rules.

### PR-OSP-041 Explain

```
Role: you assist the AI Collections Prioritisation Owner at OmniSpace. Use case: Collections Priority Advisor (AIU-OSP-09). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-OSP-042 Draft

```
Role: you assist the AI Collections Prioritisation Owner at OmniSpace. Use case: Collections Priority Advisor (AIU-OSP-09). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-OSP-043 Check

```
Role: you assist the AI Collections Prioritisation Owner at OmniSpace. Use case: Collections Priority Advisor (AIU-OSP-09). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-OSP-044 Explain a result

```
Role: you assist the AI Collections Prioritisation Owner at OmniSpace. Use case: Collections Priority Advisor (AIU-OSP-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

### PR-OSP-045 Escalate

```
Role: you assist the AI Collections Prioritisation Owner at OmniSpace. Use case: Collections Priority Advisor (AIU-OSP-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a reminder or block an account. Stays within dunning and contact rules; every suggestion is logged.

Human check: AI Collections Prioritisation Owner reviews the output before any use.

## AIU-OSP-10 Revenue Reconciliation Monitor (Monitor)

Owner: Revenue Accounting Lead (OSP-R08). Watches billing, receivables and revenue for differences at close and reports them.

### PR-OSP-046 Explain

```
Role: you assist the Revenue Accounting Lead at OmniSpace. Use case: Revenue Reconciliation Monitor (AIU-OSP-10). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-OSP-047 Draft

```
Role: you assist the Revenue Accounting Lead at OmniSpace. Use case: Revenue Reconciliation Monitor (AIU-OSP-10). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-OSP-048 Check

```
Role: you assist the Revenue Accounting Lead at OmniSpace. Use case: Revenue Reconciliation Monitor (AIU-OSP-10). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-OSP-049 Explain a result

```
Role: you assist the Revenue Accounting Lead at OmniSpace. Use case: Revenue Reconciliation Monitor (AIU-OSP-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

### PR-OSP-050 Escalate

```
Role: you assist the Revenue Accounting Lead at OmniSpace. Use case: Revenue Reconciliation Monitor (AIU-OSP-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: post or reverse an entry. Read-only; differences go to the revenue lead.

Human check: Revenue Accounting Lead reviews the output before any use.

## AIU-OSP-11 Partner Share Checker (Monitor)

Owner: Partner Settlement Analyst (OSP-R09). Recomputes partner shares from the agreement and flags differences.

### PR-OSP-051 Explain

```
Role: you assist the Partner Settlement Analyst at OmniSpace. Use case: Partner Share Checker (AIU-OSP-11). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-OSP-052 Draft

```
Role: you assist the Partner Settlement Analyst at OmniSpace. Use case: Partner Share Checker (AIU-OSP-11). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-OSP-053 Check

```
Role: you assist the Partner Settlement Analyst at OmniSpace. Use case: Partner Share Checker (AIU-OSP-11). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-OSP-054 Explain a result

```
Role: you assist the Partner Settlement Analyst at OmniSpace. Use case: Partner Share Checker (AIU-OSP-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

### PR-OSP-055 Escalate

```
Role: you assist the Partner Settlement Analyst at OmniSpace. Use case: Partner Share Checker (AIU-OSP-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: pay or change a settlement. Read-only; flags go to the analyst.

Human check: Partner Settlement Analyst reviews the output before any use.

## AIU-OSP-12 Dispute Triage Assistant (Recommend)

Owner: AI Billing Agent Owner (OSP-A01). Suggests a category and next step for an invoice dispute, with the reason, for an agent to accept.

### PR-OSP-056 Explain

```
Role: you assist the AI Billing Agent Owner at OmniSpace. Use case: Dispute Triage Assistant (AIU-OSP-12). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-OSP-057 Draft

```
Role: you assist the AI Billing Agent Owner at OmniSpace. Use case: Dispute Triage Assistant (AIU-OSP-12). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-OSP-058 Check

```
Role: you assist the AI Billing Agent Owner at OmniSpace. Use case: Dispute Triage Assistant (AIU-OSP-12). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-OSP-059 Explain a result

```
Role: you assist the AI Billing Agent Owner at OmniSpace. Use case: Dispute Triage Assistant (AIU-OSP-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.

### PR-OSP-060 Escalate

```
Role: you assist the AI Billing Agent Owner at OmniSpace. Use case: Dispute Triage Assistant (AIU-OSP-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: credit or reject a dispute. Suggestions only; the agent decides within written limits.

Human check: AI Billing Agent Owner reviews the output before any use.
