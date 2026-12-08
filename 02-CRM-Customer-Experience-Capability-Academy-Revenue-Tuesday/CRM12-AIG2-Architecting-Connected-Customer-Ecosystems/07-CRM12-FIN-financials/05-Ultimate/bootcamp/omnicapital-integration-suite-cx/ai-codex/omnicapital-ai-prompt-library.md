# OmniCapital AI prompt library (CRM12)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OCF-01 Interface Catalogue Checker (Monitor)

Owner: AI Interface Catalogue Steward (OCF-A01). Compares the catalogue with the flows actually running and reports interfaces with no owner or no reader.

### PR-OCF-001 Explain

```
Role: you assist the AI Interface Catalogue Steward at OmniCapital. Use case: Interface Catalogue Checker (AIU-OCF-01). Explain in plain words what this use case does for small-business account holders, and list what it must never do.
```

Guardrail: Never: change or retire an interface. Read-only; findings go to the steward.

Human check: AI Interface Catalogue Steward reviews the output before any use.

### PR-OCF-002 Draft

```
Role: you assist the AI Interface Catalogue Steward at OmniCapital. Use case: Interface Catalogue Checker (AIU-OCF-01). Using only the approved inputs below, draft the output for wealth and insurance clients about insurance renewal and cover reviews. Mark anything you are unsure of.
```

Guardrail: Never: change or retire an interface. Read-only; findings go to the steward.

Human check: AI Interface Catalogue Steward reviews the output before any use.

### PR-OCF-003 Check

