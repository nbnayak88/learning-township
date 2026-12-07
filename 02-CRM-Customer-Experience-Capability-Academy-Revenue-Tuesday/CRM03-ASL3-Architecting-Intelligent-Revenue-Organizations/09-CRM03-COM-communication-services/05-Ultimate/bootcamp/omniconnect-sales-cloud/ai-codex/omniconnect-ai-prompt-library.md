# OmniConnect AI prompt library (CRM03)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OCN-01 Lead Triage Assistant (Recommend)

Owner: Sales Development Representative (OCN-R04). Suggests a priority and a route for each new lead, with the reason, for a person to accept or change.

### PR-OCN-001 Explain

```
Role: you assist the Sales Development Representative at OmniConnect. Use case: Lead Triage Assistant (AIU-OCN-01). Explain in plain words what this use case does for fixed broadband households, and list what it must never do.
```

Guardrail: Never: reject, delete or contact a lead. Reads lead fields with a recorded purpose; contact rules in the sector rule apply.

Human check: Sales Development Representative reviews the output before any use.

### PR-OCN-002 Draft

```
Role: you assist the Sales Development Representative at OmniConnect. Use case: Lead Triage Assistant (AIU-OCN-01). Using only the approved inputs below, draft the output for enterprise connectivity and media advertisers about device and bundle promotions. Mark anything you are unsure of.
```

Guardrail: Never: reject, delete or contact a lead. Reads lead fields with a recorded purpose; contact rules in the sector rule apply.

Human check: Sales Development Representative reviews the output before any use.

### PR-OCN-003 Check

