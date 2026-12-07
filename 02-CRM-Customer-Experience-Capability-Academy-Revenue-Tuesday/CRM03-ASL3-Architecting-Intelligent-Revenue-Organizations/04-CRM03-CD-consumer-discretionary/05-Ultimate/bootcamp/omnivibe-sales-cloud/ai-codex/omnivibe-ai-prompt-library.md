# OmniVibe AI prompt library (CRM03)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVC-01 Lead Triage Assistant (Recommend)

Owner: Sales Development Representative (OVC-R04). Suggests a priority and a route for each new lead, with the reason, for a person to accept or change.

### PR-OVC-001 Explain

```
Role: you assist the Sales Development Representative at OmniVibe. Use case: Lead Triage Assistant (AIU-OVC-01). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: reject, delete or contact a lead. Reads lead fields with a recorded purpose; contact rules in the sector rule apply.

Human check: Sales Development Representative reviews the output before any use.

### PR-OVC-002 Draft

```
Role: you assist the Sales Development Representative at OmniVibe. Use case: Lead Triage Assistant (AIU-OVC-01). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: reject, delete or contact a lead. Reads lead fields with a recorded purpose; contact rules in the sector rule apply.

Human check: Sales Development Representative reviews the output before any use.

### PR-OVC-003 Check