```
Role: you assist the AI Interface Catalogue Steward at OmniCapital. Use case: Interface Catalogue Checker (AIU-OCF-01). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: change or retire an interface. Read-only; findings go to the steward.

Human check: AI Interface Catalogue Steward reviews the output before any use.

### PR-OCF-004 Explain a result

```
Role: you assist the AI Interface Catalogue Steward at OmniCapital. Use case: Interface Catalogue Checker (AIU-OCF-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change or retire an interface. Read-only; findings go to the steward.

Human check: AI Interface Catalogue Steward reviews the output before any use.

### PR-OCF-005 Escalate

```
Role: you assist the AI Interface Catalogue Steward at OmniCapital. Use case: Interface Catalogue Checker (AIU-OCF-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or retire an interface. Read-only; findings go to the steward.

Human check: AI Interface Catalogue Steward reviews the output before any use.

## AIU-OCF-02 Mapping Suggestion Drafter (Draft)

Owner: Integration Developer (OCF-R06). Drafts a field mapping from the two schemas and the owner's rules, for a developer to check.

### PR-OCF-006 Explain

```
Role: you assist the Integration Developer at OmniCapital. Use case: Mapping Suggestion Drafter (AIU-OCF-02). Explain in plain words what this use case does for retail banking customers, and list what it must never do.
```

Guardrail: Never: deploy a mapping. Uses supplied schemas only; the developer reviews.

Human check: Integration Developer reviews the output before any use.

### PR-OCF-007 Draft

```
Role: you assist the Integration Developer at OmniCapital. Use case: Mapping Suggestion Drafter (AIU-OCF-02). Using only the approved inputs below, draft the output for small-business account holders about card and payment features. Mark anything you are unsure of.
```

Guardrail: Never: deploy a mapping. Uses supplied schemas only; the developer reviews.

Human check: Integration Developer reviews the output before any use.

### PR-OCF-008 Check

```
Role: you assist the Integration Developer at OmniCapital. Use case: Mapping Suggestion Drafter (AIU-OCF-02). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: deploy a mapping. Uses supplied schemas only; the developer reviews.

Human check: Integration Developer reviews the output before any use.

### PR-OCF-009 Explain a result

```
Role: you assist the Integration Developer at OmniCapital. Use case: Mapping Suggestion Drafter (AIU-OCF-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: deploy a mapping. Uses supplied schemas only; the developer reviews.

Human check: Integration Developer reviews the output before any use.

### PR-OCF-010 Escalate

```
Role: you assist the Integration Developer at OmniCapital. Use case: Mapping Suggestion Drafter (AIU-OCF-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: deploy a mapping. Uses supplied schemas only; the developer reviews.

Human check: Integration Developer reviews the output before any use.

## AIU-OCF-03 Unmatched Customer Finder (Recommend)

Owner: Customer Master Data Steward (OCF-R08). Suggests likely matches for customer records that share no key, with the reasons, for the steward to accept.

### PR-OCF-011 Explain

```
Role: you assist the Customer Master Data Steward at OmniCapital. Use case: Unmatched Customer Finder (AIU-OCF-03). Explain in plain words what this use case does for wealth and insurance clients, and list what it must never do.
```

Guardrail: Never: merge or change a record. Suggestions only; the steward decides.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OCF-012 Draft

```
Role: you assist the Customer Master Data Steward at OmniCapital. Use case: Unmatched Customer Finder (AIU-OCF-03). Using only the approved inputs below, draft the output for retail banking customers about savings and deposit offers. Mark anything you are unsure of.
```

Guardrail: Never: merge or change a record. Suggestions only; the steward decides.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OCF-013 Check

```
Role: you assist the Customer Master Data Steward at OmniCapital. Use case: Unmatched Customer Finder (AIU-OCF-03). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: merge or change a record. Suggestions only; the steward decides.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OCF-014 Explain a result

```
Role: you assist the Customer Master Data Steward at OmniCapital. Use case: Unmatched Customer Finder (AIU-OCF-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or change a record. Suggestions only; the steward decides.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OCF-015 Escalate

```
Role: you assist the Customer Master Data Steward at OmniCapital. Use case: Unmatched Customer Finder (AIU-OCF-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or change a record. Suggestions only; the steward decides.

Human check: Customer Master Data Steward reviews the output before any use.

## AIU-OCF-04 Failed Message Triage (Recommend)

Owner: Integration Operations Lead (OCF-R11). Groups failed messages by cause and suggests which can be retried safely, for the operations lead to approve.

### PR-OCF-016 Explain

```
Role: you assist the Integration Operations Lead at OmniCapital. Use case: Failed Message Triage (AIU-OCF-04). Explain in plain words what this use case does for small-business account holders, and list what it must never do.
```

Guardrail: Never: retry or delete a message. Reads failure logs; the operations lead decides.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OCF-017 Draft

```
Role: you assist the Integration Operations Lead at OmniCapital. Use case: Failed Message Triage (AIU-OCF-04). Using only the approved inputs below, draft the output for wealth and insurance clients about insurance renewal and cover reviews. Mark anything you are unsure of.
```

Guardrail: Never: retry or delete a message. Reads failure logs; the operations lead decides.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OCF-018 Check

```
Role: you assist the Integration Operations Lead at OmniCapital. Use case: Failed Message Triage (AIU-OCF-04). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: retry or delete a message. Reads failure logs; the operations lead decides.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OCF-019 Explain a result

```
Role: you assist the Integration Operations Lead at OmniCapital. Use case: Failed Message Triage (AIU-OCF-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: retry or delete a message. Reads failure logs; the operations lead decides.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OCF-020 Escalate

```
Role: you assist the Integration Operations Lead at OmniCapital. Use case: Failed Message Triage (AIU-OCF-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retry or delete a message. Reads failure logs; the operations lead decides.

Human check: Integration Operations Lead reviews the output before any use.

## AIU-OCF-05 Reconciliation Reporter (Monitor)

Owner: AI Reconciliation Owner (OCF-A04). Compares counts and values sent with those received each day and reports differences with likely causes.

### PR-OCF-021 Explain

```
Role: you assist the AI Reconciliation Owner at OmniCapital. Use case: Reconciliation Reporter (AIU-OCF-05). Explain in plain words what this use case does for retail banking customers, and list what it must never do.
```

Guardrail: Never: correct a record. Read-only; findings go to the reconciliation owner.

Human check: AI Reconciliation Owner reviews the output before any use.

### PR-OCF-022 Draft

```
Role: you assist the AI Reconciliation Owner at OmniCapital. Use case: Reconciliation Reporter (AIU-OCF-05). Using only the approved inputs below, draft the output for small-business account holders about card and payment features. Mark anything you are unsure of.
```

Guardrail: Never: correct a record. Read-only; findings go to the reconciliation owner.

Human check: AI Reconciliation Owner reviews the output before any use.

### PR-OCF-023 Check

```
Role: you assist the AI Reconciliation Owner at OmniCapital. Use case: Reconciliation Reporter (AIU-OCF-05). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: correct a record. Read-only; findings go to the reconciliation owner.

Human check: AI Reconciliation Owner reviews the output before any use.

### PR-OCF-024 Explain a result

```
Role: you assist the AI Reconciliation Owner at OmniCapital. Use case: Reconciliation Reporter (AIU-OCF-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: correct a record. Read-only; findings go to the reconciliation owner.

Human check: AI Reconciliation Owner reviews the output before any use.

### PR-OCF-025 Escalate

```
Role: you assist the AI Reconciliation Owner at OmniCapital. Use case: Reconciliation Reporter (AIU-OCF-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: correct a record. Read-only; findings go to the reconciliation owner.

Human check: AI Reconciliation Owner reviews the output before any use.

## AIU-OCF-06 Event Delay Monitor (Monitor)

Owner: API and Event Product Manager (OCF-R07). Watches the delay between an event and its arrival and flags receivers beyond the agreed limit.

### PR-OCF-026 Explain

```
Role: you assist the API and Event Product Manager at OmniCapital. Use case: Event Delay Monitor (AIU-OCF-06). Explain in plain words what this use case does for wealth and insurance clients, and list what it must never do.
```

Guardrail: Never: change an event or a receiver. Read-only; flags go to the product manager.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OCF-027 Draft

```
Role: you assist the API and Event Product Manager at OmniCapital. Use case: Event Delay Monitor (AIU-OCF-06). Using only the approved inputs below, draft the output for retail banking customers about savings and deposit offers. Mark anything you are unsure of.
```

Guardrail: Never: change an event or a receiver. Read-only; flags go to the product manager.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OCF-028 Check

```
Role: you assist the API and Event Product Manager at OmniCapital. Use case: Event Delay Monitor (AIU-OCF-06). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: change an event or a receiver. Read-only; flags go to the product manager.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OCF-029 Explain a result

```
Role: you assist the API and Event Product Manager at OmniCapital. Use case: Event Delay Monitor (AIU-OCF-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change an event or a receiver. Read-only; flags go to the product manager.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OCF-030 Escalate

```
Role: you assist the API and Event Product Manager at OmniCapital. Use case: Event Delay Monitor (AIU-OCF-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change an event or a receiver. Read-only; flags go to the product manager.

Human check: API and Event Product Manager reviews the output before any use.

## AIU-OCF-07 API Change Impact Reviewer (Recommend)

Owner: API and Event Product Manager (OCF-R07). Lists the consumers affected by a proposed API change, with the dates, for the product manager to use.

### PR-OCF-031 Explain

```
Role: you assist the API and Event Product Manager at OmniCapital. Use case: API Change Impact Reviewer (AIU-OCF-07). Explain in plain words what this use case does for small-business account holders, and list what it must never do.
```

Guardrail: Never: publish or withdraw an api. Reads the consumer list; the product manager decides.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OCF-032 Draft

```
Role: you assist the API and Event Product Manager at OmniCapital. Use case: API Change Impact Reviewer (AIU-OCF-07). Using only the approved inputs below, draft the output for wealth and insurance clients about insurance renewal and cover reviews. Mark anything you are unsure of.
```

Guardrail: Never: publish or withdraw an api. Reads the consumer list; the product manager decides.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OCF-033 Check

```
Role: you assist the API and Event Product Manager at OmniCapital. Use case: API Change Impact Reviewer (AIU-OCF-07). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: publish or withdraw an api. Reads the consumer list; the product manager decides.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OCF-034 Explain a result

```
Role: you assist the API and Event Product Manager at OmniCapital. Use case: API Change Impact Reviewer (AIU-OCF-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or withdraw an api. Reads the consumer list; the product manager decides.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OCF-035 Escalate

```
Role: you assist the API and Event Product Manager at OmniCapital. Use case: API Change Impact Reviewer (AIU-OCF-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or withdraw an api. Reads the consumer list; the product manager decides.

Human check: API and Event Product Manager reviews the output before any use.

## AIU-OCF-08 Secret Expiry Monitor (Monitor)

Owner: Integration Security and Access Lead (OCF-R10). Watches keys and certificates for expiry and reports those due soon with their owners.

### PR-OCF-036 Explain

```
Role: you assist the Integration Security and Access Lead at OmniCapital. Use case: Secret Expiry Monitor (AIU-OCF-08). Explain in plain words what this use case does for retail banking customers, and list what it must never do.
```

Guardrail: Never: rotate or delete a secret. Read-only; findings go to the security lead.

Human check: Integration Security and Access Lead reviews the output before any use.

### PR-OCF-037 Draft

```
Role: you assist the Integration Security and Access Lead at OmniCapital. Use case: Secret Expiry Monitor (AIU-OCF-08). Using only the approved inputs below, draft the output for small-business account holders about card and payment features. Mark anything you are unsure of.
```

Guardrail: Never: rotate or delete a secret. Read-only; findings go to the security lead.

Human check: Integration Security and Access Lead reviews the output before any use.

### PR-OCF-038 Check

```
Role: you assist the Integration Security and Access Lead at OmniCapital. Use case: Secret Expiry Monitor (AIU-OCF-08). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: rotate or delete a secret. Read-only; findings go to the security lead.

Human check: Integration Security and Access Lead reviews the output before any use.

### PR-OCF-039 Explain a result

```
Role: you assist the Integration Security and Access Lead at OmniCapital. Use case: Secret Expiry Monitor (AIU-OCF-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: rotate or delete a secret. Read-only; findings go to the security lead.

Human check: Integration Security and Access Lead reviews the output before any use.

### PR-OCF-040 Escalate

```
Role: you assist the Integration Security and Access Lead at OmniCapital. Use case: Secret Expiry Monitor (AIU-OCF-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rotate or delete a secret. Read-only; findings go to the security lead.

Human check: Integration Security and Access Lead reviews the output before any use.

## AIU-OCF-09 Region and Consent Checker (Monitor)

Owner: Data Protection and Compliance Officer (OCF-R12). Checks flows that move customer data between regions against the stated rules and reports exceptions.

### PR-OCF-041 Explain

```
Role: you assist the Data Protection and Compliance Officer at OmniCapital. Use case: Region and Consent Checker (AIU-OCF-09). Explain in plain words what this use case does for wealth and insurance clients, and list what it must never do.
```

Guardrail: Never: stop a flow or change a rule. Read-only; findings go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OCF-042 Draft

```
Role: you assist the Data Protection and Compliance Officer at OmniCapital. Use case: Region and Consent Checker (AIU-OCF-09). Using only the approved inputs below, draft the output for retail banking customers about savings and deposit offers. Mark anything you are unsure of.
```

Guardrail: Never: stop a flow or change a rule. Read-only; findings go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OCF-043 Check

```
Role: you assist the Data Protection and Compliance Officer at OmniCapital. Use case: Region and Consent Checker (AIU-OCF-09). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: stop a flow or change a rule. Read-only; findings go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OCF-044 Explain a result

```
Role: you assist the Data Protection and Compliance Officer at OmniCapital. Use case: Region and Consent Checker (AIU-OCF-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: stop a flow or change a rule. Read-only; findings go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OCF-045 Escalate

```
Role: you assist the Data Protection and Compliance Officer at OmniCapital. Use case: Region and Consent Checker (AIU-OCF-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: stop a flow or change a rule. Read-only; findings go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

## AIU-OCF-10 Release Test Drafter (Draft)

Owner: Integration Quality and Test Lead (OCF-R09). Drafts test cases for a changed flow from its design and past failures, for the test lead to check.

### PR-OCF-046 Explain

```
Role: you assist the Integration Quality and Test Lead at OmniCapital. Use case: Release Test Drafter (AIU-OCF-10). Explain in plain words what this use case does for small-business account holders, and list what it must never do.
```

Guardrail: Never: release a change. Uses supplied designs only; the test lead reviews.

Human check: Integration Quality and Test Lead reviews the output before any use.

### PR-OCF-047 Draft

```
Role: you assist the Integration Quality and Test Lead at OmniCapital. Use case: Release Test Drafter (AIU-OCF-10). Using only the approved inputs below, draft the output for wealth and insurance clients about insurance renewal and cover reviews. Mark anything you are unsure of.
```

Guardrail: Never: release a change. Uses supplied designs only; the test lead reviews.

Human check: Integration Quality and Test Lead reviews the output before any use.

### PR-OCF-048 Check

```
Role: you assist the Integration Quality and Test Lead at OmniCapital. Use case: Release Test Drafter (AIU-OCF-10). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: release a change. Uses supplied designs only; the test lead reviews.

Human check: Integration Quality and Test Lead reviews the output before any use.

### PR-OCF-049 Explain a result

```
Role: you assist the Integration Quality and Test Lead at OmniCapital. Use case: Release Test Drafter (AIU-OCF-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release a change. Uses supplied designs only; the test lead reviews.

Human check: Integration Quality and Test Lead reviews the output before any use.

### PR-OCF-050 Escalate

```
Role: you assist the Integration Quality and Test Lead at OmniCapital. Use case: Release Test Drafter (AIU-OCF-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a change. Uses supplied designs only; the test lead reviews.

Human check: Integration Quality and Test Lead reviews the output before any use.

## AIU-OCF-11 Incident Summary Drafter (Draft)

Owner: Integration Operations Lead (OCF-R11). Drafts an incident summary with the cause, the customers affected and the fix, for the operations lead to check.

### PR-OCF-051 Explain

```
Role: you assist the Integration Operations Lead at OmniCapital. Use case: Incident Summary Drafter (AIU-OCF-11). Explain in plain words what this use case does for retail banking customers, and list what it must never do.
```

Guardrail: Never: send a notice to customers. Uses supplied logs only; the operations lead reviews.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OCF-052 Draft

```
Role: you assist the Integration Operations Lead at OmniCapital. Use case: Incident Summary Drafter (AIU-OCF-11). Using only the approved inputs below, draft the output for small-business account holders about card and payment features. Mark anything you are unsure of.
```

Guardrail: Never: send a notice to customers. Uses supplied logs only; the operations lead reviews.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OCF-053 Check

```
Role: you assist the Integration Operations Lead at OmniCapital. Use case: Incident Summary Drafter (AIU-OCF-11). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: send a notice to customers. Uses supplied logs only; the operations lead reviews.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OCF-054 Explain a result

```
Role: you assist the Integration Operations Lead at OmniCapital. Use case: Incident Summary Drafter (AIU-OCF-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a notice to customers. Uses supplied logs only; the operations lead reviews.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OCF-055 Escalate

```
Role: you assist the Integration Operations Lead at OmniCapital. Use case: Incident Summary Drafter (AIU-OCF-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a notice to customers. Uses supplied logs only; the operations lead reviews.

Human check: Integration Operations Lead reviews the output before any use.

## AIU-OCF-12 Flow Cost and Use Reporter (Monitor)

Owner: Integration Product Owner for Customer Process (OCF-R02). Reports volume, failure rate and cost for each flow, labelled as scenario or measured.

### PR-OCF-056 Explain

```
Role: you assist the Integration Product Owner for Customer Process at OmniCapital. Use case: Flow Cost and Use Reporter (AIU-OCF-12). Explain in plain words what this use case does for wealth and insurance clients, and list what it must never do.
```

Guardrail: Never: retire a flow. Read-only; findings go to the product owner.

Human check: Integration Product Owner for Customer Process reviews the output before any use.

### PR-OCF-057 Draft

```
Role: you assist the Integration Product Owner for Customer Process at OmniCapital. Use case: Flow Cost and Use Reporter (AIU-OCF-12). Using only the approved inputs below, draft the output for retail banking customers about savings and deposit offers. Mark anything you are unsure of.
```

Guardrail: Never: retire a flow. Read-only; findings go to the product owner.

Human check: Integration Product Owner for Customer Process reviews the output before any use.

### PR-OCF-058 Check

```
Role: you assist the Integration Product Owner for Customer Process at OmniCapital. Use case: Flow Cost and Use Reporter (AIU-OCF-12). Check the draft below against the rules in suitability and fair-treatment rules, marketing-permission rules by country and the record-keeping duty for customer communications. List each problem with the line it affects.
```

Guardrail: Never: retire a flow. Read-only; findings go to the product owner.

Human check: Integration Product Owner for Customer Process reviews the output before any use.

### PR-OCF-059 Explain a result

```
Role: you assist the Integration Product Owner for Customer Process at OmniCapital. Use case: Flow Cost and Use Reporter (AIU-OCF-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: retire a flow. Read-only; findings go to the product owner.

Human check: Integration Product Owner for Customer Process reviews the output before any use.

### PR-OCF-060 Escalate

```
Role: you assist the Integration Product Owner for Customer Process at OmniCapital. Use case: Flow Cost and Use Reporter (AIU-OCF-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retire a flow. Read-only; findings go to the product owner.

Human check: Integration Product Owner for Customer Process reviews the output before any use.
