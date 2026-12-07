# OmniWorks AI prompt library (CRM03)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OW-01 Lead Triage Assistant (Recommend)

Owner: Sales Development Representative (OW-R04). Suggests a priority and a route for each new lead, with the reason, for a person to accept or change.

### PR-OW-001 Explain

```
Role: you assist the Sales Development Representative at OmniWorks. Use case: Lead Triage Assistant (AIU-OW-01). Explain in plain words what this use case does for service-contract fleet operators, and list what it must never do.
```

Guardrail: Never: reject, delete or contact a lead. Reads lead fields with a recorded purpose; contact rules in the sector rule apply.

Human check: Sales Development Representative reviews the output before any use.

### PR-OW-002 Draft

```
Role: you assist the Sales Development Representative at OmniWorks. Use case: Lead Triage Assistant (AIU-OW-01). Using only the approved inputs below, draft the output for distributors and channel partners about upgrade and retrofit kits. Mark anything you are unsure of.
```

Guardrail: Never: reject, delete or contact a lead. Reads lead fields with a recorded purpose; contact rules in the sector rule apply.

Human check: Sales Development Representative reviews the output before any use.

### PR-OW-003 Check

```
Role: you assist the Sales Development Representative at OmniWorks. Use case: Lead Triage Assistant (AIU-OW-01). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: reject, delete or contact a lead. Reads lead fields with a recorded purpose; contact rules in the sector rule apply.

Human check: Sales Development Representative reviews the output before any use.

### PR-OW-004 Explain a result

```
Role: you assist the Sales Development Representative at OmniWorks. Use case: Lead Triage Assistant (AIU-OW-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reject, delete or contact a lead. Reads lead fields with a recorded purpose; contact rules in the sector rule apply.

Human check: Sales Development Representative reviews the output before any use.

### PR-OW-005 Escalate

```
Role: you assist the Sales Development Representative at OmniWorks. Use case: Lead Triage Assistant (AIU-OW-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reject, delete or contact a lead. Reads lead fields with a recorded purpose; contact rules in the sector rule apply.

Human check: Sales Development Representative reviews the output before any use.

## AIU-OW-02 Account Research Briefer (Draft)

Owner: Account Executive (OW-R03). Drafts a short account brief from approved records for the seller to check.

### PR-OW-006 Explain

```
Role: you assist the Account Executive at OmniWorks. Use case: Account Research Briefer (AIU-OW-02). Explain in plain words what this use case does for OEM and plant-operator buyers, and list what it must never do.
```

Guardrail: Never: write to the account record. Uses supplied records only; marks anything unsure.

Human check: Account Executive reviews the output before any use.

### PR-OW-007 Draft

```
Role: you assist the Account Executive at OmniWorks. Use case: Account Research Briefer (AIU-OW-02). Using only the approved inputs below, draft the output for service-contract fleet operators about service-agreement renewals. Mark anything you are unsure of.
```

Guardrail: Never: write to the account record. Uses supplied records only; marks anything unsure.

Human check: Account Executive reviews the output before any use.

### PR-OW-008 Check

```
Role: you assist the Account Executive at OmniWorks. Use case: Account Research Briefer (AIU-OW-02). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: write to the account record. Uses supplied records only; marks anything unsure.

Human check: Account Executive reviews the output before any use.

### PR-OW-009 Explain a result

```
Role: you assist the Account Executive at OmniWorks. Use case: Account Research Briefer (AIU-OW-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: write to the account record. Uses supplied records only; marks anything unsure.

Human check: Account Executive reviews the output before any use.

### PR-OW-010 Escalate

```
Role: you assist the Account Executive at OmniWorks. Use case: Account Research Briefer (AIU-OW-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: write to the account record. Uses supplied records only; marks anything unsure.

Human check: Account Executive reviews the output before any use.

## AIU-OW-03 Opportunity Risk Monitor (Monitor)

Owner: Sales Manager (OW-R02). Flags opportunities with no next step, long idle time or a changed close date.

### PR-OW-011 Explain

```
Role: you assist the Sales Manager at OmniWorks. Use case: Opportunity Risk Monitor (AIU-OW-03). Explain in plain words what this use case does for distributors and channel partners, and list what it must never do.
```

Guardrail: Never: change a stage or close date. Read-only; flags go to the manager.

Human check: Sales Manager reviews the output before any use.

### PR-OW-012 Draft

```
Role: you assist the Sales Manager at OmniWorks. Use case: Opportunity Risk Monitor (AIU-OW-03). Using only the approved inputs below, draft the output for OEM and plant-operator buyers about spare-parts reorder reminders. Mark anything you are unsure of.
```

Guardrail: Never: change a stage or close date. Read-only; flags go to the manager.

Human check: Sales Manager reviews the output before any use.

### PR-OW-013 Check

```
Role: you assist the Sales Manager at OmniWorks. Use case: Opportunity Risk Monitor (AIU-OW-03). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: change a stage or close date. Read-only; flags go to the manager.

Human check: Sales Manager reviews the output before any use.

### PR-OW-014 Explain a result

```
Role: you assist the Sales Manager at OmniWorks. Use case: Opportunity Risk Monitor (AIU-OW-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a stage or close date. Read-only; flags go to the manager.

Human check: Sales Manager reviews the output before any use.

### PR-OW-015 Escalate

```
Role: you assist the Sales Manager at OmniWorks. Use case: Opportunity Risk Monitor (AIU-OW-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a stage or close date. Read-only; flags go to the manager.

Human check: Sales Manager reviews the output before any use.

## AIU-OW-04 Forecast Narrator (Draft)

Owner: Sales Finance and Forecast Analyst (OW-R07). Drafts a plain reading of forecast changes, labelling scenario and measured figures.

### PR-OW-016 Explain

```
Role: you assist the Sales Finance and Forecast Analyst at OmniWorks. Use case: Forecast Narrator (AIU-OW-04). Explain in plain words what this use case does for service-contract fleet operators, and list what it must never do.
```

Guardrail: Never: publish or change a forecast. Uses supplied figures only; an analyst checks before use.

Human check: Sales Finance and Forecast Analyst reviews the output before any use.

### PR-OW-017 Draft

```
Role: you assist the Sales Finance and Forecast Analyst at OmniWorks. Use case: Forecast Narrator (AIU-OW-04). Using only the approved inputs below, draft the output for distributors and channel partners about upgrade and retrofit kits. Mark anything you are unsure of.
```

Guardrail: Never: publish or change a forecast. Uses supplied figures only; an analyst checks before use.

Human check: Sales Finance and Forecast Analyst reviews the output before any use.

### PR-OW-018 Check

```
Role: you assist the Sales Finance and Forecast Analyst at OmniWorks. Use case: Forecast Narrator (AIU-OW-04). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: publish or change a forecast. Uses supplied figures only; an analyst checks before use.

Human check: Sales Finance and Forecast Analyst reviews the output before any use.

### PR-OW-019 Explain a result

```
Role: you assist the Sales Finance and Forecast Analyst at OmniWorks. Use case: Forecast Narrator (AIU-OW-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or change a forecast. Uses supplied figures only; an analyst checks before use.

Human check: Sales Finance and Forecast Analyst reviews the output before any use.

### PR-OW-020 Escalate

```
Role: you assist the Sales Finance and Forecast Analyst at OmniWorks. Use case: Forecast Narrator (AIU-OW-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or change a forecast. Uses supplied figures only; an analyst checks before use.

Human check: Sales Finance and Forecast Analyst reviews the output before any use.

## AIU-OW-05 Next-Best-Action Recommender (Recommend)

Owner: AI Forecast and Next-Best-Action Steward (OW-A02). Proposes a next step with its reason for a seller to accept, change or dismiss.

### PR-OW-021 Explain

```
Role: you assist the AI Forecast and Next-Best-Action Steward at OmniWorks. Use case: Next-Best-Action Recommender (AIU-OW-05). Explain in plain words what this use case does for OEM and plant-operator buyers, and list what it must never do.
```

Guardrail: Never: send a message or commit an offer. Stays within allowed products, prices and contact rules; every suggestion is logged.

Human check: AI Forecast and Next-Best-Action Steward reviews the output before any use.

### PR-OW-022 Draft

```
Role: you assist the AI Forecast and Next-Best-Action Steward at OmniWorks. Use case: Next-Best-Action Recommender (AIU-OW-05). Using only the approved inputs below, draft the output for service-contract fleet operators about service-agreement renewals. Mark anything you are unsure of.
```

Guardrail: Never: send a message or commit an offer. Stays within allowed products, prices and contact rules; every suggestion is logged.

Human check: AI Forecast and Next-Best-Action Steward reviews the output before any use.

### PR-OW-023 Check

```
Role: you assist the AI Forecast and Next-Best-Action Steward at OmniWorks. Use case: Next-Best-Action Recommender (AIU-OW-05). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: send a message or commit an offer. Stays within allowed products, prices and contact rules; every suggestion is logged.

Human check: AI Forecast and Next-Best-Action Steward reviews the output before any use.

### PR-OW-024 Explain a result

```
Role: you assist the AI Forecast and Next-Best-Action Steward at OmniWorks. Use case: Next-Best-Action Recommender (AIU-OW-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a message or commit an offer. Stays within allowed products, prices and contact rules; every suggestion is logged.

Human check: AI Forecast and Next-Best-Action Steward reviews the output before any use.

### PR-OW-025 Escalate

```
Role: you assist the AI Forecast and Next-Best-Action Steward at OmniWorks. Use case: Next-Best-Action Recommender (AIU-OW-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message or commit an offer. Stays within allowed products, prices and contact rules; every suggestion is logged.

Human check: AI Forecast and Next-Best-Action Steward reviews the output before any use.

## AIU-OW-06 Quote Draft Assistant (Draft)

Owner: Pricing and Quote Desk Lead (OW-R06). Drafts a quote from approved products and prices for review.

### PR-OW-026 Explain

```
Role: you assist the Pricing and Quote Desk Lead at OmniWorks. Use case: Quote Draft Assistant (AIU-OW-06). Explain in plain words what this use case does for distributors and channel partners, and list what it must never do.
```

Guardrail: Never: send a quote or approve a discount. Uses the price book only; a reviewer approves.

Human check: Pricing and Quote Desk Lead reviews the output before any use.

### PR-OW-027 Draft

```
Role: you assist the Pricing and Quote Desk Lead at OmniWorks. Use case: Quote Draft Assistant (AIU-OW-06). Using only the approved inputs below, draft the output for OEM and plant-operator buyers about spare-parts reorder reminders. Mark anything you are unsure of.
```

Guardrail: Never: send a quote or approve a discount. Uses the price book only; a reviewer approves.

Human check: Pricing and Quote Desk Lead reviews the output before any use.

### PR-OW-028 Check

```
Role: you assist the Pricing and Quote Desk Lead at OmniWorks. Use case: Quote Draft Assistant (AIU-OW-06). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: send a quote or approve a discount. Uses the price book only; a reviewer approves.

Human check: Pricing and Quote Desk Lead reviews the output before any use.

### PR-OW-029 Explain a result

```
Role: you assist the Pricing and Quote Desk Lead at OmniWorks. Use case: Quote Draft Assistant (AIU-OW-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a quote or approve a discount. Uses the price book only; a reviewer approves.

Human check: Pricing and Quote Desk Lead reviews the output before any use.

### PR-OW-030 Escalate

```
Role: you assist the Pricing and Quote Desk Lead at OmniWorks. Use case: Quote Draft Assistant (AIU-OW-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a quote or approve a discount. Uses the price book only; a reviewer approves.

Human check: Pricing and Quote Desk Lead reviews the output before any use.

## AIU-OW-07 Discount Guardrail Checker (Recommend)

Owner: AI Quote Assistant Reviewer (OW-A03). Checks a discount request against limits and shows the margin effect.

### PR-OW-031 Explain

```
Role: you assist the AI Quote Assistant Reviewer at OmniWorks. Use case: Discount Guardrail Checker (AIU-OW-07). Explain in plain words what this use case does for service-contract fleet operators, and list what it must never do.
```

Guardrail: Never: approve or reject a discount. Reads quote and margin data; the approver decides.

Human check: AI Quote Assistant Reviewer reviews the output before any use.

### PR-OW-032 Draft

```
Role: you assist the AI Quote Assistant Reviewer at OmniWorks. Use case: Discount Guardrail Checker (AIU-OW-07). Using only the approved inputs below, draft the output for distributors and channel partners about upgrade and retrofit kits. Mark anything you are unsure of.
```

Guardrail: Never: approve or reject a discount. Reads quote and margin data; the approver decides.

Human check: AI Quote Assistant Reviewer reviews the output before any use.

### PR-OW-033 Check

```
Role: you assist the AI Quote Assistant Reviewer at OmniWorks. Use case: Discount Guardrail Checker (AIU-OW-07). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: approve or reject a discount. Reads quote and margin data; the approver decides.

Human check: AI Quote Assistant Reviewer reviews the output before any use.

### PR-OW-034 Explain a result

```
Role: you assist the AI Quote Assistant Reviewer at OmniWorks. Use case: Discount Guardrail Checker (AIU-OW-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve or reject a discount. Reads quote and margin data; the approver decides.

Human check: AI Quote Assistant Reviewer reviews the output before any use.

### PR-OW-035 Escalate

```
Role: you assist the AI Quote Assistant Reviewer at OmniWorks. Use case: Discount Guardrail Checker (AIU-OW-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve or reject a discount. Reads quote and margin data; the approver decides.

Human check: AI Quote Assistant Reviewer reviews the output before any use.

## AIU-OW-08 Order Hand-off Checker (Monitor)

Owner: Integration Lead for Order Hand-off (OW-R10). Watches quote-to-order hand-offs for differences in price, terms or products.

### PR-OW-036 Explain

```
Role: you assist the Integration Lead for Order Hand-off at OmniWorks. Use case: Order Hand-off Checker (AIU-OW-08). Explain in plain words what this use case does for OEM and plant-operator buyers, and list what it must never do.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order Hand-off reviews the output before any use.

### PR-OW-037 Draft

```
Role: you assist the Integration Lead for Order Hand-off at OmniWorks. Use case: Order Hand-off Checker (AIU-OW-08). Using only the approved inputs below, draft the output for service-contract fleet operators about service-agreement renewals. Mark anything you are unsure of.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order Hand-off reviews the output before any use.

### PR-OW-038 Check

```
Role: you assist the Integration Lead for Order Hand-off at OmniWorks. Use case: Order Hand-off Checker (AIU-OW-08). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order Hand-off reviews the output before any use.

### PR-OW-039 Explain a result

```
Role: you assist the Integration Lead for Order Hand-off at OmniWorks. Use case: Order Hand-off Checker (AIU-OW-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order Hand-off reviews the output before any use.

### PR-OW-040 Escalate

```
Role: you assist the Integration Lead for Order Hand-off at OmniWorks. Use case: Order Hand-off Checker (AIU-OW-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order Hand-off reviews the output before any use.

## AIU-OW-09 Meeting Prep Assistant (Draft)

Owner: Account Executive (OW-R03). Drafts a meeting brief from account history, open quotes and open cases.

### PR-OW-041 Explain

```
Role: you assist the Account Executive at OmniWorks. Use case: Meeting Prep Assistant (AIU-OW-09). Explain in plain words what this use case does for distributors and channel partners, and list what it must never do.
```

Guardrail: Never: contact the customer. Uses supplied records only; the seller reviews.

Human check: Account Executive reviews the output before any use.

### PR-OW-042 Draft

```
Role: you assist the Account Executive at OmniWorks. Use case: Meeting Prep Assistant (AIU-OW-09). Using only the approved inputs below, draft the output for OEM and plant-operator buyers about spare-parts reorder reminders. Mark anything you are unsure of.
```

Guardrail: Never: contact the customer. Uses supplied records only; the seller reviews.

Human check: Account Executive reviews the output before any use.

### PR-OW-043 Check

```
Role: you assist the Account Executive at OmniWorks. Use case: Meeting Prep Assistant (AIU-OW-09). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: contact the customer. Uses supplied records only; the seller reviews.

Human check: Account Executive reviews the output before any use.

### PR-OW-044 Explain a result

```
Role: you assist the Account Executive at OmniWorks. Use case: Meeting Prep Assistant (AIU-OW-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: contact the customer. Uses supplied records only; the seller reviews.

Human check: Account Executive reviews the output before any use.

### PR-OW-045 Escalate

```
Role: you assist the Account Executive at OmniWorks. Use case: Meeting Prep Assistant (AIU-OW-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact the customer. Uses supplied records only; the seller reviews.

Human check: Account Executive reviews the output before any use.

## AIU-OW-10 Territory Balance Analyst (Recommend)

Owner: Territory and Quota Planner (OW-R05). Compares territories for balance and suggests changes with the reason.

### PR-OW-046 Explain

```
Role: you assist the Territory and Quota Planner at OmniWorks. Use case: Territory Balance Analyst (AIU-OW-10). Explain in plain words what this use case does for service-contract fleet operators, and list what it must never do.
```

Guardrail: Never: reassign accounts. Suggestions only; the planner decides.

Human check: Territory and Quota Planner reviews the output before any use.

### PR-OW-047 Draft

```
Role: you assist the Territory and Quota Planner at OmniWorks. Use case: Territory Balance Analyst (AIU-OW-10). Using only the approved inputs below, draft the output for distributors and channel partners about upgrade and retrofit kits. Mark anything you are unsure of.
```

Guardrail: Never: reassign accounts. Suggestions only; the planner decides.

Human check: Territory and Quota Planner reviews the output before any use.

### PR-OW-048 Check

```
Role: you assist the Territory and Quota Planner at OmniWorks. Use case: Territory Balance Analyst (AIU-OW-10). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: reassign accounts. Suggestions only; the planner decides.

Human check: Territory and Quota Planner reviews the output before any use.

### PR-OW-049 Explain a result

```
Role: you assist the Territory and Quota Planner at OmniWorks. Use case: Territory Balance Analyst (AIU-OW-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reassign accounts. Suggestions only; the planner decides.

Human check: Territory and Quota Planner reviews the output before any use.

### PR-OW-050 Escalate

```
Role: you assist the Territory and Quota Planner at OmniWorks. Use case: Territory Balance Analyst (AIU-OW-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reassign accounts. Suggestions only; the planner decides.

Human check: Territory and Quota Planner reviews the output before any use.

## AIU-OW-11 Data Hygiene Monitor (Monitor)

Owner: CRM Administrator (OW-R09). Tracks duplicates, missing owners and stale records and reports the trend.

### PR-OW-051 Explain

```
Role: you assist the CRM Administrator at OmniWorks. Use case: Data Hygiene Monitor (AIU-OW-11). Explain in plain words what this use case does for OEM and plant-operator buyers, and list what it must never do.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: CRM Administrator reviews the output before any use.

### PR-OW-052 Draft

```
Role: you assist the CRM Administrator at OmniWorks. Use case: Data Hygiene Monitor (AIU-OW-11). Using only the approved inputs below, draft the output for service-contract fleet operators about service-agreement renewals. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: CRM Administrator reviews the output before any use.

### PR-OW-053 Check

```
Role: you assist the CRM Administrator at OmniWorks. Use case: Data Hygiene Monitor (AIU-OW-11). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: CRM Administrator reviews the output before any use.

### PR-OW-054 Explain a result

```
Role: you assist the CRM Administrator at OmniWorks. Use case: Data Hygiene Monitor (AIU-OW-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: CRM Administrator reviews the output before any use.

### PR-OW-055 Escalate

```
Role: you assist the CRM Administrator at OmniWorks. Use case: Data Hygiene Monitor (AIU-OW-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: CRM Administrator reviews the output before any use.

## AIU-OW-12 Fairness and Scoring Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OW-A05). Checks whether scores and routing treat account groups unevenly and reports findings.

### PR-OW-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Fairness and Scoring Auditor (AIU-OW-12). Explain in plain words what this use case does for distributors and channel partners, and list what it must never do.
```

Guardrail: Never: change a score or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Fairness and Scoring Auditor (AIU-OW-12). Using only the approved inputs below, draft the output for OEM and plant-operator buyers about spare-parts reorder reminders. Mark anything you are unsure of.
```

Guardrail: Never: change a score or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Fairness and Scoring Auditor (AIU-OW-12). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: change a score or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Fairness and Scoring Auditor (AIU-OW-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a score or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Fairness and Scoring Auditor (AIU-OW-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a score or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
