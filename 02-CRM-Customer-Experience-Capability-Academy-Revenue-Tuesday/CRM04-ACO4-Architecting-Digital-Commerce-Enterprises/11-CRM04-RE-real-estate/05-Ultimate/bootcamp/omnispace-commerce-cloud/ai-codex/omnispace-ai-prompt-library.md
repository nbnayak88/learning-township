# OmniSpace AI prompt library (CRM04)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OSP-01 Product Content Drafter (Draft)

Owner: AI Content and Catalogue Reviewer (OSP-A03). Drafts product descriptions and attributes from approved source data for a person to check.

### PR-OSP-001 Explain

```
Role: you assist the AI Content and Catalogue Reviewer at OmniSpace. Use case: Product Content Drafter (AIU-OSP-01). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: publish content to a channel. Uses supplied product data only; marks anything unsure.

Human check: AI Content and Catalogue Reviewer reviews the output before any use.

### PR-OSP-002 Draft

```
Role: you assist the AI Content and Catalogue Reviewer at OmniSpace. Use case: Product Content Drafter (AIU-OSP-01). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: publish content to a channel. Uses supplied product data only; marks anything unsure.

Human check: AI Content and Catalogue Reviewer reviews the output before any use.

### PR-OSP-003 Check

```
Role: you assist the AI Content and Catalogue Reviewer at OmniSpace. Use case: Product Content Drafter (AIU-OSP-01). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: publish content to a channel. Uses supplied product data only; marks anything unsure.

Human check: AI Content and Catalogue Reviewer reviews the output before any use.

### PR-OSP-004 Explain a result

```
Role: you assist the AI Content and Catalogue Reviewer at OmniSpace. Use case: Product Content Drafter (AIU-OSP-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish content to a channel. Uses supplied product data only; marks anything unsure.

Human check: AI Content and Catalogue Reviewer reviews the output before any use.

### PR-OSP-005 Escalate

```
Role: you assist the AI Content and Catalogue Reviewer at OmniSpace. Use case: Product Content Drafter (AIU-OSP-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish content to a channel. Uses supplied product data only; marks anything unsure.

Human check: AI Content and Catalogue Reviewer reviews the output before any use.

## AIU-OSP-02 Catalogue Quality Monitor (Monitor)

Owner: Product Information Steward (OSP-R03). Tracks missing attributes, duplicates and stale products and reports the trend.

### PR-OSP-006 Explain

```
Role: you assist the Product Information Steward at OmniSpace. Use case: Catalogue Quality Monitor (AIU-OSP-02). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: merge or delete products. Read-only; alerts go to a steward queue.

Human check: Product Information Steward reviews the output before any use.

### PR-OSP-007 Draft

```
Role: you assist the Product Information Steward at OmniSpace. Use case: Catalogue Quality Monitor (AIU-OSP-02). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete products. Read-only; alerts go to a steward queue.

Human check: Product Information Steward reviews the output before any use.

### PR-OSP-008 Check

```
Role: you assist the Product Information Steward at OmniSpace. Use case: Catalogue Quality Monitor (AIU-OSP-02). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: merge or delete products. Read-only; alerts go to a steward queue.

Human check: Product Information Steward reviews the output before any use.

### PR-OSP-009 Explain a result

```
Role: you assist the Product Information Steward at OmniSpace. Use case: Catalogue Quality Monitor (AIU-OSP-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete products. Read-only; alerts go to a steward queue.

Human check: Product Information Steward reviews the output before any use.

### PR-OSP-010 Escalate

```
Role: you assist the Product Information Steward at OmniSpace. Use case: Catalogue Quality Monitor (AIU-OSP-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete products. Read-only; alerts go to a steward queue.

Human check: Product Information Steward reviews the output before any use.

## AIU-OSP-03 Journey Friction Monitor (Monitor)

Owner: Storefront Product Owner (OSP-R04). Flags steps where buyers abandon a journey and reports the pattern.

### PR-OSP-011 Explain

```
Role: you assist the Storefront Product Owner at OmniSpace. Use case: Journey Friction Monitor (AIU-OSP-03). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: change a page or journey. Reads aggregate behaviour with a recorded purpose; reports to the product owner.

Human check: Storefront Product Owner reviews the output before any use.

### PR-OSP-012 Draft

```
Role: you assist the Storefront Product Owner at OmniSpace. Use case: Journey Friction Monitor (AIU-OSP-03). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: change a page or journey. Reads aggregate behaviour with a recorded purpose; reports to the product owner.

Human check: Storefront Product Owner reviews the output before any use.

### PR-OSP-013 Check

```
Role: you assist the Storefront Product Owner at OmniSpace. Use case: Journey Friction Monitor (AIU-OSP-03). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: change a page or journey. Reads aggregate behaviour with a recorded purpose; reports to the product owner.

Human check: Storefront Product Owner reviews the output before any use.

### PR-OSP-014 Explain a result

```
Role: you assist the Storefront Product Owner at OmniSpace. Use case: Journey Friction Monitor (AIU-OSP-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a page or journey. Reads aggregate behaviour with a recorded purpose; reports to the product owner.

Human check: Storefront Product Owner reviews the output before any use.

### PR-OSP-015 Escalate

```
Role: you assist the Storefront Product Owner at OmniSpace. Use case: Journey Friction Monitor (AIU-OSP-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a page or journey. Reads aggregate behaviour with a recorded purpose; reports to the product owner.

Human check: Storefront Product Owner reviews the output before any use.

## AIU-OSP-04 Search Relevance Advisor (Recommend)

Owner: AI Search and Recommendation Steward (OSP-A02). Suggests synonym and ranking changes from zero-result and low-click searches, with the reason.

### PR-OSP-016 Explain

```
Role: you assist the AI Search and Recommendation Steward at OmniSpace. Use case: Search Relevance Advisor (AIU-OSP-04). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: change a ranking rule. Suggestions only; the merchandiser decides.

Human check: AI Search and Recommendation Steward reviews the output before any use.

### PR-OSP-017 Draft

```
Role: you assist the AI Search and Recommendation Steward at OmniSpace. Use case: Search Relevance Advisor (AIU-OSP-04). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: change a ranking rule. Suggestions only; the merchandiser decides.

Human check: AI Search and Recommendation Steward reviews the output before any use.

### PR-OSP-018 Check

```
Role: you assist the AI Search and Recommendation Steward at OmniSpace. Use case: Search Relevance Advisor (AIU-OSP-04). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: change a ranking rule. Suggestions only; the merchandiser decides.

Human check: AI Search and Recommendation Steward reviews the output before any use.

### PR-OSP-019 Explain a result

```
Role: you assist the AI Search and Recommendation Steward at OmniSpace. Use case: Search Relevance Advisor (AIU-OSP-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a ranking rule. Suggestions only; the merchandiser decides.

Human check: AI Search and Recommendation Steward reviews the output before any use.

### PR-OSP-020 Escalate

```
Role: you assist the AI Search and Recommendation Steward at OmniSpace. Use case: Search Relevance Advisor (AIU-OSP-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a ranking rule. Suggestions only; the merchandiser decides.

Human check: AI Search and Recommendation Steward reviews the output before any use.

## AIU-OSP-05 Product Recommendation Assistant (Recommend)

Owner: AI Search and Recommendation Steward (OSP-A02). Proposes related products with a stated reason, limited to products the buyer may buy.

### PR-OSP-021 Explain

```
Role: you assist the AI Search and Recommendation Steward at OmniSpace. Use case: Product Recommendation Assistant (AIU-OSP-05). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: show a product outside the buyer's agreement. Stays within eligibility and consent rules; every suggestion is logged.

Human check: AI Search and Recommendation Steward reviews the output before any use.

### PR-OSP-022 Draft

```
Role: you assist the AI Search and Recommendation Steward at OmniSpace. Use case: Product Recommendation Assistant (AIU-OSP-05). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: show a product outside the buyer's agreement. Stays within eligibility and consent rules; every suggestion is logged.

Human check: AI Search and Recommendation Steward reviews the output before any use.

### PR-OSP-023 Check

```
Role: you assist the AI Search and Recommendation Steward at OmniSpace. Use case: Product Recommendation Assistant (AIU-OSP-05). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: show a product outside the buyer's agreement. Stays within eligibility and consent rules; every suggestion is logged.

Human check: AI Search and Recommendation Steward reviews the output before any use.

### PR-OSP-024 Explain a result

```
Role: you assist the AI Search and Recommendation Steward at OmniSpace. Use case: Product Recommendation Assistant (AIU-OSP-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: show a product outside the buyer's agreement. Stays within eligibility and consent rules; every suggestion is logged.

Human check: AI Search and Recommendation Steward reviews the output before any use.

### PR-OSP-025 Escalate

```
Role: you assist the AI Search and Recommendation Steward at OmniSpace. Use case: Product Recommendation Assistant (AIU-OSP-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: show a product outside the buyer's agreement. Stays within eligibility and consent rules; every suggestion is logged.

Human check: AI Search and Recommendation Steward reviews the output before any use.

## AIU-OSP-06 Price Exception Advisor (Recommend)

Owner: Pricing and Promotions Lead (OSP-R05). Checks a price exception against limits and shows the margin effect for an approver.

### PR-OSP-026 Explain

```
Role: you assist the Pricing and Promotions Lead at OmniSpace. Use case: Price Exception Advisor (AIU-OSP-06). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: approve or reject an exception. Reads price and margin data; the approver decides.

Human check: Pricing and Promotions Lead reviews the output before any use.

### PR-OSP-027 Draft

```
Role: you assist the Pricing and Promotions Lead at OmniSpace. Use case: Price Exception Advisor (AIU-OSP-06). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: approve or reject an exception. Reads price and margin data; the approver decides.

Human check: Pricing and Promotions Lead reviews the output before any use.

### PR-OSP-028 Check

```
Role: you assist the Pricing and Promotions Lead at OmniSpace. Use case: Price Exception Advisor (AIU-OSP-06). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: approve or reject an exception. Reads price and margin data; the approver decides.

Human check: Pricing and Promotions Lead reviews the output before any use.

### PR-OSP-029 Explain a result

```
Role: you assist the Pricing and Promotions Lead at OmniSpace. Use case: Price Exception Advisor (AIU-OSP-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve or reject an exception. Reads price and margin data; the approver decides.

Human check: Pricing and Promotions Lead reviews the output before any use.

### PR-OSP-030 Escalate

```
Role: you assist the Pricing and Promotions Lead at OmniSpace. Use case: Price Exception Advisor (AIU-OSP-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve or reject an exception. Reads price and margin data; the approver decides.

Human check: Pricing and Promotions Lead reviews the output before any use.

## AIU-OSP-07 Promotion Conflict Checker (Monitor)

Owner: AI Pricing and Promotion Owner (OSP-A04). Watches promotions for overlaps and stacking that was not approved.

### PR-OSP-031 Explain

```
Role: you assist the AI Pricing and Promotion Owner at OmniSpace. Use case: Promotion Conflict Checker (AIU-OSP-07). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: switch a promotion on or off. Read-only; conflicts go to the promotions lead.

Human check: AI Pricing and Promotion Owner reviews the output before any use.

### PR-OSP-032 Draft

```
Role: you assist the AI Pricing and Promotion Owner at OmniSpace. Use case: Promotion Conflict Checker (AIU-OSP-07). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: switch a promotion on or off. Read-only; conflicts go to the promotions lead.

Human check: AI Pricing and Promotion Owner reviews the output before any use.

### PR-OSP-033 Check

```
Role: you assist the AI Pricing and Promotion Owner at OmniSpace. Use case: Promotion Conflict Checker (AIU-OSP-07). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: switch a promotion on or off. Read-only; conflicts go to the promotions lead.

Human check: AI Pricing and Promotion Owner reviews the output before any use.

### PR-OSP-034 Explain a result

```
Role: you assist the AI Pricing and Promotion Owner at OmniSpace. Use case: Promotion Conflict Checker (AIU-OSP-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: switch a promotion on or off. Read-only; conflicts go to the promotions lead.

Human check: AI Pricing and Promotion Owner reviews the output before any use.

### PR-OSP-035 Escalate

```
Role: you assist the AI Pricing and Promotion Owner at OmniSpace. Use case: Promotion Conflict Checker (AIU-OSP-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: switch a promotion on or off. Read-only; conflicts go to the promotions lead.

Human check: AI Pricing and Promotion Owner reviews the output before any use.

## AIU-OSP-08 Payment Exception Monitor (Monitor)

Owner: Payments and Tax Compliance Lead (OSP-R11). Watches failed, duplicate and reversed payments and reports exceptions with the order reference.

### PR-OSP-036 Explain

```
Role: you assist the Payments and Tax Compliance Lead at OmniSpace. Use case: Payment Exception Monitor (AIU-OSP-08). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: refund or capture a payment. Read-only; exceptions go to the compliance lead.

Human check: Payments and Tax Compliance Lead reviews the output before any use.

### PR-OSP-037 Draft

```
Role: you assist the Payments and Tax Compliance Lead at OmniSpace. Use case: Payment Exception Monitor (AIU-OSP-08). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: refund or capture a payment. Read-only; exceptions go to the compliance lead.

Human check: Payments and Tax Compliance Lead reviews the output before any use.

### PR-OSP-038 Check

```
Role: you assist the Payments and Tax Compliance Lead at OmniSpace. Use case: Payment Exception Monitor (AIU-OSP-08). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: refund or capture a payment. Read-only; exceptions go to the compliance lead.

Human check: Payments and Tax Compliance Lead reviews the output before any use.

### PR-OSP-039 Explain a result

```
Role: you assist the Payments and Tax Compliance Lead at OmniSpace. Use case: Payment Exception Monitor (AIU-OSP-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: refund or capture a payment. Read-only; exceptions go to the compliance lead.

Human check: Payments and Tax Compliance Lead reviews the output before any use.

### PR-OSP-040 Escalate

```
Role: you assist the Payments and Tax Compliance Lead at OmniSpace. Use case: Payment Exception Monitor (AIU-OSP-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: refund or capture a payment. Read-only; exceptions go to the compliance lead.

Human check: Payments and Tax Compliance Lead reviews the output before any use.

## AIU-OSP-09 Order Hand-off Checker (Monitor)

Owner: Integration Lead for Order and Stock (OSP-R10). Watches order, stock and price hand-offs for differences in products, terms or quantities.

### PR-OSP-041 Explain

```
Role: you assist the Integration Lead for Order and Stock at OmniSpace. Use case: Order Hand-off Checker (AIU-OSP-09). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order and Stock reviews the output before any use.

### PR-OSP-042 Draft

```
Role: you assist the Integration Lead for Order and Stock at OmniSpace. Use case: Order Hand-off Checker (AIU-OSP-09). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order and Stock reviews the output before any use.

### PR-OSP-043 Check

```
Role: you assist the Integration Lead for Order and Stock at OmniSpace. Use case: Order Hand-off Checker (AIU-OSP-09). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order and Stock reviews the output before any use.

### PR-OSP-044 Explain a result

```
Role: you assist the Integration Lead for Order and Stock at OmniSpace. Use case: Order Hand-off Checker (AIU-OSP-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order and Stock reviews the output before any use.

### PR-OSP-045 Escalate

```
Role: you assist the Integration Lead for Order and Stock at OmniSpace. Use case: Order Hand-off Checker (AIU-OSP-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order and Stock reviews the output before any use.

## AIU-OSP-10 Fulfilment Promise Advisor (Recommend)

Owner: Order Management and Fulfilment Lead (OSP-R07). Suggests a delivery promise and sourcing option with the reason, for a person to accept.

### PR-OSP-046 Explain

```
Role: you assist the Order Management and Fulfilment Lead at OmniSpace. Use case: Fulfilment Promise Advisor (AIU-OSP-10). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: commit a delivery date to a buyer. Suggestions only; stock and capacity data are read-only.

Human check: Order Management and Fulfilment Lead reviews the output before any use.

### PR-OSP-047 Draft

```
Role: you assist the Order Management and Fulfilment Lead at OmniSpace. Use case: Fulfilment Promise Advisor (AIU-OSP-10). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: commit a delivery date to a buyer. Suggestions only; stock and capacity data are read-only.

Human check: Order Management and Fulfilment Lead reviews the output before any use.

### PR-OSP-048 Check

```
Role: you assist the Order Management and Fulfilment Lead at OmniSpace. Use case: Fulfilment Promise Advisor (AIU-OSP-10). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: commit a delivery date to a buyer. Suggestions only; stock and capacity data are read-only.

Human check: Order Management and Fulfilment Lead reviews the output before any use.

### PR-OSP-049 Explain a result

```
Role: you assist the Order Management and Fulfilment Lead at OmniSpace. Use case: Fulfilment Promise Advisor (AIU-OSP-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: commit a delivery date to a buyer. Suggestions only; stock and capacity data are read-only.

Human check: Order Management and Fulfilment Lead reviews the output before any use.

### PR-OSP-050 Escalate

```
Role: you assist the Order Management and Fulfilment Lead at OmniSpace. Use case: Fulfilment Promise Advisor (AIU-OSP-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: commit a delivery date to a buyer. Suggestions only; stock and capacity data are read-only.

Human check: Order Management and Fulfilment Lead reviews the output before any use.

## AIU-OSP-11 B2B Reorder Assistant (Draft)

Owner: B2B Account and Channel Manager (OSP-R06). Drafts a reorder list from a buyer's history for the buyer to check and submit.

### PR-OSP-051 Explain

```
Role: you assist the B2B Account and Channel Manager at OmniSpace. Use case: B2B Reorder Assistant (AIU-OSP-11). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: place an order. Uses the buyer's own history only; the buyer confirms.

Human check: B2B Account and Channel Manager reviews the output before any use.

### PR-OSP-052 Draft

```
Role: you assist the B2B Account and Channel Manager at OmniSpace. Use case: B2B Reorder Assistant (AIU-OSP-11). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: place an order. Uses the buyer's own history only; the buyer confirms.

Human check: B2B Account and Channel Manager reviews the output before any use.

### PR-OSP-053 Check

```
Role: you assist the B2B Account and Channel Manager at OmniSpace. Use case: B2B Reorder Assistant (AIU-OSP-11). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: place an order. Uses the buyer's own history only; the buyer confirms.

Human check: B2B Account and Channel Manager reviews the output before any use.

### PR-OSP-054 Explain a result

```
Role: you assist the B2B Account and Channel Manager at OmniSpace. Use case: B2B Reorder Assistant (AIU-OSP-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: place an order. Uses the buyer's own history only; the buyer confirms.

Human check: B2B Account and Channel Manager reviews the output before any use.

### PR-OSP-055 Escalate

```
Role: you assist the B2B Account and Channel Manager at OmniSpace. Use case: B2B Reorder Assistant (AIU-OSP-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: place an order. Uses the buyer's own history only; the buyer confirms.

Human check: B2B Account and Channel Manager reviews the output before any use.

## AIU-OSP-12 Agent Assist Briefer (Draft)

Owner: Digital Customer Care Lead (OSP-R08). Drafts a short customer brief from orders, baskets and cases for an agent to check.

### PR-OSP-056 Explain

```
Role: you assist the Digital Customer Care Lead at OmniSpace. Use case: Agent Assist Briefer (AIU-OSP-12). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: contact the customer or change an order. Uses supplied records only; the agent reviews.

Human check: Digital Customer Care Lead reviews the output before any use.

### PR-OSP-057 Draft

```
Role: you assist the Digital Customer Care Lead at OmniSpace. Use case: Agent Assist Briefer (AIU-OSP-12). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: contact the customer or change an order. Uses supplied records only; the agent reviews.

Human check: Digital Customer Care Lead reviews the output before any use.

### PR-OSP-058 Check

```
Role: you assist the Digital Customer Care Lead at OmniSpace. Use case: Agent Assist Briefer (AIU-OSP-12). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: contact the customer or change an order. Uses supplied records only; the agent reviews.

Human check: Digital Customer Care Lead reviews the output before any use.

### PR-OSP-059 Explain a result

```
Role: you assist the Digital Customer Care Lead at OmniSpace. Use case: Agent Assist Briefer (AIU-OSP-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: contact the customer or change an order. Uses supplied records only; the agent reviews.

Human check: Digital Customer Care Lead reviews the output before any use.

### PR-OSP-060 Escalate

```
Role: you assist the Digital Customer Care Lead at OmniSpace. Use case: Agent Assist Briefer (AIU-OSP-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact the customer or change an order. Uses supplied records only; the agent reviews.

Human check: Digital Customer Care Lead reviews the output before any use.
