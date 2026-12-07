# OmniVerse AI prompt library (CRM03)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVE-01 Lead Triage Assistant (Recommend)

Owner: Sales Development Representative (OVE-R04). Suggests a priority and a route for each new lead, with the reason, for a person to accept or change.

### PR-OVE-001 Explain

```
Role: you assist the Sales Development Representative at OmniVerse. Use case: Lead Triage Assistant (AIU-OVE-01). Explain in plain words what this use case does for commercial fuel-card fleet accounts, and list what it must never do.
```

Guardrail: Never: reject, delete or contact a lead. Reads lead fields with a recorded purpose; contact rules in the sector rule apply.

Human check: Sales Development Representative reviews the output before any use.

### PR-OVE-002 Draft

```
Role: you assist the Sales Development Representative at OmniVerse. Use case: Lead Triage Assistant (AIU-OVE-01). Using only the approved inputs below, draft the output for industrial power and gas customers about fuel-card loyalty rewards. Mark anything you are unsure of.
```

Guardrail: Never: reject, delete or contact a lead. Reads lead fields with a recorded purpose; contact rules in the sector rule apply.

Human check: Sales Development Representative reviews the output before any use.

### PR-OVE-003 Check

```
Role: you assist the Sales Development Representative at OmniVerse. Use case: Lead Triage Assistant (AIU-OVE-01). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: reject, delete or contact a lead. Reads lead fields with a recorded purpose; contact rules in the sector rule apply.

Human check: Sales Development Representative reviews the output before any use.

### PR-OVE-004 Explain a result

```
Role: you assist the Sales Development Representative at OmniVerse. Use case: Lead Triage Assistant (AIU-OVE-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reject, delete or contact a lead. Reads lead fields with a recorded purpose; contact rules in the sector rule apply.

Human check: Sales Development Representative reviews the output before any use.

### PR-OVE-005 Escalate

```
Role: you assist the Sales Development Representative at OmniVerse. Use case: Lead Triage Assistant (AIU-OVE-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reject, delete or contact a lead. Reads lead fields with a recorded purpose; contact rules in the sector rule apply.

Human check: Sales Development Representative reviews the output before any use.

## AIU-OVE-02 Account Research Briefer (Draft)

Owner: Account Executive (OVE-R03). Drafts a short account brief from approved records for the seller to check.

### PR-OVE-006 Explain

```
Role: you assist the Account Executive at OmniVerse. Use case: Account Research Briefer (AIU-OVE-02). Explain in plain words what this use case does for retail energy households, and list what it must never do.
```

Guardrail: Never: write to the account record. Uses supplied records only; marks anything unsure.

Human check: Account Executive reviews the output before any use.

### PR-OVE-007 Draft

```
Role: you assist the Account Executive at OmniVerse. Use case: Account Research Briefer (AIU-OVE-02). Using only the approved inputs below, draft the output for commercial fuel-card fleet accounts about EV charging subscriptions. Mark anything you are unsure of.
```

Guardrail: Never: write to the account record. Uses supplied records only; marks anything unsure.

Human check: Account Executive reviews the output before any use.

### PR-OVE-008 Check

```
Role: you assist the Account Executive at OmniVerse. Use case: Account Research Briefer (AIU-OVE-02). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: write to the account record. Uses supplied records only; marks anything unsure.

Human check: Account Executive reviews the output before any use.

### PR-OVE-009 Explain a result

```
Role: you assist the Account Executive at OmniVerse. Use case: Account Research Briefer (AIU-OVE-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: write to the account record. Uses supplied records only; marks anything unsure.

Human check: Account Executive reviews the output before any use.

### PR-OVE-010 Escalate

```
Role: you assist the Account Executive at OmniVerse. Use case: Account Research Briefer (AIU-OVE-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: write to the account record. Uses supplied records only; marks anything unsure.

Human check: Account Executive reviews the output before any use.

## AIU-OVE-03 Opportunity Risk Monitor (Monitor)

Owner: Sales Manager (OVE-R02). Flags opportunities with no next step, long idle time or a changed close date.

### PR-OVE-011 Explain

```
Role: you assist the Sales Manager at OmniVerse. Use case: Opportunity Risk Monitor (AIU-OVE-03). Explain in plain words what this use case does for industrial power and gas customers, and list what it must never do.
```

Guardrail: Never: change a stage or close date. Read-only; flags go to the manager.

Human check: Sales Manager reviews the output before any use.

### PR-OVE-012 Draft

```
Role: you assist the Sales Manager at OmniVerse. Use case: Opportunity Risk Monitor (AIU-OVE-03). Using only the approved inputs below, draft the output for retail energy households about dual-fuel plan upgrades. Mark anything you are unsure of.
```

Guardrail: Never: change a stage or close date. Read-only; flags go to the manager.

Human check: Sales Manager reviews the output before any use.

### PR-OVE-013 Check

```
Role: you assist the Sales Manager at OmniVerse. Use case: Opportunity Risk Monitor (AIU-OVE-03). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: change a stage or close date. Read-only; flags go to the manager.

Human check: Sales Manager reviews the output before any use.

### PR-OVE-014 Explain a result

```
Role: you assist the Sales Manager at OmniVerse. Use case: Opportunity Risk Monitor (AIU-OVE-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a stage or close date. Read-only; flags go to the manager.

Human check: Sales Manager reviews the output before any use.

### PR-OVE-015 Escalate

```
Role: you assist the Sales Manager at OmniVerse. Use case: Opportunity Risk Monitor (AIU-OVE-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a stage or close date. Read-only; flags go to the manager.

Human check: Sales Manager reviews the output before any use.

## AIU-OVE-04 Forecast Narrator (Draft)

Owner: Sales Finance and Forecast Analyst (OVE-R07). Drafts a plain reading of forecast changes, labelling scenario and measured figures.

### PR-OVE-016 Explain

```
Role: you assist the Sales Finance and Forecast Analyst at OmniVerse. Use case: Forecast Narrator (AIU-OVE-04). Explain in plain words what this use case does for commercial fuel-card fleet accounts, and list what it must never do.
```

Guardrail: Never: publish or change a forecast. Uses supplied figures only; an analyst checks before use.

Human check: Sales Finance and Forecast Analyst reviews the output before any use.

### PR-OVE-017 Draft

```
Role: you assist the Sales Finance and Forecast Analyst at OmniVerse. Use case: Forecast Narrator (AIU-OVE-04). Using only the approved inputs below, draft the output for industrial power and gas customers about fuel-card loyalty rewards. Mark anything you are unsure of.
```

Guardrail: Never: publish or change a forecast. Uses supplied figures only; an analyst checks before use.

Human check: Sales Finance and Forecast Analyst reviews the output before any use.

### PR-OVE-018 Check

```
Role: you assist the Sales Finance and Forecast Analyst at OmniVerse. Use case: Forecast Narrator (AIU-OVE-04). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: publish or change a forecast. Uses supplied figures only; an analyst checks before use.

Human check: Sales Finance and Forecast Analyst reviews the output before any use.

### PR-OVE-019 Explain a result

```
Role: you assist the Sales Finance and Forecast Analyst at OmniVerse. Use case: Forecast Narrator (AIU-OVE-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or change a forecast. Uses supplied figures only; an analyst checks before use.

Human check: Sales Finance and Forecast Analyst reviews the output before any use.

### PR-OVE-020 Escalate

```
Role: you assist the Sales Finance and Forecast Analyst at OmniVerse. Use case: Forecast Narrator (AIU-OVE-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or change a forecast. Uses supplied figures only; an analyst checks before use.

Human check: Sales Finance and Forecast Analyst reviews the output before any use.

## AIU-OVE-05 Next-Best-Action Recommender (Recommend)

Owner: AI Forecast and Next-Best-Action Steward (OVE-A02). Proposes a next step with its reason for a seller to accept, change or dismiss.

### PR-OVE-021 Explain

```
Role: you assist the AI Forecast and Next-Best-Action Steward at OmniVerse. Use case: Next-Best-Action Recommender (AIU-OVE-05). Explain in plain words what this use case does for retail energy households, and list what it must never do.
```

Guardrail: Never: send a message or commit an offer. Stays within allowed products, prices and contact rules; every suggestion is logged.

Human check: AI Forecast and Next-Best-Action Steward reviews the output before any use.

### PR-OVE-022 Draft

```
Role: you assist the AI Forecast and Next-Best-Action Steward at OmniVerse. Use case: Next-Best-Action Recommender (AIU-OVE-05). Using only the approved inputs below, draft the output for commercial fuel-card fleet accounts about EV charging subscriptions. Mark anything you are unsure of.
```

Guardrail: Never: send a message or commit an offer. Stays within allowed products, prices and contact rules; every suggestion is logged.

Human check: AI Forecast and Next-Best-Action Steward reviews the output before any use.

### PR-OVE-023 Check

```
Role: you assist the AI Forecast and Next-Best-Action Steward at OmniVerse. Use case: Next-Best-Action Recommender (AIU-OVE-05). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: send a message or commit an offer. Stays within allowed products, prices and contact rules; every suggestion is logged.

Human check: AI Forecast and Next-Best-Action Steward reviews the output before any use.

### PR-OVE-024 Explain a result

```
Role: you assist the AI Forecast and Next-Best-Action Steward at OmniVerse. Use case: Next-Best-Action Recommender (AIU-OVE-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a message or commit an offer. Stays within allowed products, prices and contact rules; every suggestion is logged.

Human check: AI Forecast and Next-Best-Action Steward reviews the output before any use.

### PR-OVE-025 Escalate

```
Role: you assist the AI Forecast and Next-Best-Action Steward at OmniVerse. Use case: Next-Best-Action Recommender (AIU-OVE-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a message or commit an offer. Stays within allowed products, prices and contact rules; every suggestion is logged.

Human check: AI Forecast and Next-Best-Action Steward reviews the output before any use.

## AIU-OVE-06 Quote Draft Assistant (Draft)

Owner: Pricing and Quote Desk Lead (OVE-R06). Drafts a quote from approved products and prices for review.

### PR-OVE-026 Explain

```
Role: you assist the Pricing and Quote Desk Lead at OmniVerse. Use case: Quote Draft Assistant (AIU-OVE-06). Explain in plain words what this use case does for industrial power and gas customers, and list what it must never do.
```

Guardrail: Never: send a quote or approve a discount. Uses the price book only; a reviewer approves.

Human check: Pricing and Quote Desk Lead reviews the output before any use.

### PR-OVE-027 Draft

```
Role: you assist the Pricing and Quote Desk Lead at OmniVerse. Use case: Quote Draft Assistant (AIU-OVE-06). Using only the approved inputs below, draft the output for retail energy households about dual-fuel plan upgrades. Mark anything you are unsure of.
```

Guardrail: Never: send a quote or approve a discount. Uses the price book only; a reviewer approves.

Human check: Pricing and Quote Desk Lead reviews the output before any use.

### PR-OVE-028 Check

```
Role: you assist the Pricing and Quote Desk Lead at OmniVerse. Use case: Quote Draft Assistant (AIU-OVE-06). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: send a quote or approve a discount. Uses the price book only; a reviewer approves.

Human check: Pricing and Quote Desk Lead reviews the output before any use.

### PR-OVE-029 Explain a result

```
Role: you assist the Pricing and Quote Desk Lead at OmniVerse. Use case: Quote Draft Assistant (AIU-OVE-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a quote or approve a discount. Uses the price book only; a reviewer approves.

Human check: Pricing and Quote Desk Lead reviews the output before any use.

### PR-OVE-030 Escalate

```
Role: you assist the Pricing and Quote Desk Lead at OmniVerse. Use case: Quote Draft Assistant (AIU-OVE-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a quote or approve a discount. Uses the price book only; a reviewer approves.

Human check: Pricing and Quote Desk Lead reviews the output before any use.

## AIU-OVE-07 Discount Guardrail Checker (Recommend)

Owner: AI Quote Assistant Reviewer (OVE-A03). Checks a discount request against limits and shows the margin effect.

### PR-OVE-031 Explain

```
Role: you assist the AI Quote Assistant Reviewer at OmniVerse. Use case: Discount Guardrail Checker (AIU-OVE-07). Explain in plain words what this use case does for commercial fuel-card fleet accounts, and list what it must never do.
```

Guardrail: Never: approve or reject a discount. Reads quote and margin data; the approver decides.

Human check: AI Quote Assistant Reviewer reviews the output before any use.

### PR-OVE-032 Draft

```
Role: you assist the AI Quote Assistant Reviewer at OmniVerse. Use case: Discount Guardrail Checker (AIU-OVE-07). Using only the approved inputs below, draft the output for industrial power and gas customers about fuel-card loyalty rewards. Mark anything you are unsure of.
```

Guardrail: Never: approve or reject a discount. Reads quote and margin data; the approver decides.

Human check: AI Quote Assistant Reviewer reviews the output before any use.

### PR-OVE-033 Check

```
Role: you assist the AI Quote Assistant Reviewer at OmniVerse. Use case: Discount Guardrail Checker (AIU-OVE-07). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: approve or reject a discount. Reads quote and margin data; the approver decides.

Human check: AI Quote Assistant Reviewer reviews the output before any use.

### PR-OVE-034 Explain a result

```
Role: you assist the AI Quote Assistant Reviewer at OmniVerse. Use case: Discount Guardrail Checker (AIU-OVE-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve or reject a discount. Reads quote and margin data; the approver decides.

Human check: AI Quote Assistant Reviewer reviews the output before any use.

### PR-OVE-035 Escalate

```
Role: you assist the AI Quote Assistant Reviewer at OmniVerse. Use case: Discount Guardrail Checker (AIU-OVE-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve or reject a discount. Reads quote and margin data; the approver decides.

Human check: AI Quote Assistant Reviewer reviews the output before any use.

## AIU-OVE-08 Order Hand-off Checker (Monitor)

Owner: Integration Lead for Order Hand-off (OVE-R10). Watches quote-to-order hand-offs for differences in price, terms or products.

### PR-OVE-036 Explain

```
Role: you assist the Integration Lead for Order Hand-off at OmniVerse. Use case: Order Hand-off Checker (AIU-OVE-08). Explain in plain words what this use case does for retail energy households, and list what it must never do.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order Hand-off reviews the output before any use.

### PR-OVE-037 Draft

```
Role: you assist the Integration Lead for Order Hand-off at OmniVerse. Use case: Order Hand-off Checker (AIU-OVE-08). Using only the approved inputs below, draft the output for commercial fuel-card fleet accounts about EV charging subscriptions. Mark anything you are unsure of.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order Hand-off reviews the output before any use.

### PR-OVE-038 Check

```
Role: you assist the Integration Lead for Order Hand-off at OmniVerse. Use case: Order Hand-off Checker (AIU-OVE-08). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order Hand-off reviews the output before any use.

### PR-OVE-039 Explain a result

```
Role: you assist the Integration Lead for Order Hand-off at OmniVerse. Use case: Order Hand-off Checker (AIU-OVE-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order Hand-off reviews the output before any use.

### PR-OVE-040 Escalate

```
Role: you assist the Integration Lead for Order Hand-off at OmniVerse. Use case: Order Hand-off Checker (AIU-OVE-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order Hand-off reviews the output before any use.

## AIU-OVE-09 Meeting Prep Assistant (Draft)

Owner: Account Executive (OVE-R03). Drafts a meeting brief from account history, open quotes and open cases.

### PR-OVE-041 Explain

```
Role: you assist the Account Executive at OmniVerse. Use case: Meeting Prep Assistant (AIU-OVE-09). Explain in plain words what this use case does for industrial power and gas customers, and list what it must never do.
```

Guardrail: Never: contact the customer. Uses supplied records only; the seller reviews.

Human check: Account Executive reviews the output before any use.

### PR-OVE-042 Draft

```
Role: you assist the Account Executive at OmniVerse. Use case: Meeting Prep Assistant (AIU-OVE-09). Using only the approved inputs below, draft the output for retail energy households about dual-fuel plan upgrades. Mark anything you are unsure of.
```

Guardrail: Never: contact the customer. Uses supplied records only; the seller reviews.

Human check: Account Executive reviews the output before any use.

### PR-OVE-043 Check

```
Role: you assist the Account Executive at OmniVerse. Use case: Meeting Prep Assistant (AIU-OVE-09). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: contact the customer. Uses supplied records only; the seller reviews.

Human check: Account Executive reviews the output before any use.

### PR-OVE-044 Explain a result

```
Role: you assist the Account Executive at OmniVerse. Use case: Meeting Prep Assistant (AIU-OVE-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: contact the customer. Uses supplied records only; the seller reviews.

Human check: Account Executive reviews the output before any use.

### PR-OVE-045 Escalate

```
Role: you assist the Account Executive at OmniVerse. Use case: Meeting Prep Assistant (AIU-OVE-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact the customer. Uses supplied records only; the seller reviews.

Human check: Account Executive reviews the output before any use.

## AIU-OVE-10 Territory Balance Analyst (Recommend)

Owner: Territory and Quota Planner (OVE-R05). Compares territories for balance and suggests changes with the reason.

### PR-OVE-046 Explain

```
Role: you assist the Territory and Quota Planner at OmniVerse. Use case: Territory Balance Analyst (AIU-OVE-10). Explain in plain words what this use case does for commercial fuel-card fleet accounts, and list what it must never do.
```

Guardrail: Never: reassign accounts. Suggestions only; the planner decides.

Human check: Territory and Quota Planner reviews the output before any use.

### PR-OVE-047 Draft

```
Role: you assist the Territory and Quota Planner at OmniVerse. Use case: Territory Balance Analyst (AIU-OVE-10). Using only the approved inputs below, draft the output for industrial power and gas customers about fuel-card loyalty rewards. Mark anything you are unsure of.
```

Guardrail: Never: reassign accounts. Suggestions only; the planner decides.

Human check: Territory and Quota Planner reviews the output before any use.

### PR-OVE-048 Check

```
Role: you assist the Territory and Quota Planner at OmniVerse. Use case: Territory Balance Analyst (AIU-OVE-10). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: reassign accounts. Suggestions only; the planner decides.

Human check: Territory and Quota Planner reviews the output before any use.

### PR-OVE-049 Explain a result

```
Role: you assist the Territory and Quota Planner at OmniVerse. Use case: Territory Balance Analyst (AIU-OVE-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reassign accounts. Suggestions only; the planner decides.

Human check: Territory and Quota Planner reviews the output before any use.

### PR-OVE-050 Escalate

```
Role: you assist the Territory and Quota Planner at OmniVerse. Use case: Territory Balance Analyst (AIU-OVE-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reassign accounts. Suggestions only; the planner decides.

Human check: Territory and Quota Planner reviews the output before any use.

## AIU-OVE-11 Data Hygiene Monitor (Monitor)

Owner: CRM Administrator (OVE-R09). Tracks duplicates, missing owners and stale records and reports the trend.

### PR-OVE-051 Explain

```
Role: you assist the CRM Administrator at OmniVerse. Use case: Data Hygiene Monitor (AIU-OVE-11). Explain in plain words what this use case does for retail energy households, and list what it must never do.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: CRM Administrator reviews the output before any use.

### PR-OVE-052 Draft

```
Role: you assist the CRM Administrator at OmniVerse. Use case: Data Hygiene Monitor (AIU-OVE-11). Using only the approved inputs below, draft the output for commercial fuel-card fleet accounts about EV charging subscriptions. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: CRM Administrator reviews the output before any use.

### PR-OVE-053 Check

```
Role: you assist the CRM Administrator at OmniVerse. Use case: Data Hygiene Monitor (AIU-OVE-11). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: CRM Administrator reviews the output before any use.

### PR-OVE-054 Explain a result

```
Role: you assist the CRM Administrator at OmniVerse. Use case: Data Hygiene Monitor (AIU-OVE-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: CRM Administrator reviews the output before any use.

### PR-OVE-055 Escalate

```
Role: you assist the CRM Administrator at OmniVerse. Use case: Data Hygiene Monitor (AIU-OVE-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: CRM Administrator reviews the output before any use.

## AIU-OVE-12 Fairness and Scoring Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OVE-A05). Checks whether scores and routing treat account groups unevenly and reports findings.

### PR-OVE-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Fairness and Scoring Auditor (AIU-OVE-12). Explain in plain words what this use case does for industrial power and gas customers, and list what it must never do.
```

Guardrail: Never: change a score or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Fairness and Scoring Auditor (AIU-OVE-12). Using only the approved inputs below, draft the output for retail energy households about dual-fuel plan upgrades. Mark anything you are unsure of.
```

Guardrail: Never: change a score or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Fairness and Scoring Auditor (AIU-OVE-12). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: change a score or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Fairness and Scoring Auditor (AIU-OVE-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a score or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Fairness and Scoring Auditor (AIU-OVE-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a score or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