```
Role: you assist the Sales Development Representative at OmniVibe. Use case: Lead Triage Assistant (AIU-OVC-01). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: reject, delete or contact a lead. Reads lead fields with a recorded purpose; contact rules in the sector rule apply.

Human check: Sales Development Representative reviews the output before any use.

### PR-OVC-004 Explain a result

```
Role: you assist the Sales Development Representative at OmniVibe. Use case: Lead Triage Assistant (AIU-OVC-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reject, delete or contact a lead. Reads lead fields with a recorded purpose; contact rules in the sector rule apply.

Human check: Sales Development Representative reviews the output before any use.

### PR-OVC-005 Escalate

```
Role: you assist the Sales Development Representative at OmniVibe. Use case: Lead Triage Assistant (AIU-OVC-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reject, delete or contact a lead. Reads lead fields with a recorded purpose; contact rules in the sector rule apply.

Human check: Sales Development Representative reviews the output before any use.

## AIU-OVC-02 Account Research Briefer (Draft)

Owner: Account Executive (OVC-R03). Drafts a short account brief from approved records for the seller to check.

### PR-OVC-006 Explain

```
Role: you assist the Account Executive at OmniVibe. Use case: Account Research Briefer (AIU-OVC-02). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: write to the account record. Uses supplied records only; marks anything unsure.

Human check: Account Executive reviews the output before any use.

### PR-OVC-007 Draft

```
Role: you assist the Account Executive at OmniVibe. Use case: Account Research Briefer (AIU-OVC-02). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: write to the account record. Uses supplied records only; marks anything unsure.

Human check: Account Executive reviews the output before any use.

### PR-OVC-008 Check

```
Role: you assist the Account Executive at OmniVibe. Use case: Account Research Briefer (AIU-OVC-02). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: write to the account record. Uses supplied records only; marks anything unsure.

Human check: Account Executive reviews the output before any use.

### PR-OVC-009 Explain a result

```
Role: you assist the Account Executive at OmniVibe. Use case: Account Research Briefer (AIU-OVC-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: write to the account record. Uses supplied records only; marks anything unsure.

Human check: Account Executive reviews the output before any use.

### PR-OVC-010 Escalate

```
Role: you assist the Account Executive at OmniVibe. Use case: Account Research Briefer (AIU-OVC-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: write to the account record. Uses supplied records only; marks anything unsure.

Human check: Account Executive reviews the output before any use.

## AIU-OVC-03 Opportunity Risk Monitor (Monitor)

Owner: Sales Manager (OVC-R02). Flags opportunities with no next step, long idle time or a changed close date.

### PR-OVC-011 Explain

```
Role: you assist the Sales Manager at OmniVibe. Use case: Opportunity Risk Monitor (AIU-OVC-03). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: change a stage or close date. Read-only; flags go to the manager.

Human check: Sales Manager reviews the output before any use.

### PR-OVC-012 Draft

```
Role: you assist the Sales Manager at OmniVibe. Use case: Opportunity Risk Monitor (AIU-OVC-03). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: change a stage or close date. Read-only; flags go to the manager.

Human check: Sales Manager reviews the output before any use.

### PR-OVC-013 Check

```
Role: you assist the Sales Manager at OmniVibe. Use case: Opportunity Risk Monitor (AIU-OVC-03). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: change a stage or close date. Read-only; flags go to the manager.

Human check: Sales Manager reviews the output before any use.

### PR-OVC-014 Explain a result

```
Role: you assist the Sales Manager at OmniVibe. Use case: Opportunity Risk Monitor (AIU-OVC-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a stage or close date. Read-only; flags go to the manager.

Human check: Sales Manager reviews the output before any use.

### PR-OVC-015 Escalate

```
Role: you assist the Sales Manager at OmniVibe. Use case: Opportunity Risk Monitor (AIU-OVC-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a stage or close date. Read-only; flags go to the manager.

Human check: Sales Manager reviews the output before any use.

## AIU-OVC-04 Forecast Narrator (Draft)

Owner: Sales Finance and Forecast Analyst (OVC-R07). Drafts a plain reading of forecast changes, labelling scenario and measured figures.

### PR-OVC-016 Explain

```
Role: you assist the Sales Finance and Forecast Analyst at OmniVibe. Use case: Forecast Narrator (AIU-OVC-04). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: publish or change a forecast. Uses supplied figures only; an analyst checks before use.

Human check: Sales Finance and Forecast Analyst reviews the output before any use.

### PR-OVC-017 Draft

```
Role: you assist the Sales Finance and Forecast Analyst at OmniVibe. Use case: Forecast Narrator (AIU-OVC-04). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: publish or change a forecast. Uses supplied figures only; an analyst checks before use.

Human check: Sales Finance and Forecast Analyst reviews the output before any use.

### PR-OVC-018 Check

```
Role: you assist the Sales Finance and Forecast Analyst at OmniVibe. Use case: Forecast Narrator (AIU-OVC-04). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: publish or change a forecast. Uses supplied figures only; an analyst checks before use.

Human check: Sales Finance and Forecast Analyst reviews the output before any use.

### PR-OVC-019 Explain a result

```
Role: you assist the Sales Finance and Forecast Analyst at OmniVibe. Use case: Forecast Narrator (AIU-OVC-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or change a forecast. Uses supplied figures only; an analyst checks before use.

Human check: Sales Finance and Forecast Analyst reviews the output before any use.

### PR-OVC-020 Escalate

```
Role: you assist the Sales Finance and Forecast Analyst at OmniVibe. Use case: Forecast Narrator (AIU-OVC-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or change a forecast. Uses supplied figures only; an analyst checks before use.

Human check: Sales Finance and Forecast Analyst reviews the output before any use.

## AIU-OVC-05 Next-Best-Action Recommender (Recommend)

Owner: AI Forecast and Next-Best-Action Steward (OVC-A02). Proposes a next step with its reason for a seller to accept, change or dismiss.

### PR-OVC-021 Explain

```
Role: you assist the AI Forecast and Next-Best-Action Steward at OmniVibe. Use case: Next-Best-Action Recommender (AIU-OVC-05). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: send a message or commit an offer. Stays within allowed products, prices and contact rules; every suggestion is logged.

Human check: AI Forecast and Next-Best-Action Steward reviews the output before any use.

### PR-OVC-022 Draft

```
Role: you assist the AI Forecast and Next-Best-Action Steward at OmniVibe. Use case: Next-Best-Action Recommender (AIU-OVC-05). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: send a message or commit an offer. Stays within allowed products, prices and contact rules; every suggestion is logged.

Human check: AI Forecast and Next-Best-Action Steward reviews the output before any use.

### PR-OVC-023 Check

```
Role: you assist the AI Forecast and Next-Best-Action Steward at OmniVibe. Use case: Next-Best-Action Recommender (AIU-OVC-05). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: send a message or commit an offer. Stays within allowed products, prices and contact rules; every suggestion is logged.

Human check: AI Forecast and Next-Best-Action Steward reviews the output before any use.

### PR-OVC-024 Explain a result

```
Role: you assist the AI Forecast and Next-Best-Action Steward at OmniVibe. Use case: Next-Best-Action Recommender (AIU-OVC-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a message or commit an offer. Stays within allowed products, prices and contact rules; every suggestion is logged.

Human check: AI Forecast and Next-Best-Action Steward reviews the output before any use.

### PR-OVC-025 Escalate

```
Role: you assist the AI Forecast and Next-Best-Action Steward at OmniVibe. Use case: Next-Best-Action Recommender (AIU-OVC-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message or commit an offer. Stays within allowed products, prices and contact rules; every suggestion is logged.

Human check: AI Forecast and Next-Best-Action Steward reviews the output before any use.

## AIU-OVC-06 Quote Draft Assistant (Draft)

Owner: Pricing and Quote Desk Lead (OVC-R06). Drafts a quote from approved products and prices for review.

### PR-OVC-026 Explain

```
Role: you assist the Pricing and Quote Desk Lead at OmniVibe. Use case: Quote Draft Assistant (AIU-OVC-06). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: send a quote or approve a discount. Uses the price book only; a reviewer approves.

Human check: Pricing and Quote Desk Lead reviews the output before any use.

### PR-OVC-027 Draft

```
Role: you assist the Pricing and Quote Desk Lead at OmniVibe. Use case: Quote Draft Assistant (AIU-OVC-06). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: send a quote or approve a discount. Uses the price book only; a reviewer approves.

Human check: Pricing and Quote Desk Lead reviews the output before any use.

### PR-OVC-028 Check

```
Role: you assist the Pricing and Quote Desk Lead at OmniVibe. Use case: Quote Draft Assistant (AIU-OVC-06). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: send a quote or approve a discount. Uses the price book only; a reviewer approves.

Human check: Pricing and Quote Desk Lead reviews the output before any use.

### PR-OVC-029 Explain a result

```
Role: you assist the Pricing and Quote Desk Lead at OmniVibe. Use case: Quote Draft Assistant (AIU-OVC-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a quote or approve a discount. Uses the price book only; a reviewer approves.

Human check: Pricing and Quote Desk Lead reviews the output before any use.

### PR-OVC-030 Escalate

```
Role: you assist the Pricing and Quote Desk Lead at OmniVibe. Use case: Quote Draft Assistant (AIU-OVC-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a quote or approve a discount. Uses the price book only; a reviewer approves.

Human check: Pricing and Quote Desk Lead reviews the output before any use.

## AIU-OVC-07 Discount Guardrail Checker (Recommend)

Owner: AI Quote Assistant Reviewer (OVC-A03). Checks a discount request against limits and shows the margin effect.

### PR-OVC-031 Explain

```
Role: you assist the AI Quote Assistant Reviewer at OmniVibe. Use case: Discount Guardrail Checker (AIU-OVC-07). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: approve or reject a discount. Reads quote and margin data; the approver decides.

Human check: AI Quote Assistant Reviewer reviews the output before any use.

### PR-OVC-032 Draft

```
Role: you assist the AI Quote Assistant Reviewer at OmniVibe. Use case: Discount Guardrail Checker (AIU-OVC-07). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: approve or reject a discount. Reads quote and margin data; the approver decides.

Human check: AI Quote Assistant Reviewer reviews the output before any use.

### PR-OVC-033 Check

```
Role: you assist the AI Quote Assistant Reviewer at OmniVibe. Use case: Discount Guardrail Checker (AIU-OVC-07). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: approve or reject a discount. Reads quote and margin data; the approver decides.

Human check: AI Quote Assistant Reviewer reviews the output before any use.

### PR-OVC-034 Explain a result

```
Role: you assist the AI Quote Assistant Reviewer at OmniVibe. Use case: Discount Guardrail Checker (AIU-OVC-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve or reject a discount. Reads quote and margin data; the approver decides.

Human check: AI Quote Assistant Reviewer reviews the output before any use.

### PR-OVC-035 Escalate

```
Role: you assist the AI Quote Assistant Reviewer at OmniVibe. Use case: Discount Guardrail Checker (AIU-OVC-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve or reject a discount. Reads quote and margin data; the approver decides.

Human check: AI Quote Assistant Reviewer reviews the output before any use.

## AIU-OVC-08 Order Hand-off Checker (Monitor)

Owner: Integration Lead for Order Hand-off (OVC-R10). Watches quote-to-order hand-offs for differences in price, terms or products.

### PR-OVC-036 Explain

```
Role: you assist the Integration Lead for Order Hand-off at OmniVibe. Use case: Order Hand-off Checker (AIU-OVC-08). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order Hand-off reviews the output before any use.

### PR-OVC-037 Draft

```
Role: you assist the Integration Lead for Order Hand-off at OmniVibe. Use case: Order Hand-off Checker (AIU-OVC-08). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order Hand-off reviews the output before any use.

### PR-OVC-038 Check

```
Role: you assist the Integration Lead for Order Hand-off at OmniVibe. Use case: Order Hand-off Checker (AIU-OVC-08). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order Hand-off reviews the output before any use.

### PR-OVC-039 Explain a result

```
Role: you assist the Integration Lead for Order Hand-off at OmniVibe. Use case: Order Hand-off Checker (AIU-OVC-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order Hand-off reviews the output before any use.

### PR-OVC-040 Escalate

```
Role: you assist the Integration Lead for Order Hand-off at OmniVibe. Use case: Order Hand-off Checker (AIU-OVC-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order Hand-off reviews the output before any use.

## AIU-OVC-09 Meeting Prep Assistant (Draft)

Owner: Account Executive (OVC-R03). Drafts a meeting brief from account history, open quotes and open cases.

### PR-OVC-041 Explain

```
Role: you assist the Account Executive at OmniVibe. Use case: Meeting Prep Assistant (AIU-OVC-09). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: contact the customer. Uses supplied records only; the seller reviews.

Human check: Account Executive reviews the output before any use.

### PR-OVC-042 Draft

```
Role: you assist the Account Executive at OmniVibe. Use case: Meeting Prep Assistant (AIU-OVC-09). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: contact the customer. Uses supplied records only; the seller reviews.

Human check: Account Executive reviews the output before any use.

### PR-OVC-043 Check

```
Role: you assist the Account Executive at OmniVibe. Use case: Meeting Prep Assistant (AIU-OVC-09). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: contact the customer. Uses supplied records only; the seller reviews.

Human check: Account Executive reviews the output before any use.

### PR-OVC-044 Explain a result

```
Role: you assist the Account Executive at OmniVibe. Use case: Meeting Prep Assistant (AIU-OVC-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: contact the customer. Uses supplied records only; the seller reviews.

Human check: Account Executive reviews the output before any use.

### PR-OVC-045 Escalate

```
Role: you assist the Account Executive at OmniVibe. Use case: Meeting Prep Assistant (AIU-OVC-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact the customer. Uses supplied records only; the seller reviews.

Human check: Account Executive reviews the output before any use.

## AIU-OVC-10 Territory Balance Analyst (Recommend)

Owner: Territory and Quota Planner (OVC-R05). Compares territories for balance and suggests changes with the reason.

### PR-OVC-046 Explain

```
Role: you assist the Territory and Quota Planner at OmniVibe. Use case: Territory Balance Analyst (AIU-OVC-10). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: reassign accounts. Suggestions only; the planner decides.

Human check: Territory and Quota Planner reviews the output before any use.

### PR-OVC-047 Draft

```
Role: you assist the Territory and Quota Planner at OmniVibe. Use case: Territory Balance Analyst (AIU-OVC-10). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: reassign accounts. Suggestions only; the planner decides.

Human check: Territory and Quota Planner reviews the output before any use.

### PR-OVC-048 Check

```
Role: you assist the Territory and Quota Planner at OmniVibe. Use case: Territory Balance Analyst (AIU-OVC-10). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: reassign accounts. Suggestions only; the planner decides.

Human check: Territory and Quota Planner reviews the output before any use.

### PR-OVC-049 Explain a result

```
Role: you assist the Territory and Quota Planner at OmniVibe. Use case: Territory Balance Analyst (AIU-OVC-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reassign accounts. Suggestions only; the planner decides.

Human check: Territory and Quota Planner reviews the output before any use.

### PR-OVC-050 Escalate

```
Role: you assist the Territory and Quota Planner at OmniVibe. Use case: Territory Balance Analyst (AIU-OVC-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reassign accounts. Suggestions only; the planner decides.

Human check: Territory and Quota Planner reviews the output before any use.

## AIU-OVC-11 Data Hygiene Monitor (Monitor)

Owner: CRM Administrator (OVC-R09). Tracks duplicates, missing owners and stale records and reports the trend.

### PR-OVC-051 Explain

```
Role: you assist the CRM Administrator at OmniVibe. Use case: Data Hygiene Monitor (AIU-OVC-11). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: CRM Administrator reviews the output before any use.

### PR-OVC-052 Draft

```
Role: you assist the CRM Administrator at OmniVibe. Use case: Data Hygiene Monitor (AIU-OVC-11). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: CRM Administrator reviews the output before any use.

### PR-OVC-053 Check

```
Role: you assist the CRM Administrator at OmniVibe. Use case: Data Hygiene Monitor (AIU-OVC-11). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: CRM Administrator reviews the output before any use.

### PR-OVC-054 Explain a result

```
Role: you assist the CRM Administrator at OmniVibe. Use case: Data Hygiene Monitor (AIU-OVC-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: CRM Administrator reviews the output before any use.

### PR-OVC-055 Escalate

```
Role: you assist the CRM Administrator at OmniVibe. Use case: Data Hygiene Monitor (AIU-OVC-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: CRM Administrator reviews the output before any use.

## AIU-OVC-12 Fairness and Scoring Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OVC-A05). Checks whether scores and routing treat account groups unevenly and reports findings.

### PR-OVC-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Scoring Auditor (AIU-OVC-12). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: change a score or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Scoring Auditor (AIU-OVC-12). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: change a score or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Scoring Auditor (AIU-OVC-12). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: change a score or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Scoring Auditor (AIU-OVC-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a score or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Scoring Auditor (AIU-OVC-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a score or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