```
Role: you assist the Sales Development Representative at OmniConnect. Use case: Lead Triage Assistant (AIU-OCN-01). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: reject, delete or contact a lead. Reads lead fields with a recorded purpose; contact rules in the sector rule apply.

Human check: Sales Development Representative reviews the output before any use.

### PR-OCN-004 Explain a result

```
Role: you assist the Sales Development Representative at OmniConnect. Use case: Lead Triage Assistant (AIU-OCN-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reject, delete or contact a lead. Reads lead fields with a recorded purpose; contact rules in the sector rule apply.

Human check: Sales Development Representative reviews the output before any use.

### PR-OCN-005 Escalate

```
Role: you assist the Sales Development Representative at OmniConnect. Use case: Lead Triage Assistant (AIU-OCN-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reject, delete or contact a lead. Reads lead fields with a recorded purpose; contact rules in the sector rule apply.

Human check: Sales Development Representative reviews the output before any use.

## AIU-OCN-02 Account Research Briefer (Draft)

Owner: Account Executive (OCN-R03). Drafts a short account brief from approved records for the seller to check.

### PR-OCN-006 Explain

```
Role: you assist the Account Executive at OmniConnect. Use case: Account Research Briefer (AIU-OCN-02). Explain in plain words what this use case does for mobile and 5G subscribers, and list what it must never do.
```

Guardrail: Never: write to the account record. Uses supplied records only; marks anything unsure.

Human check: Account Executive reviews the output before any use.

### PR-OCN-007 Draft

```
Role: you assist the Account Executive at OmniConnect. Use case: Account Research Briefer (AIU-OCN-02). Using only the approved inputs below, draft the output for fixed broadband households about retention and churn-save offers. Mark anything you are unsure of.
```

Guardrail: Never: write to the account record. Uses supplied records only; marks anything unsure.

Human check: Account Executive reviews the output before any use.

### PR-OCN-008 Check

```
Role: you assist the Account Executive at OmniConnect. Use case: Account Research Briefer (AIU-OCN-02). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: write to the account record. Uses supplied records only; marks anything unsure.

Human check: Account Executive reviews the output before any use.

### PR-OCN-009 Explain a result

```
Role: you assist the Account Executive at OmniConnect. Use case: Account Research Briefer (AIU-OCN-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: write to the account record. Uses supplied records only; marks anything unsure.

Human check: Account Executive reviews the output before any use.

### PR-OCN-010 Escalate

```
Role: you assist the Account Executive at OmniConnect. Use case: Account Research Briefer (AIU-OCN-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: write to the account record. Uses supplied records only; marks anything unsure.

Human check: Account Executive reviews the output before any use.

## AIU-OCN-03 Opportunity Risk Monitor (Monitor)

Owner: Sales Manager (OCN-R02). Flags opportunities with no next step, long idle time or a changed close date.

### PR-OCN-011 Explain

```
Role: you assist the Sales Manager at OmniConnect. Use case: Opportunity Risk Monitor (AIU-OCN-03). Explain in plain words what this use case does for enterprise connectivity and media advertisers, and list what it must never do.
```

Guardrail: Never: change a stage or close date. Read-only; flags go to the manager.

Human check: Sales Manager reviews the output before any use.

### PR-OCN-012 Draft

```
Role: you assist the Sales Manager at OmniConnect. Use case: Opportunity Risk Monitor (AIU-OCN-03). Using only the approved inputs below, draft the output for mobile and 5G subscribers about plan upgrade offers. Mark anything you are unsure of.
```

Guardrail: Never: change a stage or close date. Read-only; flags go to the manager.

Human check: Sales Manager reviews the output before any use.

### PR-OCN-013 Check

```
Role: you assist the Sales Manager at OmniConnect. Use case: Opportunity Risk Monitor (AIU-OCN-03). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: change a stage or close date. Read-only; flags go to the manager.

Human check: Sales Manager reviews the output before any use.

### PR-OCN-014 Explain a result

```
Role: you assist the Sales Manager at OmniConnect. Use case: Opportunity Risk Monitor (AIU-OCN-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a stage or close date. Read-only; flags go to the manager.

Human check: Sales Manager reviews the output before any use.

### PR-OCN-015 Escalate

```
Role: you assist the Sales Manager at OmniConnect. Use case: Opportunity Risk Monitor (AIU-OCN-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a stage or close date. Read-only; flags go to the manager.

Human check: Sales Manager reviews the output before any use.

## AIU-OCN-04 Forecast Narrator (Draft)

Owner: Sales Finance and Forecast Analyst (OCN-R07). Drafts a plain reading of forecast changes, labelling scenario and measured figures.

### PR-OCN-016 Explain

```
Role: you assist the Sales Finance and Forecast Analyst at OmniConnect. Use case: Forecast Narrator (AIU-OCN-04). Explain in plain words what this use case does for fixed broadband households, and list what it must never do.
```

Guardrail: Never: publish or change a forecast. Uses supplied figures only; an analyst checks before use.

Human check: Sales Finance and Forecast Analyst reviews the output before any use.

### PR-OCN-017 Draft

```
Role: you assist the Sales Finance and Forecast Analyst at OmniConnect. Use case: Forecast Narrator (AIU-OCN-04). Using only the approved inputs below, draft the output for enterprise connectivity and media advertisers about device and bundle promotions. Mark anything you are unsure of.
```

Guardrail: Never: publish or change a forecast. Uses supplied figures only; an analyst checks before use.

Human check: Sales Finance and Forecast Analyst reviews the output before any use.

### PR-OCN-018 Check

```
Role: you assist the Sales Finance and Forecast Analyst at OmniConnect. Use case: Forecast Narrator (AIU-OCN-04). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: publish or change a forecast. Uses supplied figures only; an analyst checks before use.

Human check: Sales Finance and Forecast Analyst reviews the output before any use.

### PR-OCN-019 Explain a result

```
Role: you assist the Sales Finance and Forecast Analyst at OmniConnect. Use case: Forecast Narrator (AIU-OCN-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or change a forecast. Uses supplied figures only; an analyst checks before use.

Human check: Sales Finance and Forecast Analyst reviews the output before any use.

### PR-OCN-020 Escalate

```
Role: you assist the Sales Finance and Forecast Analyst at OmniConnect. Use case: Forecast Narrator (AIU-OCN-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or change a forecast. Uses supplied figures only; an analyst checks before use.

Human check: Sales Finance and Forecast Analyst reviews the output before any use.

## AIU-OCN-05 Next-Best-Action Recommender (Recommend)

Owner: AI Forecast and Next-Best-Action Steward (OCN-A02). Proposes a next step with its reason for a seller to accept, change or dismiss.

### PR-OCN-021 Explain

```
Role: you assist the AI Forecast and Next-Best-Action Steward at OmniConnect. Use case: Next-Best-Action Recommender (AIU-OCN-05). Explain in plain words what this use case does for mobile and 5G subscribers, and list what it must never do.
```

Guardrail: Never: send a message or commit an offer. Stays within allowed products, prices and contact rules; every suggestion is logged.

Human check: AI Forecast and Next-Best-Action Steward reviews the output before any use.

### PR-OCN-022 Draft

```
Role: you assist the AI Forecast and Next-Best-Action Steward at OmniConnect. Use case: Next-Best-Action Recommender (AIU-OCN-05). Using only the approved inputs below, draft the output for fixed broadband households about retention and churn-save offers. Mark anything you are unsure of.
```

Guardrail: Never: send a message or commit an offer. Stays within allowed products, prices and contact rules; every suggestion is logged.

Human check: AI Forecast and Next-Best-Action Steward reviews the output before any use.

### PR-OCN-023 Check

```
Role: you assist the AI Forecast and Next-Best-Action Steward at OmniConnect. Use case: Next-Best-Action Recommender (AIU-OCN-05). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: send a message or commit an offer. Stays within allowed products, prices and contact rules; every suggestion is logged.

Human check: AI Forecast and Next-Best-Action Steward reviews the output before any use.

### PR-OCN-024 Explain a result

```
Role: you assist the AI Forecast and Next-Best-Action Steward at OmniConnect. Use case: Next-Best-Action Recommender (AIU-OCN-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a message or commit an offer. Stays within allowed products, prices and contact rules; every suggestion is logged.

Human check: AI Forecast and Next-Best-Action Steward reviews the output before any use.

### PR-OCN-025 Escalate

```
Role: you assist the AI Forecast and Next-Best-Action Steward at OmniConnect. Use case: Next-Best-Action Recommender (AIU-OCN-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message or commit an offer. Stays within allowed products, prices and contact rules; every suggestion is logged.

Human check: AI Forecast and Next-Best-Action Steward reviews the output before any use.

## AIU-OCN-06 Quote Draft Assistant (Draft)

Owner: Pricing and Quote Desk Lead (OCN-R06). Drafts a quote from approved products and prices for review.

### PR-OCN-026 Explain

```
Role: you assist the Pricing and Quote Desk Lead at OmniConnect. Use case: Quote Draft Assistant (AIU-OCN-06). Explain in plain words what this use case does for enterprise connectivity and media advertisers, and list what it must never do.
```

Guardrail: Never: send a quote or approve a discount. Uses the price book only; a reviewer approves.

Human check: Pricing and Quote Desk Lead reviews the output before any use.

### PR-OCN-027 Draft

```
Role: you assist the Pricing and Quote Desk Lead at OmniConnect. Use case: Quote Draft Assistant (AIU-OCN-06). Using only the approved inputs below, draft the output for mobile and 5G subscribers about plan upgrade offers. Mark anything you are unsure of.
```

Guardrail: Never: send a quote or approve a discount. Uses the price book only; a reviewer approves.

Human check: Pricing and Quote Desk Lead reviews the output before any use.

### PR-OCN-028 Check

```
Role: you assist the Pricing and Quote Desk Lead at OmniConnect. Use case: Quote Draft Assistant (AIU-OCN-06). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: send a quote or approve a discount. Uses the price book only; a reviewer approves.

Human check: Pricing and Quote Desk Lead reviews the output before any use.

### PR-OCN-029 Explain a result

```
Role: you assist the Pricing and Quote Desk Lead at OmniConnect. Use case: Quote Draft Assistant (AIU-OCN-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a quote or approve a discount. Uses the price book only; a reviewer approves.

Human check: Pricing and Quote Desk Lead reviews the output before any use.

### PR-OCN-030 Escalate

```
Role: you assist the Pricing and Quote Desk Lead at OmniConnect. Use case: Quote Draft Assistant (AIU-OCN-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a quote or approve a discount. Uses the price book only; a reviewer approves.

Human check: Pricing and Quote Desk Lead reviews the output before any use.

## AIU-OCN-07 Discount Guardrail Checker (Recommend)

Owner: AI Quote Assistant Reviewer (OCN-A03). Checks a discount request against limits and shows the margin effect.

### PR-OCN-031 Explain

```
Role: you assist the AI Quote Assistant Reviewer at OmniConnect. Use case: Discount Guardrail Checker (AIU-OCN-07). Explain in plain words what this use case does for fixed broadband households, and list what it must never do.
```

Guardrail: Never: approve or reject a discount. Reads quote and margin data; the approver decides.

Human check: AI Quote Assistant Reviewer reviews the output before any use.

### PR-OCN-032 Draft

```
Role: you assist the AI Quote Assistant Reviewer at OmniConnect. Use case: Discount Guardrail Checker (AIU-OCN-07). Using only the approved inputs below, draft the output for enterprise connectivity and media advertisers about device and bundle promotions. Mark anything you are unsure of.
```

Guardrail: Never: approve or reject a discount. Reads quote and margin data; the approver decides.

Human check: AI Quote Assistant Reviewer reviews the output before any use.

### PR-OCN-033 Check

```
Role: you assist the AI Quote Assistant Reviewer at OmniConnect. Use case: Discount Guardrail Checker (AIU-OCN-07). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: approve or reject a discount. Reads quote and margin data; the approver decides.

Human check: AI Quote Assistant Reviewer reviews the output before any use.

### PR-OCN-034 Explain a result

```
Role: you assist the AI Quote Assistant Reviewer at OmniConnect. Use case: Discount Guardrail Checker (AIU-OCN-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve or reject a discount. Reads quote and margin data; the approver decides.

Human check: AI Quote Assistant Reviewer reviews the output before any use.

### PR-OCN-035 Escalate

```
Role: you assist the AI Quote Assistant Reviewer at OmniConnect. Use case: Discount Guardrail Checker (AIU-OCN-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve or reject a discount. Reads quote and margin data; the approver decides.

Human check: AI Quote Assistant Reviewer reviews the output before any use.

## AIU-OCN-08 Order Hand-off Checker (Monitor)

Owner: Integration Lead for Order Hand-off (OCN-R10). Watches quote-to-order hand-offs for differences in price, terms or products.

### PR-OCN-036 Explain

```
Role: you assist the Integration Lead for Order Hand-off at OmniConnect. Use case: Order Hand-off Checker (AIU-OCN-08). Explain in plain words what this use case does for mobile and 5G subscribers, and list what it must never do.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order Hand-off reviews the output before any use.

### PR-OCN-037 Draft

```
Role: you assist the Integration Lead for Order Hand-off at OmniConnect. Use case: Order Hand-off Checker (AIU-OCN-08). Using only the approved inputs below, draft the output for fixed broadband households about retention and churn-save offers. Mark anything you are unsure of.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order Hand-off reviews the output before any use.

### PR-OCN-038 Check

```
Role: you assist the Integration Lead for Order Hand-off at OmniConnect. Use case: Order Hand-off Checker (AIU-OCN-08). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order Hand-off reviews the output before any use.

### PR-OCN-039 Explain a result

```
Role: you assist the Integration Lead for Order Hand-off at OmniConnect. Use case: Order Hand-off Checker (AIU-OCN-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order Hand-off reviews the output before any use.

### PR-OCN-040 Escalate

```
Role: you assist the Integration Lead for Order Hand-off at OmniConnect. Use case: Order Hand-off Checker (AIU-OCN-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order Hand-off reviews the output before any use.

## AIU-OCN-09 Meeting Prep Assistant (Draft)

Owner: Account Executive (OCN-R03). Drafts a meeting brief from account history, open quotes and open cases.

### PR-OCN-041 Explain

```
Role: you assist the Account Executive at OmniConnect. Use case: Meeting Prep Assistant (AIU-OCN-09). Explain in plain words what this use case does for enterprise connectivity and media advertisers, and list what it must never do.
```

Guardrail: Never: contact the customer. Uses supplied records only; the seller reviews.

Human check: Account Executive reviews the output before any use.

### PR-OCN-042 Draft

```
Role: you assist the Account Executive at OmniConnect. Use case: Meeting Prep Assistant (AIU-OCN-09). Using only the approved inputs below, draft the output for mobile and 5G subscribers about plan upgrade offers. Mark anything you are unsure of.
```

Guardrail: Never: contact the customer. Uses supplied records only; the seller reviews.

Human check: Account Executive reviews the output before any use.

### PR-OCN-043 Check

```
Role: you assist the Account Executive at OmniConnect. Use case: Meeting Prep Assistant (AIU-OCN-09). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: contact the customer. Uses supplied records only; the seller reviews.

Human check: Account Executive reviews the output before any use.

### PR-OCN-044 Explain a result

```
Role: you assist the Account Executive at OmniConnect. Use case: Meeting Prep Assistant (AIU-OCN-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: contact the customer. Uses supplied records only; the seller reviews.

Human check: Account Executive reviews the output before any use.

### PR-OCN-045 Escalate

```
Role: you assist the Account Executive at OmniConnect. Use case: Meeting Prep Assistant (AIU-OCN-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact the customer. Uses supplied records only; the seller reviews.

Human check: Account Executive reviews the output before any use.

## AIU-OCN-10 Territory Balance Analyst (Recommend)

Owner: Territory and Quota Planner (OCN-R05). Compares territories for balance and suggests changes with the reason.

### PR-OCN-046 Explain

```
Role: you assist the Territory and Quota Planner at OmniConnect. Use case: Territory Balance Analyst (AIU-OCN-10). Explain in plain words what this use case does for fixed broadband households, and list what it must never do.
```

Guardrail: Never: reassign accounts. Suggestions only; the planner decides.

Human check: Territory and Quota Planner reviews the output before any use.

### PR-OCN-047 Draft

```
Role: you assist the Territory and Quota Planner at OmniConnect. Use case: Territory Balance Analyst (AIU-OCN-10). Using only the approved inputs below, draft the output for enterprise connectivity and media advertisers about device and bundle promotions. Mark anything you are unsure of.
```

Guardrail: Never: reassign accounts. Suggestions only; the planner decides.

Human check: Territory and Quota Planner reviews the output before any use.

### PR-OCN-048 Check

```
Role: you assist the Territory and Quota Planner at OmniConnect. Use case: Territory Balance Analyst (AIU-OCN-10). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: reassign accounts. Suggestions only; the planner decides.

Human check: Territory and Quota Planner reviews the output before any use.

### PR-OCN-049 Explain a result

```
Role: you assist the Territory and Quota Planner at OmniConnect. Use case: Territory Balance Analyst (AIU-OCN-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reassign accounts. Suggestions only; the planner decides.

Human check: Territory and Quota Planner reviews the output before any use.

### PR-OCN-050 Escalate

```
Role: you assist the Territory and Quota Planner at OmniConnect. Use case: Territory Balance Analyst (AIU-OCN-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reassign accounts. Suggestions only; the planner decides.

Human check: Territory and Quota Planner reviews the output before any use.

## AIU-OCN-11 Data Hygiene Monitor (Monitor)

Owner: CRM Administrator (OCN-R09). Tracks duplicates, missing owners and stale records and reports the trend.

### PR-OCN-051 Explain

```
Role: you assist the CRM Administrator at OmniConnect. Use case: Data Hygiene Monitor (AIU-OCN-11). Explain in plain words what this use case does for mobile and 5G subscribers, and list what it must never do.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: CRM Administrator reviews the output before any use.

### PR-OCN-052 Draft

```
Role: you assist the CRM Administrator at OmniConnect. Use case: Data Hygiene Monitor (AIU-OCN-11). Using only the approved inputs below, draft the output for fixed broadband households about retention and churn-save offers. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: CRM Administrator reviews the output before any use.

### PR-OCN-053 Check

```
Role: you assist the CRM Administrator at OmniConnect. Use case: Data Hygiene Monitor (AIU-OCN-11). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: CRM Administrator reviews the output before any use.

### PR-OCN-054 Explain a result

```
Role: you assist the CRM Administrator at OmniConnect. Use case: Data Hygiene Monitor (AIU-OCN-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: CRM Administrator reviews the output before any use.

### PR-OCN-055 Escalate

```
Role: you assist the CRM Administrator at OmniConnect. Use case: Data Hygiene Monitor (AIU-OCN-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: CRM Administrator reviews the output before any use.

## AIU-OCN-12 Fairness and Scoring Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OCN-A05). Checks whether scores and routing treat account groups unevenly and reports findings.

### PR-OCN-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Fairness and Scoring Auditor (AIU-OCN-12). Explain in plain words what this use case does for enterprise connectivity and media advertisers, and list what it must never do.
```

Guardrail: Never: change a score or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Fairness and Scoring Auditor (AIU-OCN-12). Using only the approved inputs below, draft the output for mobile and 5G subscribers about plan upgrade offers. Mark anything you are unsure of.
```

Guardrail: Never: change a score or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Fairness and Scoring Auditor (AIU-OCN-12). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: change a score or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Fairness and Scoring Auditor (AIU-OCN-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a score or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Fairness and Scoring Auditor (AIU-OCN-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a score or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
