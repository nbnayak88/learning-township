# OmniSpace AI prompt library (CRM12)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OSP-01 Interface Catalogue Checker (Monitor)

Owner: AI Interface Catalogue Steward (OSP-A01). Compares the catalogue with the flows actually running and reports interfaces with no owner or no reader.

### PR-OSP-001 Explain

```
Role: you assist the AI Interface Catalogue Steward at OmniSpace. Use case: Interface Catalogue Checker (AIU-OSP-01). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: change or retire an interface. Read-only; findings go to the steward.

Human check: AI Interface Catalogue Steward reviews the output before any use.

### PR-OSP-002 Draft

```
Role: you assist the AI Interface Catalogue Steward at OmniSpace. Use case: Interface Catalogue Checker (AIU-OSP-01). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: change or retire an interface. Read-only; findings go to the steward.

Human check: AI Interface Catalogue Steward reviews the output before any use.

### PR-OSP-003 Check

```
Role: you assist the AI Interface Catalogue Steward at OmniSpace. Use case: Interface Catalogue Checker (AIU-OSP-01). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: change or retire an interface. Read-only; findings go to the steward.

Human check: AI Interface Catalogue Steward reviews the output before any use.

### PR-OSP-004 Explain a result

```
Role: you assist the AI Interface Catalogue Steward at OmniSpace. Use case: Interface Catalogue Checker (AIU-OSP-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change or retire an interface. Read-only; findings go to the steward.

Human check: AI Interface Catalogue Steward reviews the output before any use.

### PR-OSP-005 Escalate

```
Role: you assist the AI Interface Catalogue Steward at OmniSpace. Use case: Interface Catalogue Checker (AIU-OSP-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or retire an interface. Read-only; findings go to the steward.

Human check: AI Interface Catalogue Steward reviews the output before any use.

## AIU-OSP-02 Mapping Suggestion Drafter (Draft)

Owner: Integration Developer (OSP-R06). Drafts a field mapping from the two schemas and the owner's rules, for a developer to check.

### PR-OSP-006 Explain

```
Role: you assist the Integration Developer at OmniSpace. Use case: Mapping Suggestion Drafter (AIU-OSP-02). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: deploy a mapping. Uses supplied schemas only; the developer reviews.

Human check: Integration Developer reviews the output before any use.

### PR-OSP-007 Draft

```
Role: you assist the Integration Developer at OmniSpace. Use case: Mapping Suggestion Drafter (AIU-OSP-02). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: deploy a mapping. Uses supplied schemas only; the developer reviews.

Human check: Integration Developer reviews the output before any use.

### PR-OSP-008 Check

```
Role: you assist the Integration Developer at OmniSpace. Use case: Mapping Suggestion Drafter (AIU-OSP-02). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: deploy a mapping. Uses supplied schemas only; the developer reviews.

Human check: Integration Developer reviews the output before any use.

### PR-OSP-009 Explain a result

```
Role: you assist the Integration Developer at OmniSpace. Use case: Mapping Suggestion Drafter (AIU-OSP-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: deploy a mapping. Uses supplied schemas only; the developer reviews.

Human check: Integration Developer reviews the output before any use.

### PR-OSP-010 Escalate

```
Role: you assist the Integration Developer at OmniSpace. Use case: Mapping Suggestion Drafter (AIU-OSP-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: deploy a mapping. Uses supplied schemas only; the developer reviews.

Human check: Integration Developer reviews the output before any use.

## AIU-OSP-03 Unmatched Customer Finder (Recommend)

Owner: Customer Master Data Steward (OSP-R08). Suggests likely matches for customer records that share no key, with the reasons, for the steward to accept.

### PR-OSP-011 Explain

```
Role: you assist the Customer Master Data Steward at OmniSpace. Use case: Unmatched Customer Finder (AIU-OSP-03). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: merge or change a record. Suggestions only; the steward decides.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OSP-012 Draft

```
Role: you assist the Customer Master Data Steward at OmniSpace. Use case: Unmatched Customer Finder (AIU-OSP-03). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: merge or change a record. Suggestions only; the steward decides.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OSP-013 Check

```
Role: you assist the Customer Master Data Steward at OmniSpace. Use case: Unmatched Customer Finder (AIU-OSP-03). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: merge or change a record. Suggestions only; the steward decides.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OSP-014 Explain a result

```
Role: you assist the Customer Master Data Steward at OmniSpace. Use case: Unmatched Customer Finder (AIU-OSP-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or change a record. Suggestions only; the steward decides.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OSP-015 Escalate

```
Role: you assist the Customer Master Data Steward at OmniSpace. Use case: Unmatched Customer Finder (AIU-OSP-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or change a record. Suggestions only; the steward decides.

Human check: Customer Master Data Steward reviews the output before any use.

## AIU-OSP-04 Failed Message Triage (Recommend)

Owner: Integration Operations Lead (OSP-R11). Groups failed messages by cause and suggests which can be retried safely, for the operations lead to approve.

### PR-OSP-016 Explain

```
Role: you assist the Integration Operations Lead at OmniSpace. Use case: Failed Message Triage (AIU-OSP-04). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: retry or delete a message. Reads failure logs; the operations lead decides.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OSP-017 Draft

```
Role: you assist the Integration Operations Lead at OmniSpace. Use case: Failed Message Triage (AIU-OSP-04). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: retry or delete a message. Reads failure logs; the operations lead decides.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OSP-018 Check

```
Role: you assist the Integration Operations Lead at OmniSpace. Use case: Failed Message Triage (AIU-OSP-04). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: retry or delete a message. Reads failure logs; the operations lead decides.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OSP-019 Explain a result

```
Role: you assist the Integration Operations Lead at OmniSpace. Use case: Failed Message Triage (AIU-OSP-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: retry or delete a message. Reads failure logs; the operations lead decides.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OSP-020 Escalate

```
Role: you assist the Integration Operations Lead at OmniSpace. Use case: Failed Message Triage (AIU-OSP-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retry or delete a message. Reads failure logs; the operations lead decides.

Human check: Integration Operations Lead reviews the output before any use.

## AIU-OSP-05 Reconciliation Reporter (Monitor)

Owner: AI Reconciliation Owner (OSP-A04). Compares counts and values sent with those received each day and reports differences with likely causes.

### PR-OSP-021 Explain

```
Role: you assist the AI Reconciliation Owner at OmniSpace. Use case: Reconciliation Reporter (AIU-OSP-05). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: correct a record. Read-only; findings go to the reconciliation owner.

Human check: AI Reconciliation Owner reviews the output before any use.

### PR-OSP-022 Draft

```
Role: you assist the AI Reconciliation Owner at OmniSpace. Use case: Reconciliation Reporter (AIU-OSP-05). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: correct a record. Read-only; findings go to the reconciliation owner.

Human check: AI Reconciliation Owner reviews the output before any use.

### PR-OSP-023 Check

```
Role: you assist the AI Reconciliation Owner at OmniSpace. Use case: Reconciliation Reporter (AIU-OSP-05). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: correct a record. Read-only; findings go to the reconciliation owner.

Human check: AI Reconciliation Owner reviews the output before any use.

### PR-OSP-024 Explain a result

```
Role: you assist the AI Reconciliation Owner at OmniSpace. Use case: Reconciliation Reporter (AIU-OSP-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: correct a record. Read-only; findings go to the reconciliation owner.

Human check: AI Reconciliation Owner reviews the output before any use.

### PR-OSP-025 Escalate

```
Role: you assist the AI Reconciliation Owner at OmniSpace. Use case: Reconciliation Reporter (AIU-OSP-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: correct a record. Read-only; findings go to the reconciliation owner.

Human check: AI Reconciliation Owner reviews the output before any use.

## AIU-OSP-06 Event Delay Monitor (Monitor)

Owner: API and Event Product Manager (OSP-R07). Watches the delay between an event and its arrival and flags receivers beyond the agreed limit.

### PR-OSP-026 Explain

```
Role: you assist the API and Event Product Manager at OmniSpace. Use case: Event Delay Monitor (AIU-OSP-06). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: change an event or a receiver. Read-only; flags go to the product manager.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OSP-027 Draft

```
Role: you assist the API and Event Product Manager at OmniSpace. Use case: Event Delay Monitor (AIU-OSP-06). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: change an event or a receiver. Read-only; flags go to the product manager.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OSP-028 Check

```
Role: you assist the API and Event Product Manager at OmniSpace. Use case: Event Delay Monitor (AIU-OSP-06). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: change an event or a receiver. Read-only; flags go to the product manager.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OSP-029 Explain a result

```
Role: you assist the API and Event Product Manager at OmniSpace. Use case: Event Delay Monitor (AIU-OSP-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change an event or a receiver. Read-only; flags go to the product manager.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OSP-030 Escalate

```
Role: you assist the API and Event Product Manager at OmniSpace. Use case: Event Delay Monitor (AIU-OSP-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change an event or a receiver. Read-only; flags go to the product manager.

Human check: API and Event Product Manager reviews the output before any use.

## AIU-OSP-07 API Change Impact Reviewer (Recommend)

Owner: API and Event Product Manager (OSP-R07). Lists the consumers affected by a proposed API change, with the dates, for the product manager to use.

### PR-OSP-031 Explain

```
Role: you assist the API and Event Product Manager at OmniSpace. Use case: API Change Impact Reviewer (AIU-OSP-07). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: publish or withdraw an api. Reads the consumer list; the product manager decides.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OSP-032 Draft

```
Role: you assist the API and Event Product Manager at OmniSpace. Use case: API Change Impact Reviewer (AIU-OSP-07). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: publish or withdraw an api. Reads the consumer list; the product manager decides.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OSP-033 Check

```
Role: you assist the API and Event Product Manager at OmniSpace. Use case: API Change Impact Reviewer (AIU-OSP-07). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: publish or withdraw an api. Reads the consumer list; the product manager decides.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OSP-034 Explain a result

```
Role: you assist the API and Event Product Manager at OmniSpace. Use case: API Change Impact Reviewer (AIU-OSP-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or withdraw an api. Reads the consumer list; the product manager decides.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OSP-035 Escalate

```
Role: you assist the API and Event Product Manager at OmniSpace. Use case: API Change Impact Reviewer (AIU-OSP-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or withdraw an api. Reads the consumer list; the product manager decides.

Human check: API and Event Product Manager reviews the output before any use.

## AIU-OSP-08 Secret Expiry Monitor (Monitor)

Owner: Integration Security and Access Lead (OSP-R10). Watches keys and certificates for expiry and reports those due soon with their owners.

### PR-OSP-036 Explain

```
Role: you assist the Integration Security and Access Lead at OmniSpace. Use case: Secret Expiry Monitor (AIU-OSP-08). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: rotate or delete a secret. Read-only; findings go to the security lead.

Human check: Integration Security and Access Lead reviews the output before any use.

### PR-OSP-037 Draft

```
Role: you assist the Integration Security and Access Lead at OmniSpace. Use case: Secret Expiry Monitor (AIU-OSP-08). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: rotate or delete a secret. Read-only; findings go to the security lead.

Human check: Integration Security and Access Lead reviews the output before any use.

### PR-OSP-038 Check

```
Role: you assist the Integration Security and Access Lead at OmniSpace. Use case: Secret Expiry Monitor (AIU-OSP-08). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: rotate or delete a secret. Read-only; findings go to the security lead.

Human check: Integration Security and Access Lead reviews the output before any use.

### PR-OSP-039 Explain a result

```
Role: you assist the Integration Security and Access Lead at OmniSpace. Use case: Secret Expiry Monitor (AIU-OSP-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: rotate or delete a secret. Read-only; findings go to the security lead.

Human check: Integration Security and Access Lead reviews the output before any use.

### PR-OSP-040 Escalate

```
Role: you assist the Integration Security and Access Lead at OmniSpace. Use case: Secret Expiry Monitor (AIU-OSP-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rotate or delete a secret. Read-only; findings go to the security lead.

Human check: Integration Security and Access Lead reviews the output before any use.

## AIU-OSP-09 Region and Consent Checker (Monitor)

Owner: Data Protection and Compliance Officer (OSP-R12). Checks flows that move customer data between regions against the stated rules and reports exceptions.

### PR-OSP-041 Explain

```
Role: you assist the Data Protection and Compliance Officer at OmniSpace. Use case: Region and Consent Checker (AIU-OSP-09). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: stop a flow or change a rule. Read-only; findings go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OSP-042 Draft

```
Role: you assist the Data Protection and Compliance Officer at OmniSpace. Use case: Region and Consent Checker (AIU-OSP-09). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: stop a flow or change a rule. Read-only; findings go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OSP-043 Check

```
Role: you assist the Data Protection and Compliance Officer at OmniSpace. Use case: Region and Consent Checker (AIU-OSP-09). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: stop a flow or change a rule. Read-only; findings go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OSP-044 Explain a result

```
Role: you assist the Data Protection and Compliance Officer at OmniSpace. Use case: Region and Consent Checker (AIU-OSP-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: stop a flow or change a rule. Read-only; findings go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OSP-045 Escalate

```
Role: you assist the Data Protection and Compliance Officer at OmniSpace. Use case: Region and Consent Checker (AIU-OSP-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: stop a flow or change a rule. Read-only; findings go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

## AIU-OSP-10 Release Test Drafter (Draft)

Owner: Integration Quality and Test Lead (OSP-R09). Drafts test cases for a changed flow from its design and past failures, for the test lead to check.

### PR-OSP-046 Explain

```
Role: you assist the Integration Quality and Test Lead at OmniSpace. Use case: Release Test Drafter (AIU-OSP-10). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: release a change. Uses supplied designs only; the test lead reviews.

Human check: Integration Quality and Test Lead reviews the output before any use.

### PR-OSP-047 Draft

```
Role: you assist the Integration Quality and Test Lead at OmniSpace. Use case: Release Test Drafter (AIU-OSP-10). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: release a change. Uses supplied designs only; the test lead reviews.

Human check: Integration Quality and Test Lead reviews the output before any use.

### PR-OSP-048 Check

```
Role: you assist the Integration Quality and Test Lead at OmniSpace. Use case: Release Test Drafter (AIU-OSP-10). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: release a change. Uses supplied designs only; the test lead reviews.

Human check: Integration Quality and Test Lead reviews the output before any use.

### PR-OSP-049 Explain a result

```
Role: you assist the Integration Quality and Test Lead at OmniSpace. Use case: Release Test Drafter (AIU-OSP-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release a change. Uses supplied designs only; the test lead reviews.

Human check: Integration Quality and Test Lead reviews the output before any use.

### PR-OSP-050 Escalate

```
Role: you assist the Integration Quality and Test Lead at OmniSpace. Use case: Release Test Drafter (AIU-OSP-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a change. Uses supplied designs only; the test lead reviews.

Human check: Integration Quality and Test Lead reviews the output before any use.

## AIU-OSP-11 Incident Summary Drafter (Draft)

Owner: Integration Operations Lead (OSP-R11). Drafts an incident summary with the cause, the customers affected and the fix, for the operations lead to check.

### PR-OSP-051 Explain

```
Role: you assist the Integration Operations Lead at OmniSpace. Use case: Incident Summary Drafter (AIU-OSP-11). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: send a notice to customers. Uses supplied logs only; the operations lead reviews.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OSP-052 Draft

```
Role: you assist the Integration Operations Lead at OmniSpace. Use case: Incident Summary Drafter (AIU-OSP-11). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: send a notice to customers. Uses supplied logs only; the operations lead reviews.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OSP-053 Check

```
Role: you assist the Integration Operations Lead at OmniSpace. Use case: Incident Summary Drafter (AIU-OSP-11). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: send a notice to customers. Uses supplied logs only; the operations lead reviews.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OSP-054 Explain a result

```
Role: you assist the Integration Operations Lead at OmniSpace. Use case: Incident Summary Drafter (AIU-OSP-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a notice to customers. Uses supplied logs only; the operations lead reviews.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OSP-055 Escalate

```
Role: you assist the Integration Operations Lead at OmniSpace. Use case: Incident Summary Drafter (AIU-OSP-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a notice to customers. Uses supplied logs only; the operations lead reviews.

Human check: Integration Operations Lead reviews the output before any use.

## AIU-OSP-12 Flow Cost and Use Reporter (Monitor)

Owner: Integration Product Owner for Customer Process (OSP-R02). Reports volume, failure rate and cost for each flow, labelled as scenario or measured.

### PR-OSP-056 Explain

```
Role: you assist the Integration Product Owner for Customer Process at OmniSpace. Use case: Flow Cost and Use Reporter (AIU-OSP-12). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: retire a flow. Read-only; findings go to the product owner.

Human check: Integration Product Owner for Customer Process reviews the output before any use.

### PR-OSP-057 Draft

```
Role: you assist the Integration Product Owner for Customer Process at OmniSpace. Use case: Flow Cost and Use Reporter (AIU-OSP-12). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: retire a flow. Read-only; findings go to the product owner.

Human check: Integration Product Owner for Customer Process reviews the output before any use.

### PR-OSP-058 Check

```
Role: you assist the Integration Product Owner for Customer Process at OmniSpace. Use case: Flow Cost and Use Reporter (AIU-OSP-12). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: retire a flow. Read-only; findings go to the product owner.

Human check: Integration Product Owner for Customer Process reviews the output before any use.

### PR-OSP-059 Explain a result

```
Role: you assist the Integration Product Owner for Customer Process at OmniSpace. Use case: Flow Cost and Use Reporter (AIU-OSP-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: retire a flow. Read-only; findings go to the product owner.

Human check: Integration Product Owner for Customer Process reviews the output before any use.

### PR-OSP-060 Escalate

```
Role: you assist the Integration Product Owner for Customer Process at OmniSpace. Use case: Flow Cost and Use Reporter (AIU-OSP-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retire a flow. Read-only; findings go to the product owner.

Human check: Integration Product Owner for Customer Process reviews the output before any use.
