# OmniDaily AI prompt library (CRM04)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-ODG-01 Product Content Drafter (Draft)

Owner: AI Content and Catalogue Reviewer (ODG-A03). Drafts product descriptions and attributes from approved source data for a person to check.

### PR-ODG-001 Explain

```
Role: you assist the AI Content and Catalogue Reviewer at OmniDaily. Use case: Product Content Drafter (AIU-ODG-01). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: publish content to a channel. Uses supplied product data only; marks anything unsure.

Human check: AI Content and Catalogue Reviewer reviews the output before any use.

### PR-ODG-002 Draft

```
Role: you assist the AI Content and Catalogue Reviewer at OmniDaily. Use case: Product Content Drafter (AIU-ODG-01). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: publish content to a channel. Uses supplied product data only; marks anything unsure.

Human check: AI Content and Catalogue Reviewer reviews the output before any use.

### PR-ODG-003 Check

```
Role: you assist the AI Content and Catalogue Reviewer at OmniDaily. Use case: Product Content Drafter (AIU-ODG-01). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: publish content to a channel. Uses supplied product data only; marks anything unsure.

Human check: AI Content and Catalogue Reviewer reviews the output before any use.

### PR-ODG-004 Explain a result

```
Role: you assist the AI Content and Catalogue Reviewer at OmniDaily. Use case: Product Content Drafter (AIU-ODG-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish content to a channel. Uses supplied product data only; marks anything unsure.

Human check: AI Content and Catalogue Reviewer reviews the output before any use.

### PR-ODG-005 Escalate

```
Role: you assist the AI Content and Catalogue Reviewer at OmniDaily. Use case: Product Content Drafter (AIU-ODG-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish content to a channel. Uses supplied product data only; marks anything unsure.

Human check: AI Content and Catalogue Reviewer reviews the output before any use.

## AIU-ODG-02 Catalogue Quality Monitor (Monitor)

Owner: Product Information Steward (ODG-R03). Tracks missing attributes, duplicates and stale products and reports the trend.

### PR-ODG-006 Explain

```
Role: you assist the Product Information Steward at OmniDaily. Use case: Catalogue Quality Monitor (AIU-ODG-02). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: merge or delete products. Read-only; alerts go to a steward queue.

Human check: Product Information Steward reviews the output before any use.

### PR-ODG-007 Draft

```
Role: you assist the Product Information Steward at OmniDaily. Use case: Catalogue Quality Monitor (AIU-ODG-02). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete products. Read-only; alerts go to a steward queue.

Human check: Product Information Steward reviews the output before any use.

### PR-ODG-008 Check

```
Role: you assist the Product Information Steward at OmniDaily. Use case: Catalogue Quality Monitor (AIU-ODG-02). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: merge or delete products. Read-only; alerts go to a steward queue.

Human check: Product Information Steward reviews the output before any use.

### PR-ODG-009 Explain a result

```
Role: you assist the Product Information Steward at OmniDaily. Use case: Catalogue Quality Monitor (AIU-ODG-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete products. Read-only; alerts go to a steward queue.

Human check: Product Information Steward reviews the output before any use.

### PR-ODG-010 Escalate

```
Role: you assist the Product Information Steward at OmniDaily. Use case: Catalogue Quality Monitor (AIU-ODG-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete products. Read-only; alerts go to a steward queue.

Human check: Product Information Steward reviews the output before any use.

## AIU-ODG-03 Journey Friction Monitor (Monitor)

Owner: Storefront Product Owner (ODG-R04). Flags steps where buyers abandon a journey and reports the pattern.

### PR-ODG-011 Explain

```
Role: you assist the Storefront Product Owner at OmniDaily. Use case: Journey Friction Monitor (AIU-ODG-03). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: change a page or journey. Reads aggregate behaviour with a recorded purpose; reports to the product owner.

Human check: Storefront Product Owner reviews the output before any use.

### PR-ODG-012 Draft

```
Role: you assist the Storefront Product Owner at OmniDaily. Use case: Journey Friction Monitor (AIU-ODG-03). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: change a page or journey. Reads aggregate behaviour with a recorded purpose; reports to the product owner.

Human check: Storefront Product Owner reviews the output before any use.

### PR-ODG-013 Check

```
Role: you assist the Storefront Product Owner at OmniDaily. Use case: Journey Friction Monitor (AIU-ODG-03). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: change a page or journey. Reads aggregate behaviour with a recorded purpose; reports to the product owner.

Human check: Storefront Product Owner reviews the output before any use.

### PR-ODG-014 Explain a result

```
Role: you assist the Storefront Product Owner at OmniDaily. Use case: Journey Friction Monitor (AIU-ODG-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a page or journey. Reads aggregate behaviour with a recorded purpose; reports to the product owner.

Human check: Storefront Product Owner reviews the output before any use.

### PR-ODG-015 Escalate

```
Role: you assist the Storefront Product Owner at OmniDaily. Use case: Journey Friction Monitor (AIU-ODG-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a page or journey. Reads aggregate behaviour with a recorded purpose; reports to the product owner.

Human check: Storefront Product Owner reviews the output before any use.

## AIU-ODG-04 Search Relevance Advisor (Recommend)

Owner: AI Search and Recommendation Steward (ODG-A02). Suggests synonym and ranking changes from zero-result and low-click searches, with the reason.

### PR-ODG-016 Explain

```
Role: you assist the AI Search and Recommendation Steward at OmniDaily. Use case: Search Relevance Advisor (AIU-ODG-04). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: change a ranking rule. Suggestions only; the merchandiser decides.

Human check: AI Search and Recommendation Steward reviews the output before any use.

### PR-ODG-017 Draft

```
Role: you assist the AI Search and Recommendation Steward at OmniDaily. Use case: Search Relevance Advisor (AIU-ODG-04). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: change a ranking rule. Suggestions only; the merchandiser decides.

Human check: AI Search and Recommendation Steward reviews the output before any use.

### PR-ODG-018 Check

```
Role: you assist the AI Search and Recommendation Steward at OmniDaily. Use case: Search Relevance Advisor (AIU-ODG-04). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: change a ranking rule. Suggestions only; the merchandiser decides.

Human check: AI Search and Recommendation Steward reviews the output before any use.

### PR-ODG-019 Explain a result

```
Role: you assist the AI Search and Recommendation Steward at OmniDaily. Use case: Search Relevance Advisor (AIU-ODG-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a ranking rule. Suggestions only; the merchandiser decides.

Human check: AI Search and Recommendation Steward reviews the output before any use.

### PR-ODG-020 Escalate

```
Role: you assist the AI Search and Recommendation Steward at OmniDaily. Use case: Search Relevance Advisor (AIU-ODG-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a ranking rule. Suggestions only; the merchandiser decides.

Human check: AI Search and Recommendation Steward reviews the output before any use.

## AIU-ODG-05 Product Recommendation Assistant (Recommend)

Owner: AI Search and Recommendation Steward (ODG-A02). Proposes related products with a stated reason, limited to products the buyer may buy.

### PR-ODG-021 Explain

```
Role: you assist the AI Search and Recommendation Steward at OmniDaily. Use case: Product Recommendation Assistant (AIU-ODG-05). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: show a product outside the buyer's agreement. Stays within eligibility and consent rules; every suggestion is logged.

Human check: AI Search and Recommendation Steward reviews the output before any use.

### PR-ODG-022 Draft

```
Role: you assist the AI Search and Recommendation Steward at OmniDaily. Use case: Product Recommendation Assistant (AIU-ODG-05). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: show a product outside the buyer's agreement. Stays within eligibility and consent rules; every suggestion is logged.

Human check: AI Search and Recommendation Steward reviews the output before any use.

### PR-ODG-023 Check

```
Role: you assist the AI Search and Recommendation Steward at OmniDaily. Use case: Product Recommendation Assistant (AIU-ODG-05). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: show a product outside the buyer's agreement. Stays within eligibility and consent rules; every suggestion is logged.

Human check: AI Search and Recommendation Steward reviews the output before any use.

### PR-ODG-024 Explain a result

```
Role: you assist the AI Search and Recommendation Steward at OmniDaily. Use case: Product Recommendation Assistant (AIU-ODG-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: show a product outside the buyer's agreement. Stays within eligibility and consent rules; every suggestion is logged.

Human check: AI Search and Recommendation Steward reviews the output before any use.

### PR-ODG-025 Escalate

```
Role: you assist the AI Search and Recommendation Steward at OmniDaily. Use case: Product Recommendation Assistant (AIU-ODG-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: show a product outside the buyer's agreement. Stays within eligibility and consent rules; every suggestion is logged.

Human check: AI Search and Recommendation Steward reviews the output before any use.

## AIU-ODG-06 Price Exception Advisor (Recommend)

Owner: Pricing and Promotions Lead (ODG-R05). Checks a price exception against limits and shows the margin effect for an approver.

### PR-ODG-026 Explain

```
Role: you assist the Pricing and Promotions Lead at OmniDaily. Use case: Price Exception Advisor (AIU-ODG-06). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: approve or reject an exception. Reads price and margin data; the approver decides.

Human check: Pricing and Promotions Lead reviews the output before any use.

### PR-ODG-027 Draft

```
Role: you assist the Pricing and Promotions Lead at OmniDaily. Use case: Price Exception Advisor (AIU-ODG-06). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: approve or reject an exception. Reads price and margin data; the approver decides.

Human check: Pricing and Promotions Lead reviews the output before any use.

### PR-ODG-028 Check

```
Role: you assist the Pricing and Promotions Lead at OmniDaily. Use case: Price Exception Advisor (AIU-ODG-06). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: approve or reject an exception. Reads price and margin data; the approver decides.

Human check: Pricing and Promotions Lead reviews the output before any use.

### PR-ODG-029 Explain a result

```
Role: you assist the Pricing and Promotions Lead at OmniDaily. Use case: Price Exception Advisor (AIU-ODG-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve or reject an exception. Reads price and margin data; the approver decides.

Human check: Pricing and Promotions Lead reviews the output before any use.

### PR-ODG-030 Escalate

```
Role: you assist the Pricing and Promotions Lead at OmniDaily. Use case: Price Exception Advisor (AIU-ODG-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve or reject an exception. Reads price and margin data; the approver decides.

Human check: Pricing and Promotions Lead reviews the output before any use.

## AIU-ODG-07 Promotion Conflict Checker (Monitor)

Owner: AI Pricing and Promotion Owner (ODG-A04). Watches promotions for overlaps and stacking that was not approved.

### PR-ODG-031 Explain

```
Role: you assist the AI Pricing and Promotion Owner at OmniDaily. Use case: Promotion Conflict Checker (AIU-ODG-07). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: switch a promotion on or off. Read-only; conflicts go to the promotions lead.

Human check: AI Pricing and Promotion Owner reviews the output before any use.

### PR-ODG-032 Draft

```
Role: you assist the AI Pricing and Promotion Owner at OmniDaily. Use case: Promotion Conflict Checker (AIU-ODG-07). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: switch a promotion on or off. Read-only; conflicts go to the promotions lead.

Human check: AI Pricing and Promotion Owner reviews the output before any use.

### PR-ODG-033 Check

```
Role: you assist the AI Pricing and Promotion Owner at OmniDaily. Use case: Promotion Conflict Checker (AIU-ODG-07). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: switch a promotion on or off. Read-only; conflicts go to the promotions lead.

Human check: AI Pricing and Promotion Owner reviews the output before any use.

### PR-ODG-034 Explain a result

```
Role: you assist the AI Pricing and Promotion Owner at OmniDaily. Use case: Promotion Conflict Checker (AIU-ODG-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: switch a promotion on or off. Read-only; conflicts go to the promotions lead.

Human check: AI Pricing and Promotion Owner reviews the output before any use.

### PR-ODG-035 Escalate

```
Role: you assist the AI Pricing and Promotion Owner at OmniDaily. Use case: Promotion Conflict Checker (AIU-ODG-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: switch a promotion on or off. Read-only; conflicts go to the promotions lead.

Human check: AI Pricing and Promotion Owner reviews the output before any use.

## AIU-ODG-08 Payment Exception Monitor (Monitor)

Owner: Payments and Tax Compliance Lead (ODG-R11). Watches failed, duplicate and reversed payments and reports exceptions with the order reference.

### PR-ODG-036 Explain

```
Role: you assist the Payments and Tax Compliance Lead at OmniDaily. Use case: Payment Exception Monitor (AIU-ODG-08). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: refund or capture a payment. Read-only; exceptions go to the compliance lead.

Human check: Payments and Tax Compliance Lead reviews the output before any use.

### PR-ODG-037 Draft

```
Role: you assist the Payments and Tax Compliance Lead at OmniDaily. Use case: Payment Exception Monitor (AIU-ODG-08). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: refund or capture a payment. Read-only; exceptions go to the compliance lead.

Human check: Payments and Tax Compliance Lead reviews the output before any use.

### PR-ODG-038 Check

```
Role: you assist the Payments and Tax Compliance Lead at OmniDaily. Use case: Payment Exception Monitor (AIU-ODG-08). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: refund or capture a payment. Read-only; exceptions go to the compliance lead.

Human check: Payments and Tax Compliance Lead reviews the output before any use.

### PR-ODG-039 Explain a result

```
Role: you assist the Payments and Tax Compliance Lead at OmniDaily. Use case: Payment Exception Monitor (AIU-ODG-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: refund or capture a payment. Read-only; exceptions go to the compliance lead.

Human check: Payments and Tax Compliance Lead reviews the output before any use.

### PR-ODG-040 Escalate

```
Role: you assist the Payments and Tax Compliance Lead at OmniDaily. Use case: Payment Exception Monitor (AIU-ODG-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: refund or capture a payment. Read-only; exceptions go to the compliance lead.

Human check: Payments and Tax Compliance Lead reviews the output before any use.

## AIU-ODG-09 Order Hand-off Checker (Monitor)

Owner: Integration Lead for Order and Stock (ODG-R10). Watches order, stock and price hand-offs for differences in products, terms or quantities.

### PR-ODG-041 Explain

```
Role: you assist the Integration Lead for Order and Stock at OmniDaily. Use case: Order Hand-off Checker (AIU-ODG-09). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order and Stock reviews the output before any use.

### PR-ODG-042 Draft

```
Role: you assist the Integration Lead for Order and Stock at OmniDaily. Use case: Order Hand-off Checker (AIU-ODG-09). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order and Stock reviews the output before any use.

### PR-ODG-043 Check

```
Role: you assist the Integration Lead for Order and Stock at OmniDaily. Use case: Order Hand-off Checker (AIU-ODG-09). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order and Stock reviews the output before any use.

### PR-ODG-044 Explain a result

```
Role: you assist the Integration Lead for Order and Stock at OmniDaily. Use case: Order Hand-off Checker (AIU-ODG-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order and Stock reviews the output before any use.

### PR-ODG-045 Escalate

```
Role: you assist the Integration Lead for Order and Stock at OmniDaily. Use case: Order Hand-off Checker (AIU-ODG-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order and Stock reviews the output before any use.

## AIU-ODG-10 Fulfilment Promise Advisor (Recommend)

Owner: Order Management and Fulfilment Lead (ODG-R07). Suggests a delivery promise and sourcing option with the reason, for a person to accept.

### PR-ODG-046 Explain

```
Role: you assist the Order Management and Fulfilment Lead at OmniDaily. Use case: Fulfilment Promise Advisor (AIU-ODG-10). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: commit a delivery date to a buyer. Suggestions only; stock and capacity data are read-only.

Human check: Order Management and Fulfilment Lead reviews the output before any use.

### PR-ODG-047 Draft

```
Role: you assist the Order Management and Fulfilment Lead at OmniDaily. Use case: Fulfilment Promise Advisor (AIU-ODG-10). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: commit a delivery date to a buyer. Suggestions only; stock and capacity data are read-only.

Human check: Order Management and Fulfilment Lead reviews the output before any use.

### PR-ODG-048 Check

```
Role: you assist the Order Management and Fulfilment Lead at OmniDaily. Use case: Fulfilment Promise Advisor (AIU-ODG-10). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: commit a delivery date to a buyer. Suggestions only; stock and capacity data are read-only.

Human check: Order Management and Fulfilment Lead reviews the output before any use.

### PR-ODG-049 Explain a result

```
Role: you assist the Order Management and Fulfilment Lead at OmniDaily. Use case: Fulfilment Promise Advisor (AIU-ODG-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: commit a delivery date to a buyer. Suggestions only; stock and capacity data are read-only.

Human check: Order Management and Fulfilment Lead reviews the output before any use.

### PR-ODG-050 Escalate

```
Role: you assist the Order Management and Fulfilment Lead at OmniDaily. Use case: Fulfilment Promise Advisor (AIU-ODG-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: commit a delivery date to a buyer. Suggestions only; stock and capacity data are read-only.

Human check: Order Management and Fulfilment Lead reviews the output before any use.

## AIU-ODG-11 B2B Reorder Assistant (Draft)

Owner: B2B Account and Channel Manager (ODG-R06). Drafts a reorder list from a buyer's history for the buyer to check and submit.

### PR-ODG-051 Explain

```
Role: you assist the B2B Account and Channel Manager at OmniDaily. Use case: B2B Reorder Assistant (AIU-ODG-11). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: place an order. Uses the buyer's own history only; the buyer confirms.

Human check: B2B Account and Channel Manager reviews the output before any use.

### PR-ODG-052 Draft

```
Role: you assist the B2B Account and Channel Manager at OmniDaily. Use case: B2B Reorder Assistant (AIU-ODG-11). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: place an order. Uses the buyer's own history only; the buyer confirms.

Human check: B2B Account and Channel Manager reviews the output before any use.

### PR-ODG-053 Check

```
Role: you assist the B2B Account and Channel Manager at OmniDaily. Use case: B2B Reorder Assistant (AIU-ODG-11). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: place an order. Uses the buyer's own history only; the buyer confirms.

Human check: B2B Account and Channel Manager reviews the output before any use.

### PR-ODG-054 Explain a result

```
Role: you assist the B2B Account and Channel Manager at OmniDaily. Use case: B2B Reorder Assistant (AIU-ODG-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: place an order. Uses the buyer's own history only; the buyer confirms.

Human check: B2B Account and Channel Manager reviews the output before any use.

### PR-ODG-055 Escalate

```
Role: you assist the B2B Account and Channel Manager at OmniDaily. Use case: B2B Reorder Assistant (AIU-ODG-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: place an order. Uses the buyer's own history only; the buyer confirms.

Human check: B2B Account and Channel Manager reviews the output before any use.

## AIU-ODG-12 Agent Assist Briefer (Draft)

Owner: Digital Customer Care Lead (ODG-R08). Drafts a short customer brief from orders, baskets and cases for an agent to check.

### PR-ODG-056 Explain

```
Role: you assist the Digital Customer Care Lead at OmniDaily. Use case: Agent Assist Briefer (AIU-ODG-12). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: contact the customer or change an order. Uses supplied records only; the agent reviews.

Human check: Digital Customer Care Lead reviews the output before any use.

### PR-ODG-057 Draft

```
Role: you assist the Digital Customer Care Lead at OmniDaily. Use case: Agent Assist Briefer (AIU-ODG-12). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: contact the customer or change an order. Uses supplied records only; the agent reviews.

Human check: Digital Customer Care Lead reviews the output before any use.

### PR-ODG-058 Check

```
Role: you assist the Digital Customer Care Lead at OmniDaily. Use case: Agent Assist Briefer (AIU-ODG-12). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: contact the customer or change an order. Uses supplied records only; the agent reviews.

Human check: Digital Customer Care Lead reviews the output before any use.

### PR-ODG-059 Explain a result

```
Role: you assist the Digital Customer Care Lead at OmniDaily. Use case: Agent Assist Briefer (AIU-ODG-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: contact the customer or change an order. Uses supplied records only; the agent reviews.

Human check: Digital Customer Care Lead reviews the output before any use.

### PR-ODG-060 Escalate

```
Role: you assist the Digital Customer Care Lead at OmniDaily. Use case: Agent Assist Briefer (AIU-ODG-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact the customer or change an order. Uses supplied records only; the agent reviews.

Human check: Digital Customer Care Lead reviews the output before any use.
