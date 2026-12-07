# OmniHealth AI prompt library (CRM04)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OHS-01 Product Content Drafter (Draft)

Owner: AI Content and Catalogue Reviewer (OHS-A03). Drafts product descriptions and attributes from approved source data for a person to check.

### PR-OHS-001 Explain

```
Role: you assist the AI Content and Catalogue Reviewer at OmniHealth. Use case: Product Content Drafter (AIU-OHS-01). Explain in plain words what this use case does for referring physicians and clinics, and list what it must never do.
```

Guardrail: Never: publish content to a channel. Uses supplied product data only; marks anything unsure.

Human check: AI Content and Catalogue Reviewer reviews the output before any use.

### PR-OHS-002 Draft

```
Role: you assist the AI Content and Catalogue Reviewer at OmniHealth. Use case: Product Content Drafter (AIU-OHS-01). Using only the approved inputs below, draft the output for caregivers and family contacts about appointment and follow-up outreach. Mark anything you are unsure of.
```

Guardrail: Never: publish content to a channel. Uses supplied product data only; marks anything unsure.

Human check: AI Content and Catalogue Reviewer reviews the output before any use.

### PR-OHS-003 Check

```
Role: you assist the AI Content and Catalogue Reviewer at OmniHealth. Use case: Product Content Drafter (AIU-OHS-01). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: publish content to a channel. Uses supplied product data only; marks anything unsure.

Human check: AI Content and Catalogue Reviewer reviews the output before any use.

### PR-OHS-004 Explain a result

```
Role: you assist the AI Content and Catalogue Reviewer at OmniHealth. Use case: Product Content Drafter (AIU-OHS-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish content to a channel. Uses supplied product data only; marks anything unsure.

Human check: AI Content and Catalogue Reviewer reviews the output before any use.

### PR-OHS-005 Escalate

```
Role: you assist the AI Content and Catalogue Reviewer at OmniHealth. Use case: Product Content Drafter (AIU-OHS-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish content to a channel. Uses supplied product data only; marks anything unsure.

Human check: AI Content and Catalogue Reviewer reviews the output before any use.

## AIU-OHS-02 Catalogue Quality Monitor (Monitor)

Owner: Product Information Steward (OHS-R03). Tracks missing attributes, duplicates and stale products and reports the trend.

### PR-OHS-006 Explain

```
Role: you assist the Product Information Steward at OmniHealth. Use case: Catalogue Quality Monitor (AIU-OHS-02). Explain in plain words what this use case does for patients and plan members, and list what it must never do.
```

Guardrail: Never: merge or delete products. Read-only; alerts go to a steward queue.

Human check: Product Information Steward reviews the output before any use.

### PR-OHS-007 Draft

```
Role: you assist the Product Information Steward at OmniHealth. Use case: Catalogue Quality Monitor (AIU-OHS-02). Using only the approved inputs below, draft the output for referring physicians and clinics about wellness programme invitations. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete products. Read-only; alerts go to a steward queue.

Human check: Product Information Steward reviews the output before any use.

### PR-OHS-008 Check

```
Role: you assist the Product Information Steward at OmniHealth. Use case: Catalogue Quality Monitor (AIU-OHS-02). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: merge or delete products. Read-only; alerts go to a steward queue.

Human check: Product Information Steward reviews the output before any use.

### PR-OHS-009 Explain a result

```
Role: you assist the Product Information Steward at OmniHealth. Use case: Catalogue Quality Monitor (AIU-OHS-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete products. Read-only; alerts go to a steward queue.

Human check: Product Information Steward reviews the output before any use.

### PR-OHS-010 Escalate

```
Role: you assist the Product Information Steward at OmniHealth. Use case: Catalogue Quality Monitor (AIU-OHS-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete products. Read-only; alerts go to a steward queue.

Human check: Product Information Steward reviews the output before any use.

## AIU-OHS-03 Journey Friction Monitor (Monitor)

Owner: Storefront Product Owner (OHS-R04). Flags steps where buyers abandon a journey and reports the pattern.

### PR-OHS-011 Explain

```
Role: you assist the Storefront Product Owner at OmniHealth. Use case: Journey Friction Monitor (AIU-OHS-03). Explain in plain words what this use case does for caregivers and family contacts, and list what it must never do.
```

Guardrail: Never: change a page or journey. Reads aggregate behaviour with a recorded purpose; reports to the product owner.

Human check: Storefront Product Owner reviews the output before any use.

### PR-OHS-012 Draft

```
Role: you assist the Storefront Product Owner at OmniHealth. Use case: Journey Friction Monitor (AIU-OHS-03). Using only the approved inputs below, draft the output for patients and plan members about preventive-care reminders. Mark anything you are unsure of.
```

Guardrail: Never: change a page or journey. Reads aggregate behaviour with a recorded purpose; reports to the product owner.

Human check: Storefront Product Owner reviews the output before any use.

### PR-OHS-013 Check

```
Role: you assist the Storefront Product Owner at OmniHealth. Use case: Journey Friction Monitor (AIU-OHS-03). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: change a page or journey. Reads aggregate behaviour with a recorded purpose; reports to the product owner.

Human check: Storefront Product Owner reviews the output before any use.

### PR-OHS-014 Explain a result

```
Role: you assist the Storefront Product Owner at OmniHealth. Use case: Journey Friction Monitor (AIU-OHS-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a page or journey. Reads aggregate behaviour with a recorded purpose; reports to the product owner.

Human check: Storefront Product Owner reviews the output before any use.

### PR-OHS-015 Escalate

```
Role: you assist the Storefront Product Owner at OmniHealth. Use case: Journey Friction Monitor (AIU-OHS-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a page or journey. Reads aggregate behaviour with a recorded purpose; reports to the product owner.

Human check: Storefront Product Owner reviews the output before any use.

## AIU-OHS-04 Search Relevance Advisor (Recommend)

Owner: AI Search and Recommendation Steward (OHS-A02). Suggests synonym and ranking changes from zero-result and low-click searches, with the reason.

### PR-OHS-016 Explain

```
Role: you assist the AI Search and Recommendation Steward at OmniHealth. Use case: Search Relevance Advisor (AIU-OHS-04). Explain in plain words what this use case does for referring physicians and clinics, and list what it must never do.
```

Guardrail: Never: change a ranking rule. Suggestions only; the merchandiser decides.

Human check: AI Search and Recommendation Steward reviews the output before any use.

### PR-OHS-017 Draft

```
Role: you assist the AI Search and Recommendation Steward at OmniHealth. Use case: Search Relevance Advisor (AIU-OHS-04). Using only the approved inputs below, draft the output for caregivers and family contacts about appointment and follow-up outreach. Mark anything you are unsure of.
```

Guardrail: Never: change a ranking rule. Suggestions only; the merchandiser decides.

Human check: AI Search and Recommendation Steward reviews the output before any use.

### PR-OHS-018 Check

```
Role: you assist the AI Search and Recommendation Steward at OmniHealth. Use case: Search Relevance Advisor (AIU-OHS-04). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: change a ranking rule. Suggestions only; the merchandiser decides.

Human check: AI Search and Recommendation Steward reviews the output before any use.

### PR-OHS-019 Explain a result

```
Role: you assist the AI Search and Recommendation Steward at OmniHealth. Use case: Search Relevance Advisor (AIU-OHS-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a ranking rule. Suggestions only; the merchandiser decides.

Human check: AI Search and Recommendation Steward reviews the output before any use.

### PR-OHS-020 Escalate

```
Role: you assist the AI Search and Recommendation Steward at OmniHealth. Use case: Search Relevance Advisor (AIU-OHS-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a ranking rule. Suggestions only; the merchandiser decides.

Human check: AI Search and Recommendation Steward reviews the output before any use.

## AIU-OHS-05 Product Recommendation Assistant (Recommend)

Owner: AI Search and Recommendation Steward (OHS-A02). Proposes related products with a stated reason, limited to products the buyer may buy.

### PR-OHS-021 Explain

```
Role: you assist the AI Search and Recommendation Steward at OmniHealth. Use case: Product Recommendation Assistant (AIU-OHS-05). Explain in plain words what this use case does for patients and plan members, and list what it must never do.
```

Guardrail: Never: show a product outside the buyer's agreement. Stays within eligibility and consent rules; every suggestion is logged.

Human check: AI Search and Recommendation Steward reviews the output before any use.

### PR-OHS-022 Draft

```
Role: you assist the AI Search and Recommendation Steward at OmniHealth. Use case: Product Recommendation Assistant (AIU-OHS-05). Using only the approved inputs below, draft the output for referring physicians and clinics about wellness programme invitations. Mark anything you are unsure of.
```

Guardrail: Never: show a product outside the buyer's agreement. Stays within eligibility and consent rules; every suggestion is logged.

Human check: AI Search and Recommendation Steward reviews the output before any use.

### PR-OHS-023 Check

```
Role: you assist the AI Search and Recommendation Steward at OmniHealth. Use case: Product Recommendation Assistant (AIU-OHS-05). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: show a product outside the buyer's agreement. Stays within eligibility and consent rules; every suggestion is logged.

Human check: AI Search and Recommendation Steward reviews the output before any use.

### PR-OHS-024 Explain a result

```
Role: you assist the AI Search and Recommendation Steward at OmniHealth. Use case: Product Recommendation Assistant (AIU-OHS-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: show a product outside the buyer's agreement. Stays within eligibility and consent rules; every suggestion is logged.

Human check: AI Search and Recommendation Steward reviews the output before any use.

### PR-OHS-025 Escalate

```
Role: you assist the AI Search and Recommendation Steward at OmniHealth. Use case: Product Recommendation Assistant (AIU-OHS-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: show a product outside the buyer's agreement. Stays within eligibility and consent rules; every suggestion is logged.

Human check: AI Search and Recommendation Steward reviews the output before any use.

## AIU-OHS-06 Price Exception Advisor (Recommend)

Owner: Pricing and Promotions Lead (OHS-R05). Checks a price exception against limits and shows the margin effect for an approver.

### PR-OHS-026 Explain

```
Role: you assist the Pricing and Promotions Lead at OmniHealth. Use case: Price Exception Advisor (AIU-OHS-06). Explain in plain words what this use case does for caregivers and family contacts, and list what it must never do.
```

Guardrail: Never: approve or reject an exception. Reads price and margin data; the approver decides.

Human check: Pricing and Promotions Lead reviews the output before any use.

### PR-OHS-027 Draft

```
Role: you assist the Pricing and Promotions Lead at OmniHealth. Use case: Price Exception Advisor (AIU-OHS-06). Using only the approved inputs below, draft the output for patients and plan members about preventive-care reminders. Mark anything you are unsure of.
```

Guardrail: Never: approve or reject an exception. Reads price and margin data; the approver decides.

Human check: Pricing and Promotions Lead reviews the output before any use.

### PR-OHS-028 Check

```
Role: you assist the Pricing and Promotions Lead at OmniHealth. Use case: Price Exception Advisor (AIU-OHS-06). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: approve or reject an exception. Reads price and margin data; the approver decides.

Human check: Pricing and Promotions Lead reviews the output before any use.

### PR-OHS-029 Explain a result

```
Role: you assist the Pricing and Promotions Lead at OmniHealth. Use case: Price Exception Advisor (AIU-OHS-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve or reject an exception. Reads price and margin data; the approver decides.

Human check: Pricing and Promotions Lead reviews the output before any use.

### PR-OHS-030 Escalate

```
Role: you assist the Pricing and Promotions Lead at OmniHealth. Use case: Price Exception Advisor (AIU-OHS-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve or reject an exception. Reads price and margin data; the approver decides.

Human check: Pricing and Promotions Lead reviews the output before any use.

## AIU-OHS-07 Promotion Conflict Checker (Monitor)

Owner: AI Pricing and Promotion Owner (OHS-A04). Watches promotions for overlaps and stacking that was not approved.

### PR-OHS-031 Explain

```
Role: you assist the AI Pricing and Promotion Owner at OmniHealth. Use case: Promotion Conflict Checker (AIU-OHS-07). Explain in plain words what this use case does for referring physicians and clinics, and list what it must never do.
```

Guardrail: Never: switch a promotion on or off. Read-only; conflicts go to the promotions lead.

Human check: AI Pricing and Promotion Owner reviews the output before any use.

### PR-OHS-032 Draft

```
Role: you assist the AI Pricing and Promotion Owner at OmniHealth. Use case: Promotion Conflict Checker (AIU-OHS-07). Using only the approved inputs below, draft the output for caregivers and family contacts about appointment and follow-up outreach. Mark anything you are unsure of.
```

Guardrail: Never: switch a promotion on or off. Read-only; conflicts go to the promotions lead.

Human check: AI Pricing and Promotion Owner reviews the output before any use.

### PR-OHS-033 Check

```
Role: you assist the AI Pricing and Promotion Owner at OmniHealth. Use case: Promotion Conflict Checker (AIU-OHS-07). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: switch a promotion on or off. Read-only; conflicts go to the promotions lead.

Human check: AI Pricing and Promotion Owner reviews the output before any use.

### PR-OHS-034 Explain a result

```
Role: you assist the AI Pricing and Promotion Owner at OmniHealth. Use case: Promotion Conflict Checker (AIU-OHS-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: switch a promotion on or off. Read-only; conflicts go to the promotions lead.

Human check: AI Pricing and Promotion Owner reviews the output before any use.

### PR-OHS-035 Escalate

```
Role: you assist the AI Pricing and Promotion Owner at OmniHealth. Use case: Promotion Conflict Checker (AIU-OHS-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: switch a promotion on or off. Read-only; conflicts go to the promotions lead.

Human check: AI Pricing and Promotion Owner reviews the output before any use.

## AIU-OHS-08 Payment Exception Monitor (Monitor)

Owner: Payments and Tax Compliance Lead (OHS-R11). Watches failed, duplicate and reversed payments and reports exceptions with the order reference.

### PR-OHS-036 Explain

```
Role: you assist the Payments and Tax Compliance Lead at OmniHealth. Use case: Payment Exception Monitor (AIU-OHS-08). Explain in plain words what this use case does for patients and plan members, and list what it must never do.
```

Guardrail: Never: refund or capture a payment. Read-only; exceptions go to the compliance lead.

Human check: Payments and Tax Compliance Lead reviews the output before any use.

### PR-OHS-037 Draft

```
Role: you assist the Payments and Tax Compliance Lead at OmniHealth. Use case: Payment Exception Monitor (AIU-OHS-08). Using only the approved inputs below, draft the output for referring physicians and clinics about wellness programme invitations. Mark anything you are unsure of.
```

Guardrail: Never: refund or capture a payment. Read-only; exceptions go to the compliance lead.

Human check: Payments and Tax Compliance Lead reviews the output before any use.

### PR-OHS-038 Check

```
Role: you assist the Payments and Tax Compliance Lead at OmniHealth. Use case: Payment Exception Monitor (AIU-OHS-08). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: refund or capture a payment. Read-only; exceptions go to the compliance lead.

Human check: Payments and Tax Compliance Lead reviews the output before any use.

### PR-OHS-039 Explain a result

```
Role: you assist the Payments and Tax Compliance Lead at OmniHealth. Use case: Payment Exception Monitor (AIU-OHS-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: refund or capture a payment. Read-only; exceptions go to the compliance lead.

Human check: Payments and Tax Compliance Lead reviews the output before any use.

### PR-OHS-040 Escalate

```
Role: you assist the Payments and Tax Compliance Lead at OmniHealth. Use case: Payment Exception Monitor (AIU-OHS-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: refund or capture a payment. Read-only; exceptions go to the compliance lead.

Human check: Payments and Tax Compliance Lead reviews the output before any use.

## AIU-OHS-09 Order Hand-off Checker (Monitor)

Owner: Integration Lead for Order and Stock (OHS-R10). Watches order, stock and price hand-offs for differences in products, terms or quantities.

### PR-OHS-041 Explain

```
Role: you assist the Integration Lead for Order and Stock at OmniHealth. Use case: Order Hand-off Checker (AIU-OHS-09). Explain in plain words what this use case does for caregivers and family contacts, and list what it must never do.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order and Stock reviews the output before any use.

### PR-OHS-042 Draft

```
Role: you assist the Integration Lead for Order and Stock at OmniHealth. Use case: Order Hand-off Checker (AIU-OHS-09). Using only the approved inputs below, draft the output for patients and plan members about preventive-care reminders. Mark anything you are unsure of.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order and Stock reviews the output before any use.

### PR-OHS-043 Check

```
Role: you assist the Integration Lead for Order and Stock at OmniHealth. Use case: Order Hand-off Checker (AIU-OHS-09). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order and Stock reviews the output before any use.

### PR-OHS-044 Explain a result

```
Role: you assist the Integration Lead for Order and Stock at OmniHealth. Use case: Order Hand-off Checker (AIU-OHS-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order and Stock reviews the output before any use.

### PR-OHS-045 Escalate

```
Role: you assist the Integration Lead for Order and Stock at OmniHealth. Use case: Order Hand-off Checker (AIU-OHS-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit an order. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Order and Stock reviews the output before any use.

## AIU-OHS-10 Fulfilment Promise Advisor (Recommend)

Owner: Order Management and Fulfilment Lead (OHS-R07). Suggests a delivery promise and sourcing option with the reason, for a person to accept.

### PR-OHS-046 Explain

```
Role: you assist the Order Management and Fulfilment Lead at OmniHealth. Use case: Fulfilment Promise Advisor (AIU-OHS-10). Explain in plain words what this use case does for referring physicians and clinics, and list what it must never do.
```

Guardrail: Never: commit a delivery date to a buyer. Suggestions only; stock and capacity data are read-only.

Human check: Order Management and Fulfilment Lead reviews the output before any use.

### PR-OHS-047 Draft

```
Role: you assist the Order Management and Fulfilment Lead at OmniHealth. Use case: Fulfilment Promise Advisor (AIU-OHS-10). Using only the approved inputs below, draft the output for caregivers and family contacts about appointment and follow-up outreach. Mark anything you are unsure of.
```

Guardrail: Never: commit a delivery date to a buyer. Suggestions only; stock and capacity data are read-only.

Human check: Order Management and Fulfilment Lead reviews the output before any use.

### PR-OHS-048 Check

```
Role: you assist the Order Management and Fulfilment Lead at OmniHealth. Use case: Fulfilment Promise Advisor (AIU-OHS-10). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: commit a delivery date to a buyer. Suggestions only; stock and capacity data are read-only.

Human check: Order Management and Fulfilment Lead reviews the output before any use.

### PR-OHS-049 Explain a result

```
Role: you assist the Order Management and Fulfilment Lead at OmniHealth. Use case: Fulfilment Promise Advisor (AIU-OHS-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: commit a delivery date to a buyer. Suggestions only; stock and capacity data are read-only.

Human check: Order Management and Fulfilment Lead reviews the output before any use.

### PR-OHS-050 Escalate

```
Role: you assist the Order Management and Fulfilment Lead at OmniHealth. Use case: Fulfilment Promise Advisor (AIU-OHS-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: commit a delivery date to a buyer. Suggestions only; stock and capacity data are read-only.

Human check: Order Management and Fulfilment Lead reviews the output before any use.

## AIU-OHS-11 B2B Reorder Assistant (Draft)

Owner: B2B Account and Channel Manager (OHS-R06). Drafts a reorder list from a buyer's history for the buyer to check and submit.

### PR-OHS-051 Explain

```
Role: you assist the B2B Account and Channel Manager at OmniHealth. Use case: B2B Reorder Assistant (AIU-OHS-11). Explain in plain words what this use case does for patients and plan members, and list what it must never do.
```

Guardrail: Never: place an order. Uses the buyer's own history only; the buyer confirms.

Human check: B2B Account and Channel Manager reviews the output before any use.

### PR-OHS-052 Draft

```
Role: you assist the B2B Account and Channel Manager at OmniHealth. Use case: B2B Reorder Assistant (AIU-OHS-11). Using only the approved inputs below, draft the output for referring physicians and clinics about wellness programme invitations. Mark anything you are unsure of.
```

Guardrail: Never: place an order. Uses the buyer's own history only; the buyer confirms.

Human check: B2B Account and Channel Manager reviews the output before any use.

### PR-OHS-053 Check

```
Role: you assist the B2B Account and Channel Manager at OmniHealth. Use case: B2B Reorder Assistant (AIU-OHS-11). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: place an order. Uses the buyer's own history only; the buyer confirms.

Human check: B2B Account and Channel Manager reviews the output before any use.

### PR-OHS-054 Explain a result

```
Role: you assist the B2B Account and Channel Manager at OmniHealth. Use case: B2B Reorder Assistant (AIU-OHS-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: place an order. Uses the buyer's own history only; the buyer confirms.

Human check: B2B Account and Channel Manager reviews the output before any use.

### PR-OHS-055 Escalate

```
Role: you assist the B2B Account and Channel Manager at OmniHealth. Use case: B2B Reorder Assistant (AIU-OHS-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: place an order. Uses the buyer's own history only; the buyer confirms.

Human check: B2B Account and Channel Manager reviews the output before any use.

## AIU-OHS-12 Agent Assist Briefer (Draft)

Owner: Digital Customer Care Lead (OHS-R08). Drafts a short customer brief from orders, baskets and cases for an agent to check.

### PR-OHS-056 Explain

```
Role: you assist the Digital Customer Care Lead at OmniHealth. Use case: Agent Assist Briefer (AIU-OHS-12). Explain in plain words what this use case does for caregivers and family contacts, and list what it must never do.
```

Guardrail: Never: contact the customer or change an order. Uses supplied records only; the agent reviews.

Human check: Digital Customer Care Lead reviews the output before any use.

### PR-OHS-057 Draft

```
Role: you assist the Digital Customer Care Lead at OmniHealth. Use case: Agent Assist Briefer (AIU-OHS-12). Using only the approved inputs below, draft the output for patients and plan members about preventive-care reminders. Mark anything you are unsure of.
```

Guardrail: Never: contact the customer or change an order. Uses supplied records only; the agent reviews.

Human check: Digital Customer Care Lead reviews the output before any use.

### PR-OHS-058 Check

```
Role: you assist the Digital Customer Care Lead at OmniHealth. Use case: Agent Assist Briefer (AIU-OHS-12). Check the draft below against the rules in health-data privacy law, explicit consent for any health-related message and the ban on unapproved clinical claims. List each problem with the line it affects.
```

Guardrail: Never: contact the customer or change an order. Uses supplied records only; the agent reviews.

Human check: Digital Customer Care Lead reviews the output before any use.

### PR-OHS-059 Explain a result

```
Role: you assist the Digital Customer Care Lead at OmniHealth. Use case: Agent Assist Briefer (AIU-OHS-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: contact the customer or change an order. Uses supplied records only; the agent reviews.

Human check: Digital Customer Care Lead reviews the output before any use.

### PR-OHS-060 Escalate

```
Role: you assist the Digital Customer Care Lead at OmniHealth. Use case: Agent Assist Briefer (AIU-OHS-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact the customer or change an order. Uses supplied records only; the agent reviews.

Human check: Digital Customer Care Lead reviews the output before any use.
