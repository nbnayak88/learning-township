# OmniDaily AI prompt library (CRM12)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-ODG-01 Interface Catalogue Checker (Monitor)

Owner: AI Interface Catalogue Steward (ODG-A01). Compares the catalogue with the flows actually running and reports interfaces with no owner or no reader.

### PR-ODG-001 Explain

```
Role: you assist the AI Interface Catalogue Steward at OmniDaily. Use case: Interface Catalogue Checker (AIU-ODG-01). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: change or retire an interface. Read-only; findings go to the steward.

Human check: AI Interface Catalogue Steward reviews the output before any use.

### PR-ODG-002 Draft

```
Role: you assist the AI Interface Catalogue Steward at OmniDaily. Use case: Interface Catalogue Checker (AIU-ODG-01). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: change or retire an interface. Read-only; findings go to the steward.

Human check: AI Interface Catalogue Steward reviews the output before any use.

### PR-ODG-003 Check

```
Role: you assist the AI Interface Catalogue Steward at OmniDaily. Use case: Interface Catalogue Checker (AIU-ODG-01). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: change or retire an interface. Read-only; findings go to the steward.

Human check: AI Interface Catalogue Steward reviews the output before any use.

### PR-ODG-004 Explain a result

```
Role: you assist the AI Interface Catalogue Steward at OmniDaily. Use case: Interface Catalogue Checker (AIU-ODG-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change or retire an interface. Read-only; findings go to the steward.

Human check: AI Interface Catalogue Steward reviews the output before any use.

### PR-ODG-005 Escalate

```
Role: you assist the AI Interface Catalogue Steward at OmniDaily. Use case: Interface Catalogue Checker (AIU-ODG-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or retire an interface. Read-only; findings go to the steward.

Human check: AI Interface Catalogue Steward reviews the output before any use.

## AIU-ODG-02 Mapping Suggestion Drafter (Draft)

Owner: Integration Developer (ODG-R06). Drafts a field mapping from the two schemas and the owner's rules, for a developer to check.

### PR-ODG-006 Explain

```
Role: you assist the Integration Developer at OmniDaily. Use case: Mapping Suggestion Drafter (AIU-ODG-02). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: deploy a mapping. Uses supplied schemas only; the developer reviews.

Human check: Integration Developer reviews the output before any use.

### PR-ODG-007 Draft

```
Role: you assist the Integration Developer at OmniDaily. Use case: Mapping Suggestion Drafter (AIU-ODG-02). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: deploy a mapping. Uses supplied schemas only; the developer reviews.

Human check: Integration Developer reviews the output before any use.

### PR-ODG-008 Check

```
Role: you assist the Integration Developer at OmniDaily. Use case: Mapping Suggestion Drafter (AIU-ODG-02). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: deploy a mapping. Uses supplied schemas only; the developer reviews.

Human check: Integration Developer reviews the output before any use.

### PR-ODG-009 Explain a result

```
Role: you assist the Integration Developer at OmniDaily. Use case: Mapping Suggestion Drafter (AIU-ODG-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: deploy a mapping. Uses supplied schemas only; the developer reviews.

Human check: Integration Developer reviews the output before any use.

### PR-ODG-010 Escalate

```
Role: you assist the Integration Developer at OmniDaily. Use case: Mapping Suggestion Drafter (AIU-ODG-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: deploy a mapping. Uses supplied schemas only; the developer reviews.

Human check: Integration Developer reviews the output before any use.

## AIU-ODG-03 Unmatched Customer Finder (Recommend)

Owner: Customer Master Data Steward (ODG-R08). Suggests likely matches for customer records that share no key, with the reasons, for the steward to accept.

### PR-ODG-011 Explain

```
Role: you assist the Customer Master Data Steward at OmniDaily. Use case: Unmatched Customer Finder (AIU-ODG-03). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: merge or change a record. Suggestions only; the steward decides.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-ODG-012 Draft

```
Role: you assist the Customer Master Data Steward at OmniDaily. Use case: Unmatched Customer Finder (AIU-ODG-03). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: merge or change a record. Suggestions only; the steward decides.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-ODG-013 Check

```
Role: you assist the Customer Master Data Steward at OmniDaily. Use case: Unmatched Customer Finder (AIU-ODG-03). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: merge or change a record. Suggestions only; the steward decides.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-ODG-014 Explain a result

```
Role: you assist the Customer Master Data Steward at OmniDaily. Use case: Unmatched Customer Finder (AIU-ODG-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or change a record. Suggestions only; the steward decides.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-ODG-015 Escalate

```
Role: you assist the Customer Master Data Steward at OmniDaily. Use case: Unmatched Customer Finder (AIU-ODG-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or change a record. Suggestions only; the steward decides.

Human check: Customer Master Data Steward reviews the output before any use.

## AIU-ODG-04 Failed Message Triage (Recommend)

Owner: Integration Operations Lead (ODG-R11). Groups failed messages by cause and suggests which can be retried safely, for the operations lead to approve.

### PR-ODG-016 Explain

```
Role: you assist the Integration Operations Lead at OmniDaily. Use case: Failed Message Triage (AIU-ODG-04). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: retry or delete a message. Reads failure logs; the operations lead decides.

Human check: Integration Operations Lead reviews the output before any use.

### PR-ODG-017 Draft

```
Role: you assist the Integration Operations Lead at OmniDaily. Use case: Failed Message Triage (AIU-ODG-04). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: retry or delete a message. Reads failure logs; the operations lead decides.

Human check: Integration Operations Lead reviews the output before any use.

### PR-ODG-018 Check

```
Role: you assist the Integration Operations Lead at OmniDaily. Use case: Failed Message Triage (AIU-ODG-04). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: retry or delete a message. Reads failure logs; the operations lead decides.

Human check: Integration Operations Lead reviews the output before any use.

### PR-ODG-019 Explain a result

```
Role: you assist the Integration Operations Lead at OmniDaily. Use case: Failed Message Triage (AIU-ODG-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: retry or delete a message. Reads failure logs; the operations lead decides.

Human check: Integration Operations Lead reviews the output before any use.

### PR-ODG-020 Escalate

```
Role: you assist the Integration Operations Lead at OmniDaily. Use case: Failed Message Triage (AIU-ODG-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retry or delete a message. Reads failure logs; the operations lead decides.

Human check: Integration Operations Lead reviews the output before any use.

## AIU-ODG-05 Reconciliation Reporter (Monitor)

Owner: AI Reconciliation Owner (ODG-A04). Compares counts and values sent with those received each day and reports differences with likely causes.

### PR-ODG-021 Explain

```
Role: you assist the AI Reconciliation Owner at OmniDaily. Use case: Reconciliation Reporter (AIU-ODG-05). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: correct a record. Read-only; findings go to the reconciliation owner.

Human check: AI Reconciliation Owner reviews the output before any use.

### PR-ODG-022 Draft

```
Role: you assist the AI Reconciliation Owner at OmniDaily. Use case: Reconciliation Reporter (AIU-ODG-05). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: correct a record. Read-only; findings go to the reconciliation owner.

Human check: AI Reconciliation Owner reviews the output before any use.

### PR-ODG-023 Check

```
Role: you assist the AI Reconciliation Owner at OmniDaily. Use case: Reconciliation Reporter (AIU-ODG-05). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: correct a record. Read-only; findings go to the reconciliation owner.

Human check: AI Reconciliation Owner reviews the output before any use.

### PR-ODG-024 Explain a result

```
Role: you assist the AI Reconciliation Owner at OmniDaily. Use case: Reconciliation Reporter (AIU-ODG-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: correct a record. Read-only; findings go to the reconciliation owner.

Human check: AI Reconciliation Owner reviews the output before any use.

### PR-ODG-025 Escalate

```
Role: you assist the AI Reconciliation Owner at OmniDaily. Use case: Reconciliation Reporter (AIU-ODG-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: correct a record. Read-only; findings go to the reconciliation owner.

Human check: AI Reconciliation Owner reviews the output before any use.

## AIU-ODG-06 Event Delay Monitor (Monitor)

Owner: API and Event Product Manager (ODG-R07). Watches the delay between an event and its arrival and flags receivers beyond the agreed limit.

### PR-ODG-026 Explain

```
Role: you assist the API and Event Product Manager at OmniDaily. Use case: Event Delay Monitor (AIU-ODG-06). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: change an event or a receiver. Read-only; flags go to the product manager.

Human check: API and Event Product Manager reviews the output before any use.

### PR-ODG-027 Draft

```
Role: you assist the API and Event Product Manager at OmniDaily. Use case: Event Delay Monitor (AIU-ODG-06). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: change an event or a receiver. Read-only; flags go to the product manager.

Human check: API and Event Product Manager reviews the output before any use.

### PR-ODG-028 Check

```
Role: you assist the API and Event Product Manager at OmniDaily. Use case: Event Delay Monitor (AIU-ODG-06). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: change an event or a receiver. Read-only; flags go to the product manager.

Human check: API and Event Product Manager reviews the output before any use.

### PR-ODG-029 Explain a result

```
Role: you assist the API and Event Product Manager at OmniDaily. Use case: Event Delay Monitor (AIU-ODG-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change an event or a receiver. Read-only; flags go to the product manager.

Human check: API and Event Product Manager reviews the output before any use.

### PR-ODG-030 Escalate

```
Role: you assist the API and Event Product Manager at OmniDaily. Use case: Event Delay Monitor (AIU-ODG-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change an event or a receiver. Read-only; flags go to the product manager.

Human check: API and Event Product Manager reviews the output before any use.

## AIU-ODG-07 API Change Impact Reviewer (Recommend)

Owner: API and Event Product Manager (ODG-R07). Lists the consumers affected by a proposed API change, with the dates, for the product manager to use.

### PR-ODG-031 Explain

```
Role: you assist the API and Event Product Manager at OmniDaily. Use case: API Change Impact Reviewer (AIU-ODG-07). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: publish or withdraw an api. Reads the consumer list; the product manager decides.

Human check: API and Event Product Manager reviews the output before any use.

### PR-ODG-032 Draft

```
Role: you assist the API and Event Product Manager at OmniDaily. Use case: API Change Impact Reviewer (AIU-ODG-07). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: publish or withdraw an api. Reads the consumer list; the product manager decides.

Human check: API and Event Product Manager reviews the output before any use.

### PR-ODG-033 Check

```
Role: you assist the API and Event Product Manager at OmniDaily. Use case: API Change Impact Reviewer (AIU-ODG-07). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: publish or withdraw an api. Reads the consumer list; the product manager decides.

Human check: API and Event Product Manager reviews the output before any use.

### PR-ODG-034 Explain a result

```
Role: you assist the API and Event Product Manager at OmniDaily. Use case: API Change Impact Reviewer (AIU-ODG-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or withdraw an api. Reads the consumer list; the product manager decides.

Human check: API and Event Product Manager reviews the output before any use.

### PR-ODG-035 Escalate

```
Role: you assist the API and Event Product Manager at OmniDaily. Use case: API Change Impact Reviewer (AIU-ODG-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or withdraw an api. Reads the consumer list; the product manager decides.

Human check: API and Event Product Manager reviews the output before any use.

## AIU-ODG-08 Secret Expiry Monitor (Monitor)

Owner: Integration Security and Access Lead (ODG-R10). Watches keys and certificates for expiry and reports those due soon with their owners.

### PR-ODG-036 Explain

```
Role: you assist the Integration Security and Access Lead at OmniDaily. Use case: Secret Expiry Monitor (AIU-ODG-08). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: rotate or delete a secret. Read-only; findings go to the security lead.

Human check: Integration Security and Access Lead reviews the output before any use.

### PR-ODG-037 Draft

```
Role: you assist the Integration Security and Access Lead at OmniDaily. Use case: Secret Expiry Monitor (AIU-ODG-08). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: rotate or delete a secret. Read-only; findings go to the security lead.

Human check: Integration Security and Access Lead reviews the output before any use.

### PR-ODG-038 Check

```
Role: you assist the Integration Security and Access Lead at OmniDaily. Use case: Secret Expiry Monitor (AIU-ODG-08). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: rotate or delete a secret. Read-only; findings go to the security lead.

Human check: Integration Security and Access Lead reviews the output before any use.

### PR-ODG-039 Explain a result

```
Role: you assist the Integration Security and Access Lead at OmniDaily. Use case: Secret Expiry Monitor (AIU-ODG-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: rotate or delete a secret. Read-only; findings go to the security lead.

Human check: Integration Security and Access Lead reviews the output before any use.

### PR-ODG-040 Escalate

```
Role: you assist the Integration Security and Access Lead at OmniDaily. Use case: Secret Expiry Monitor (AIU-ODG-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rotate or delete a secret. Read-only; findings go to the security lead.

Human check: Integration Security and Access Lead reviews the output before any use.

## AIU-ODG-09 Region and Consent Checker (Monitor)

Owner: Data Protection and Compliance Officer (ODG-R12). Checks flows that move customer data between regions against the stated rules and reports exceptions.

### PR-ODG-041 Explain

```
Role: you assist the Data Protection and Compliance Officer at OmniDaily. Use case: Region and Consent Checker (AIU-ODG-09). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: stop a flow or change a rule. Read-only; findings go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-ODG-042 Draft

```
Role: you assist the Data Protection and Compliance Officer at OmniDaily. Use case: Region and Consent Checker (AIU-ODG-09). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: stop a flow or change a rule. Read-only; findings go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-ODG-043 Check

```
Role: you assist the Data Protection and Compliance Officer at OmniDaily. Use case: Region and Consent Checker (AIU-ODG-09). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: stop a flow or change a rule. Read-only; findings go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-ODG-044 Explain a result

```
Role: you assist the Data Protection and Compliance Officer at OmniDaily. Use case: Region and Consent Checker (AIU-ODG-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: stop a flow or change a rule. Read-only; findings go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-ODG-045 Escalate

```
Role: you assist the Data Protection and Compliance Officer at OmniDaily. Use case: Region and Consent Checker (AIU-ODG-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: stop a flow or change a rule. Read-only; findings go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

## AIU-ODG-10 Release Test Drafter (Draft)

Owner: Integration Quality and Test Lead (ODG-R09). Drafts test cases for a changed flow from its design and past failures, for the test lead to check.

### PR-ODG-046 Explain

```
Role: you assist the Integration Quality and Test Lead at OmniDaily. Use case: Release Test Drafter (AIU-ODG-10). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: release a change. Uses supplied designs only; the test lead reviews.

Human check: Integration Quality and Test Lead reviews the output before any use.

### PR-ODG-047 Draft

```
Role: you assist the Integration Quality and Test Lead at OmniDaily. Use case: Release Test Drafter (AIU-ODG-10). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: release a change. Uses supplied designs only; the test lead reviews.

Human check: Integration Quality and Test Lead reviews the output before any use.

### PR-ODG-048 Check

```
Role: you assist the Integration Quality and Test Lead at OmniDaily. Use case: Release Test Drafter (AIU-ODG-10). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: release a change. Uses supplied designs only; the test lead reviews.

Human check: Integration Quality and Test Lead reviews the output before any use.

### PR-ODG-049 Explain a result

```
Role: you assist the Integration Quality and Test Lead at OmniDaily. Use case: Release Test Drafter (AIU-ODG-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release a change. Uses supplied designs only; the test lead reviews.

Human check: Integration Quality and Test Lead reviews the output before any use.

### PR-ODG-050 Escalate

```
Role: you assist the Integration Quality and Test Lead at OmniDaily. Use case: Release Test Drafter (AIU-ODG-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a change. Uses supplied designs only; the test lead reviews.

Human check: Integration Quality and Test Lead reviews the output before any use.

## AIU-ODG-11 Incident Summary Drafter (Draft)

Owner: Integration Operations Lead (ODG-R11). Drafts an incident summary with the cause, the customers affected and the fix, for the operations lead to check.

### PR-ODG-051 Explain

```
Role: you assist the Integration Operations Lead at OmniDaily. Use case: Incident Summary Drafter (AIU-ODG-11). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: send a notice to customers. Uses supplied logs only; the operations lead reviews.

Human check: Integration Operations Lead reviews the output before any use.

### PR-ODG-052 Draft

```
Role: you assist the Integration Operations Lead at OmniDaily. Use case: Incident Summary Drafter (AIU-ODG-11). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: send a notice to customers. Uses supplied logs only; the operations lead reviews.

Human check: Integration Operations Lead reviews the output before any use.

### PR-ODG-053 Check

```
Role: you assist the Integration Operations Lead at OmniDaily. Use case: Incident Summary Drafter (AIU-ODG-11). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: send a notice to customers. Uses supplied logs only; the operations lead reviews.

Human check: Integration Operations Lead reviews the output before any use.

### PR-ODG-054 Explain a result

```
Role: you assist the Integration Operations Lead at OmniDaily. Use case: Incident Summary Drafter (AIU-ODG-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a notice to customers. Uses supplied logs only; the operations lead reviews.

Human check: Integration Operations Lead reviews the output before any use.

### PR-ODG-055 Escalate

```
Role: you assist the Integration Operations Lead at OmniDaily. Use case: Incident Summary Drafter (AIU-ODG-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a notice to customers. Uses supplied logs only; the operations lead reviews.

Human check: Integration Operations Lead reviews the output before any use.

## AIU-ODG-12 Flow Cost and Use Reporter (Monitor)

Owner: Integration Product Owner for Customer Process (ODG-R02). Reports volume, failure rate and cost for each flow, labelled as scenario or measured.

### PR-ODG-056 Explain

```
Role: you assist the Integration Product Owner for Customer Process at OmniDaily. Use case: Flow Cost and Use Reporter (AIU-ODG-12). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: retire a flow. Read-only; findings go to the product owner.

Human check: Integration Product Owner for Customer Process reviews the output before any use.

### PR-ODG-057 Draft

```
Role: you assist the Integration Product Owner for Customer Process at OmniDaily. Use case: Flow Cost and Use Reporter (AIU-ODG-12). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: retire a flow. Read-only; findings go to the product owner.

Human check: Integration Product Owner for Customer Process reviews the output before any use.

### PR-ODG-058 Check

```
Role: you assist the Integration Product Owner for Customer Process at OmniDaily. Use case: Flow Cost and Use Reporter (AIU-ODG-12). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: retire a flow. Read-only; findings go to the product owner.

Human check: Integration Product Owner for Customer Process reviews the output before any use.

### PR-ODG-059 Explain a result

```
Role: you assist the Integration Product Owner for Customer Process at OmniDaily. Use case: Flow Cost and Use Reporter (AIU-ODG-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: retire a flow. Read-only; findings go to the product owner.

Human check: Integration Product Owner for Customer Process reviews the output before any use.

### PR-ODG-060 Escalate

```
Role: you assist the Integration Product Owner for Customer Process at OmniDaily. Use case: Flow Cost and Use Reporter (AIU-ODG-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retire a flow. Read-only; findings go to the product owner.

Human check: Integration Product Owner for Customer Process reviews the output before any use.
