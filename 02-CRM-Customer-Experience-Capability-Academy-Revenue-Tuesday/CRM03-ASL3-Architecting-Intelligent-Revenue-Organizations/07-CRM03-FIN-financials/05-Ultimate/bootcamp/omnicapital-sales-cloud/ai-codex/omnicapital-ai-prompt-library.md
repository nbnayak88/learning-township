# OmniCapital AI prompt library (CRM03)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OCF-01 Lead Triage Assistant (Recommend)

Owner: Sales Development Representative (OCF-R04). Suggests a priority and a route for each new lead, with the reason, for a person to accept or change.

### PR-OCF-001 Explain

```
Role: you assist the Sales Development Representative at OmniCapital. Use case: Lead Triage Assistant (AIU-OCF-01). Explain in plain words what this use case does for small-business account holders, and list what it must never do.
```

Guardrail: Never: reject, delete or contact a lead. Reads lead fields with a recorded purpose; contact rules in the sector rule apply.

Human check: Sales Development Representative reviews the output before any use.

### PR-OCF-002 Draft

```
Role: you assist the Sales Development Representative at OmniCapital. Use case: Lead Triage Assistant (AIU-OCF-01). Using only the approved inputs below, draft the output for wealth and insurance clients about insurance renewal and cover reviews. Mark anything you are unsure of.
```

Guardrail: Never: reject, delete or contact a lead. Reads lead fields with a recorded purpose; contact rules in the sector rule apply.

Human check: Sales Development Representative reviews the output before any use.

### PR-OCF-003 Check

```
Role: you assist the Sales Development Representative at OmniCapital. Use case: Lead Triage Assistant (AIU-OCF-01). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: reject, delete or contact a lead. Reads lead fields with a recorded purpose; contact rules in the sector rule apply.

Human check: Sales Development Representative reviews the output before any use.

### PR-OCF-004 Explain a result

```
Role: you assist the Sales Development Representative at OmniCapital. Use case: Lead Triage Assistant (AIU-OCF-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reject, delete or contact a lead. Reads lead fields with a recorded purpose; contact rules in the sector rule apply.

Human check: Sales Development Representative reviews the output before any use.

### PR-OCF-005 Escalate

```
Role: you assist the Sales Development Representative at OmniCapital. Use case: Lead Triage Assistant (AIU-OCF-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reject, delete or contact a lead. Reads lead fields with a recorded purpose; contact rules in the sector rule apply.

Human check: Sales Development Representative reviews the output before any use.

## AIU-OCF-02 Account Research Briefer (Draft)

Owner: Account Executive (OCF-R03). Drafts a short account brief from approved records for the seller to check.

### PR-OCF-006 Explain

```
Role: you assist the Account Executive at OmniCapital. Use case: Account Research Briefer (AIU-OCF-02). Explain in plain words what this use case does for retail banking customers, and list what it must never do.
```

Guardrail: Never: write to the account record. Uses supplied records only; marks anything unsure.

Human check: Account Executive reviews the output before any use.

### PR-OCF-007 Draft

```
Role: you assist the Account Executive at OmniCapital. Use case: Account Research Briefer (AIU-OCF-02). Using only the approved inputs below, draft the output for small-business account holders about card and payment features. Mark anything you are unsure of.
```

Guardrail: Never: write to the account record. Uses supplied records only; marks anything unsure.

Human check: Account Executive reviews the output before any use.

### PR-OCF-008 Check

```
Role: you assist the Account Executive at OmniCapital. Use case: Account Research Briefer (AIU-OCF-02). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: write to the account record. Uses supplied records only; marks anything unsure.

Human check: Account Executive reviews the output before any use.

### PR-OCF-009 Explain a result

```
Role: you assist the Account Executive at OmniCapital. Use case: Account Research Briefer (AIU-OCF-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: write to the account record. Uses supplied records only; marks anything unsure.

Human check: Account Executive reviews the output before any use.

### PR-OCF-010 Escalate

```
Role: you assist the Account Executive at OmniCapital. Use case: Account Research Briefer (AIU-OCF-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: write to the account record. Uses supplied records only; marks anything unsure.

Human check: Account Executive reviews the output before any use.

## AIU-OCF-03 Opportunity Risk Monitor (Monitor)

Owner: Sales Manager (OCF-R02). Flags opportunities with no next step, long idle time or a changed close date.

### PR-OCF-011 Explain

```
Role: you assist the Sales Manager at OmniCapital. Use case: Opportunity Risk Monitor (AIU-OCF-03). Explain in plain words what this use case does for wealth and insurance clients, and list what it must never do.
```

Guardrail: Never: change a stage or close date. Read-only; flags go to the manager.

Human check: Sales Manager reviews the output before any use.

### PR-OCF-012 Draft

```
Role: you assist the Sales Manager at OmniCapital. Use case: Opportunity Risk Monitor (AIU-OCF-03). Using only the approved inputs below, draft the output for retail banking customers about savings and deposit offers. Mark anything you are unsure of.
```

Guardrail: Never: change a stage or close date. Read-only; flags go to the manager.

Human check: Sales Manager reviews the output before any use.

### PR-OCF-013 Check

```
Role: you assist the Sales Manager at OmniCapital. Use case: Opportunity Risk Monitor (AIU-OCF-03). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: change a stage or close date. Read-only; flags go to the manager.

Human check: Sales Manager reviews the output before any use.

### PR-OCF-014 Explain a result

```
Role: you assist the Sales Manager at OmniCapital. Use case: Opportunity Risk Monitor (AIU-OCF-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a stage or close date. Read-only; flags go to the manager.

Human check: Sales Manager reviews the output before any use.

### PR-OCF-015 Escalate

```
Role: you assist the Sales Manager at OmniCapital. Use case: Opportunity Risk Monitor (AIU-OCF-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a stage or close date. Read-only; flags go to the manager.

Human check: Sales Manager reviews the output before any use.

## AIU-OCF-04 Forecast Narrator (Draft)

Owner: Sales Finance and Forecast Analyst (OCF-R07). Drafts a plain reading of forecast changes, labelling scenario and measured figures.

### PR-OCF-016 Explain

```
Role: you assist the Sales Finance and Forecast Analyst at OmniCapital. Use case: Forecast Narrator (AIU-OCF-04). Explain in plain words what this use case does for small-business account holders, and list what it must never do.
```

Guardrail: Never: publish or change a forecast. Uses supplied figures only; an analyst checks before use.

Human check: Sales Finance and Forecast Analyst reviews the output before any use.

### PR-OCF-017 Draft

```
Role: you assist the Sales Finance and Forecast Analyst at OmniCapital. Use case: Forecast Narrator (AIU-OCF-04). Using only the approved inputs below, draft the output for wealth and insurance clients about insurance renewal and cover reviews. Mark anything you are unsure of.
```

Guardrail: Never: publish or change a forecast. Uses supplied figures only; an analyst checks before use.

Human check: Sales Finance and Forecast Analyst reviews the output before any use.

### PR-OCF-018 Check

```
Role: you assist the Sales Finance and Forecast Analyst at OmniCapital. Use case: Forecast Narrator (AIU-OCF-04). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: publish or change a forecast. Uses supplied figures only; an analyst checks before use.

Human check: Sales Finance and Forecast Analyst reviews the output before any use.

### PR-OCF-019 Explain a result

```
Role: you assist the Sales Finance and Forecast Analyst at OmniCapital. Use case: Forecast Narrator (AIU-OCF-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or change a forecast. Uses supplied figures only; an analyst checks before use.

Human check: Sales Finance and Forecast Analyst reviews the output before any use.

### PR-OCF-020 Escalate

```
Role: you assist the Sales Finance and Forecast Analyst at OmniCapital. Use case: Forecast Narrator (AIU-OCF-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or change a forecast. Uses supplied figures only; an analyst checks before use.

Human check: Sales Finance and Forecast Analyst reviews the output before any use.

## AIU-OCF-05 Next-Best-Action Recommender (Recommend)

Owner: AI Forecast and Next-Best-Action Steward (OCF-A02). Proposes a next step with its reason for a seller to accept, change or dismiss.

### PR-OCF-021 Explain

```
Role: you assist the AI Forecast and Next-Best-Action Steward at OmniCapital. Use case: Next-Best-Action Recommender (AIU-OCF-05). Explain in plain words what this use case does for retail banking customers, and list what it must never do.
```

Guardrail: Never: send a message or commit an offer. Stays within allowed products, prices and contact rules; every suggestion is logged.

Human check: AI Forecast and Next-Best-Action Steward reviews the output before any use.

### PR-OCF-022 Draft

```
Role: you assist the AI Forecast and Next-Best-Action Steward at OmniCapital. Use case: Next-Best-Action Recommender (AIU-OCF-05). Using only the approved inputs below, draft the output for small-business account holders about card and payment features. Mark anything you are unsure of.
```

Guardrail: Never: send a message or commit an offer. Stays within allowed products, prices and contact rules; every suggestion is logged.

Human check: AI Forecast and Next-Best-Action Steward reviews the output before any use.

### PR-OCF-023 Check

```
Role: you assist the AI Forecast and Next-Best-Action Steward at OmniCapital. Use case: Next-Best-Action Recommender (AIU-OCF-05). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: send a message or commit an offer. Stays within allowed products, prices and contact rules; every suggestion is logged.

Human check: AI Forecast and Next-Best-Action Steward reviews the output before any use.

### PR-OCF-024 Explain a result

```
Role: you assist the AI Forecast and Next-Best-Action Steward at OmniCapital. Use case: Next-Best-Action Recommender (AIU-OCF-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a message or commit an offer. Stays within allowed products, prices and contact rules; every suggestion is logged.

Human check: AI Forecast and Next-Best-Action Steward reviews the output before any use.

### PR-OCF-025 Escalate

```
Role: you assist the AI Forecast and Next-Best-Action Steward at OmniCapital. Use case: Next-Best-Action Recommender (AIU-OCF-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message or commit an offer. Stays within allowed products, prices and contact rules; every suggestion is logged.

Human check: AI Forecast and Next-Best-Action Steward reviews the output before any use.

## AIU-OCF-06 Quote Draft Assistant (Draft)

Owner: Pricing and Quote Desk Lead (OCF-R06). Drafts a quote from approved products and prices for review.

### PR-OCF-026 Explain

```
Role: you assist the Pricing and Quote Desk Lead at OmniCapital. Use case: Quote Draft Assistant (AIU-OCF-06). Explain in plain words what this use case does for wealth and insurance clients, and list what it must never do.
```

Guardrail: Never: send a quote or approve a discount. Uses the price book only; a reviewer approves.

Human check: Pricing and Quote Desk Lead reviews the output before any use.

### PR-OCF-027 Draft

```
Role: you assist the Pricing and Quote Desk Lead at OmniCapital. Use case: Quote Draft Assistant (AIU-OCF-06). Using only the approved inputs below, draft the output for retail banking customers about savings and deposit offers. Mark anything you are unsure of.
```

Guardrail: Never: send a quote or approve a discount. Uses the price book only; a reviewer approves.

Human check: Pricing and Quote Desk Lead reviews the output before any use.

### PR-OCF-028 Check

```
Role: you assist the Pricing and Quote Desk Lead at OmniCapital. Use case: Quote Draft Assistant (AIU-OCF-06). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: send a quote or approve a discount. Uses the price book only; a reviewer approves.

Human check: Pricing and Quote Desk Lead reviews the output before any use.

### PR-OCF-029 Explain a result

```
Role: you assist the Pricing and Quote Desk Lead at OmniCapital. Use case: Quote Draft Assistant (AIU-OCF-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a quote or approve a discount. Uses the price book only; a reviewer approves.

Human check: Pricing and Quote Desk Lead reviews the output before any use.

### PR-OCF-030 Escalate

```
Role: you assist the Pricing and Quote Desk Lead at OmniCapital. Use case: Quote Draft Assistant (AIU-OCF-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a quote or approve a discount. Uses the price book only; a reviewer approves.

Human check: Pricing and Quote Desk Lead reviews the output before any use.

## AIU-OCF-07 Discount Guardrail Checker (Recommend)

Owner: AI Quote Assistant Reviewer (OCF-A03). Checks a discount request against limits and shows the margin effect.

### PR-OCF-031 Explain

```
Role: you assist the AI Quote Assistant Reviewer at OmniCapital. Use case: Discount Guardrail Checker (AIU-OCF-07). Explain in plain words what this use case does for small-business account holders, and list what it must never do.
```

Guardrail: Never: approve or reject a discount. Reads quote and margin data; the approver decides.

Human check: AI Quote Assistant Reviewer reviews the output before any use.

### PR-OCF-032 Draft

```
Role: you assist the AI Quote Assistant Reviewer at OmniCapital. Use case: Discount Guardrail Checker (AIU-OCF-07). Using only the approved inputs below, draft the output for wealth and insurance clients about insurance renewal and cover reviews. Mark anything you are unsure of.
```

Guardrail: Never: approve or reject a discount. Reads quote and margin data; the approver decides.

Human check: AI Quote Assistant Reviewer reviews the output before any use.

### PR-OCF-033 Check

```
Role: you assist the AI Quote Assistant Reviewer at OmniCapital. Use case: Discount Guardrail Checker (AIU-OCF-07). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: approve or reject a discount. Reads quote and margin data; the approver decides.

Human check: AI Quote Assistant Reviewer reviews the output before any use.

### PR-OCF-034 Explain a result

```
Role: you assist the AI Quote Assistant Reviewer at OmniCapital. Use case: Discount Guardrail Checker (AIU-OCF-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve or reject a discount. Reads quote and margin data; the approver decides.

Human check: AI Quote Assistant Reviewer reviews the output before any use.

### PR-OCF-035 Escalate

```
Role: you assist the AI Quote Assistant Reviewer at OmniCapital. Use case: Discount Guardrail Checker (AIU-OCF-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve or reject a discount. Reads quote and margin data; the approver decides.

Human check: AI Quote Assistant Reviewer reviews the output before any use.

## AIU-OCF-08 Order Hand-off Checker (Monitor)

Owner: Integration Lead for Order Hand-off (OCF-R10). Watches quote-to-order hand-offs for differences in price, terms or products.

### PR-OCF-036 Explain

```
Role: you assist the Integration Lead for Order Hand-off at OmniCapital. Use case: Order Hand-off Checker (AIU-OCF-08). Explain in plain words what this use case does for retail banking customers, and list what it must never do.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order Hand-off reviews the output before any use.

### PR-OCF-037 Draft

```
Role: you assist the Integration Lead for Order Hand-off at OmniCapital. Use case: Order Hand-off Checker (AIU-OCF-08). Using only the approved inputs below, draft the output for small-business account holders about card and payment features. Mark anything you are unsure of.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order Hand-off reviews the output before any use.

### PR-OCF-038 Check

```
Role: you assist the Integration Lead for Order Hand-off at OmniCapital. Use case: Order Hand-off Checker (AIU-OCF-08). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order Hand-off reviews the output before any use.

### PR-OCF-039 Explain a result

```
Role: you assist the Integration Lead for Order Hand-off at OmniCapital. Use case: Order Hand-off Checker (AIU-OCF-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order Hand-off reviews the output before any use.

### PR-OCF-040 Escalate

```
Role: you assist the Integration Lead for Order Hand-off at OmniCapital. Use case: Order Hand-off Checker (AIU-OCF-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order Hand-off reviews the output before any use.

## AIU-OCF-09 Meeting Prep Assistant (Draft)

Owner: Account Executive (OCF-R03). Drafts a meeting brief from account history, open quotes and open cases.

### PR-OCF-041 Explain

```
Role: you assist the Account Executive at OmniCapital. Use case: Meeting Prep Assistant (AIU-OCF-09). Explain in plain words what this use case does for wealth and insurance clients, and list what it must never do.
```

Guardrail: Never: contact the customer. Uses supplied records only; the seller reviews.

Human check: Account Executive reviews the output before any use.

### PR-OCF-042 Draft

```
Role: you assist the Account Executive at OmniCapital. Use case: Meeting Prep Assistant (AIU-OCF-09). Using only the approved inputs below, draft the output for retail banking customers about savings and deposit offers. Mark anything you are unsure of.
```

Guardrail: Never: contact the customer. Uses supplied records only; the seller reviews.

Human check: Account Executive reviews the output before any use.

### PR-OCF-043 Check

```
Role: you assist the Account Executive at OmniCapital. Use case: Meeting Prep Assistant (AIU-OCF-09). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: contact the customer. Uses supplied records only; the seller reviews.

Human check: Account Executive reviews the output before any use.

### PR-OCF-044 Explain a result

```
Role: you assist the Account Executive at OmniCapital. Use case: Meeting Prep Assistant (AIU-OCF-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: contact the customer. Uses supplied records only; the seller reviews.

Human check: Account Executive reviews the output before any use.

### PR-OCF-045 Escalate

```
Role: you assist the Account Executive at OmniCapital. Use case: Meeting Prep Assistant (AIU-OCF-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact the customer. Uses supplied records only; the seller reviews.

Human check: Account Executive reviews the output before any use.

## AIU-OCF-10 Territory Balance Analyst (Recommend)

Owner: Territory and Quota Planner (OCF-R05). Compares territories for balance and suggests changes with the reason.

### PR-OCF-046 Explain

```
Role: you assist the Territory and Quota Planner at OmniCapital. Use case: Territory Balance Analyst (AIU-OCF-10). Explain in plain words what this use case does for small-business account holders, and list what it must never do.
```

Guardrail: Never: reassign accounts. Suggestions only; the planner decides.

Human check: Territory and Quota Planner reviews the output before any use.

### PR-OCF-047 Draft

```
Role: you assist the Territory and Quota Planner at OmniCapital. Use case: Territory Balance Analyst (AIU-OCF-10). Using only the approved inputs below, draft the output for wealth and insurance clients about insurance renewal and cover reviews. Mark anything you are unsure of.
```

Guardrail: Never: reassign accounts. Suggestions only; the planner decides.

Human check: Territory and Quota Planner reviews the output before any use.

### PR-OCF-048 Check

```
Role: you assist the Territory and Quota Planner at OmniCapital. Use case: Territory Balance Analyst (AIU-OCF-10). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: reassign accounts. Suggestions only; the planner decides.

Human check: Territory and Quota Planner reviews the output before any use.

### PR-OCF-049 Explain a result

```
Role: you assist the Territory and Quota Planner at OmniCapital. Use case: Territory Balance Analyst (AIU-OCF-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reassign accounts. Suggestions only; the planner decides.

Human check: Territory and Quota Planner reviews the output before any use.

### PR-OCF-050 Escalate

```
Role: you assist the Territory and Quota Planner at OmniCapital. Use case: Territory Balance Analyst (AIU-OCF-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reassign accounts. Suggestions only; the planner decides.

Human check: Territory and Quota Planner reviews the output before any use.

## AIU-OCF-11 Data Hygiene Monitor (Monitor)

Owner: CRM Administrator (OCF-R09). Tracks duplicates, missing owners and stale records and reports the trend.

### PR-OCF-051 Explain

```
Role: you assist the CRM Administrator at OmniCapital. Use case: Data Hygiene Monitor (AIU-OCF-11). Explain in plain words what this use case does for retail banking customers, and list what it must never do.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: CRM Administrator reviews the output before any use.

### PR-OCF-052 Draft

```
Role: you assist the CRM Administrator at OmniCapital. Use case: Data Hygiene Monitor (AIU-OCF-11). Using only the approved inputs below, draft the output for small-business account holders about card and payment features. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: CRM Administrator reviews the output before any use.

### PR-OCF-053 Check

```
Role: you assist the CRM Administrator at OmniCapital. Use case: Data Hygiene Monitor (AIU-OCF-11). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: CRM Administrator reviews the output before any use.

### PR-OCF-054 Explain a result

```
Role: you assist the CRM Administrator at OmniCapital. Use case: Data Hygiene Monitor (AIU-OCF-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: CRM Administrator reviews the output before any use.

### PR-OCF-055 Escalate

```
Role: you assist the CRM Administrator at OmniCapital. Use case: Data Hygiene Monitor (AIU-OCF-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: CRM Administrator reviews the output before any use.

## AIU-OCF-12 Fairness and Scoring Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OCF-A05). Checks whether scores and routing treat account groups unevenly and reports findings.

### PR-OCF-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Fairness and Scoring Auditor (AIU-OCF-12). Explain in plain words what this use case does for wealth and insurance clients, and list what it must never do.
```

Guardrail: Never: change a score or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Fairness and Scoring Auditor (AIU-OCF-12). Using only the approved inputs below, draft the output for retail banking customers about savings and deposit offers. Mark anything you are unsure of.
```

Guardrail: Never: change a score or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Fairness and Scoring Auditor (AIU-OCF-12). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: change a score or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Fairness and Scoring Auditor (AIU-OCF-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a score or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCF-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniCapital. Use case: Fairness and Scoring Auditor (AIU-OCF-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a score or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
