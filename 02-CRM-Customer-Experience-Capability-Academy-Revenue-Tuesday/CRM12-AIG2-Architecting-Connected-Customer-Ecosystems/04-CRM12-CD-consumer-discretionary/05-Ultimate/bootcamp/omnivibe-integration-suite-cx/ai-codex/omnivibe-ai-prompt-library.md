# OmniVibe AI prompt library (CRM12)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVC-01 Interface Catalogue Checker (Monitor)

Owner: AI Interface Catalogue Steward (OVC-A01). Compares the catalogue with the flows actually running and reports interfaces with no owner or no reader.

### PR-OVC-001 Explain

```
Role: you assist the AI Interface Catalogue Steward at OmniVibe. Use case: Interface Catalogue Checker (AIU-OVC-01). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: change or retire an interface. Read-only; findings go to the steward.

Human check: AI Interface Catalogue Steward reviews the output before any use.

### PR-OVC-002 Draft

```
Role: you assist the AI Interface Catalogue Steward at OmniVibe. Use case: Interface Catalogue Checker (AIU-OVC-01). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: change or retire an interface. Read-only; findings go to the steward.

Human check: AI Interface Catalogue Steward reviews the output before any use.

### PR-OVC-003 Check

```
Role: you assist the AI Interface Catalogue Steward at OmniVibe. Use case: Interface Catalogue Checker (AIU-OVC-01). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: change or retire an interface. Read-only; findings go to the steward.

Human check: AI Interface Catalogue Steward reviews the output before any use.

### PR-OVC-004 Explain a result

```
Role: you assist the AI Interface Catalogue Steward at OmniVibe. Use case: Interface Catalogue Checker (AIU-OVC-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change or retire an interface. Read-only; findings go to the steward.

Human check: AI Interface Catalogue Steward reviews the output before any use.

### PR-OVC-005 Escalate

```
Role: you assist the AI Interface Catalogue Steward at OmniVibe. Use case: Interface Catalogue Checker (AIU-OVC-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or retire an interface. Read-only; findings go to the steward.

Human check: AI Interface Catalogue Steward reviews the output before any use.

## AIU-OVC-02 Mapping Suggestion Drafter (Draft)

Owner: Integration Developer (OVC-R06). Drafts a field mapping from the two schemas and the owner's rules, for a developer to check.

### PR-OVC-006 Explain

```
Role: you assist the Integration Developer at OmniVibe. Use case: Mapping Suggestion Drafter (AIU-OVC-02). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: deploy a mapping. Uses supplied schemas only; the developer reviews.

Human check: Integration Developer reviews the output before any use.

### PR-OVC-007 Draft

```
Role: you assist the Integration Developer at OmniVibe. Use case: Mapping Suggestion Drafter (AIU-OVC-02). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: deploy a mapping. Uses supplied schemas only; the developer reviews.

Human check: Integration Developer reviews the output before any use.

### PR-OVC-008 Check

```
Role: you assist the Integration Developer at OmniVibe. Use case: Mapping Suggestion Drafter (AIU-OVC-02). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: deploy a mapping. Uses supplied schemas only; the developer reviews.

Human check: Integration Developer reviews the output before any use.

### PR-OVC-009 Explain a result

```
Role: you assist the Integration Developer at OmniVibe. Use case: Mapping Suggestion Drafter (AIU-OVC-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: deploy a mapping. Uses supplied schemas only; the developer reviews.

Human check: Integration Developer reviews the output before any use.

### PR-OVC-010 Escalate

```
Role: you assist the Integration Developer at OmniVibe. Use case: Mapping Suggestion Drafter (AIU-OVC-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: deploy a mapping. Uses supplied schemas only; the developer reviews.

Human check: Integration Developer reviews the output before any use.

## AIU-OVC-03 Unmatched Customer Finder (Recommend)

Owner: Customer Master Data Steward (OVC-R08). Suggests likely matches for customer records that share no key, with the reasons, for the steward to accept.

### PR-OVC-011 Explain

```
Role: you assist the Customer Master Data Steward at OmniVibe. Use case: Unmatched Customer Finder (AIU-OVC-03). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: merge or change a record. Suggestions only; the steward decides.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OVC-012 Draft

```
Role: you assist the Customer Master Data Steward at OmniVibe. Use case: Unmatched Customer Finder (AIU-OVC-03). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: merge or change a record. Suggestions only; the steward decides.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OVC-013 Check

```
Role: you assist the Customer Master Data Steward at OmniVibe. Use case: Unmatched Customer Finder (AIU-OVC-03). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: merge or change a record. Suggestions only; the steward decides.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OVC-014 Explain a result

```
Role: you assist the Customer Master Data Steward at OmniVibe. Use case: Unmatched Customer Finder (AIU-OVC-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or change a record. Suggestions only; the steward decides.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OVC-015 Escalate

```
Role: you assist the Customer Master Data Steward at OmniVibe. Use case: Unmatched Customer Finder (AIU-OVC-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or change a record. Suggestions only; the steward decides.

Human check: Customer Master Data Steward reviews the output before any use.

## AIU-OVC-04 Failed Message Triage (Recommend)

Owner: Integration Operations Lead (OVC-R11). Groups failed messages by cause and suggests which can be retried safely, for the operations lead to approve.

### PR-OVC-016 Explain

```
Role: you assist the Integration Operations Lead at OmniVibe. Use case: Failed Message Triage (AIU-OVC-04). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: retry or delete a message. Reads failure logs; the operations lead decides.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OVC-017 Draft

```
Role: you assist the Integration Operations Lead at OmniVibe. Use case: Failed Message Triage (AIU-OVC-04). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: retry or delete a message. Reads failure logs; the operations lead decides.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OVC-018 Check

```
Role: you assist the Integration Operations Lead at OmniVibe. Use case: Failed Message Triage (AIU-OVC-04). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: retry or delete a message. Reads failure logs; the operations lead decides.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OVC-019 Explain a result

```
Role: you assist the Integration Operations Lead at OmniVibe. Use case: Failed Message Triage (AIU-OVC-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: retry or delete a message. Reads failure logs; the operations lead decides.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OVC-020 Escalate

```
Role: you assist the Integration Operations Lead at OmniVibe. Use case: Failed Message Triage (AIU-OVC-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retry or delete a message. Reads failure logs; the operations lead decides.

Human check: Integration Operations Lead reviews the output before any use.

## AIU-OVC-05 Reconciliation Reporter (Monitor)

Owner: AI Reconciliation Owner (OVC-A04). Compares counts and values sent with those received each day and reports differences with likely causes.

### PR-OVC-021 Explain

```
Role: you assist the AI Reconciliation Owner at OmniVibe. Use case: Reconciliation Reporter (AIU-OVC-05). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: correct a record. Read-only; findings go to the reconciliation owner.

Human check: AI Reconciliation Owner reviews the output before any use.

### PR-OVC-022 Draft

```
Role: you assist the AI Reconciliation Owner at OmniVibe. Use case: Reconciliation Reporter (AIU-OVC-05). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: correct a record. Read-only; findings go to the reconciliation owner.

Human check: AI Reconciliation Owner reviews the output before any use.

### PR-OVC-023 Check

```
Role: you assist the AI Reconciliation Owner at OmniVibe. Use case: Reconciliation Reporter (AIU-OVC-05). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: correct a record. Read-only; findings go to the reconciliation owner.

Human check: AI Reconciliation Owner reviews the output before any use.

### PR-OVC-024 Explain a result

```
Role: you assist the AI Reconciliation Owner at OmniVibe. Use case: Reconciliation Reporter (AIU-OVC-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: correct a record. Read-only; findings go to the reconciliation owner.

Human check: AI Reconciliation Owner reviews the output before any use.

### PR-OVC-025 Escalate

```
Role: you assist the AI Reconciliation Owner at OmniVibe. Use case: Reconciliation Reporter (AIU-OVC-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: correct a record. Read-only; findings go to the reconciliation owner.

Human check: AI Reconciliation Owner reviews the output before any use.

## AIU-OVC-06 Event Delay Monitor (Monitor)

Owner: API and Event Product Manager (OVC-R07). Watches the delay between an event and its arrival and flags receivers beyond the agreed limit.

### PR-OVC-026 Explain

```
Role: you assist the API and Event Product Manager at OmniVibe. Use case: Event Delay Monitor (AIU-OVC-06). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: change an event or a receiver. Read-only; flags go to the product manager.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OVC-027 Draft

```
Role: you assist the API and Event Product Manager at OmniVibe. Use case: Event Delay Monitor (AIU-OVC-06). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: change an event or a receiver. Read-only; flags go to the product manager.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OVC-028 Check

```
Role: you assist the API and Event Product Manager at OmniVibe. Use case: Event Delay Monitor (AIU-OVC-06). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: change an event or a receiver. Read-only; flags go to the product manager.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OVC-029 Explain a result

```
Role: you assist the API and Event Product Manager at OmniVibe. Use case: Event Delay Monitor (AIU-OVC-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change an event or a receiver. Read-only; flags go to the product manager.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OVC-030 Escalate

```
Role: you assist the API and Event Product Manager at OmniVibe. Use case: Event Delay Monitor (AIU-OVC-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change an event or a receiver. Read-only; flags go to the product manager.

Human check: API and Event Product Manager reviews the output before any use.

## AIU-OVC-07 API Change Impact Reviewer (Recommend)

Owner: API and Event Product Manager (OVC-R07). Lists the consumers affected by a proposed API change, with the dates, for the product manager to use.

### PR-OVC-031 Explain

```
Role: you assist the API and Event Product Manager at OmniVibe. Use case: API Change Impact Reviewer (AIU-OVC-07). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: publish or withdraw an api. Reads the consumer list; the product manager decides.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OVC-032 Draft

```
Role: you assist the API and Event Product Manager at OmniVibe. Use case: API Change Impact Reviewer (AIU-OVC-07). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: publish or withdraw an api. Reads the consumer list; the product manager decides.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OVC-033 Check

```
Role: you assist the API and Event Product Manager at OmniVibe. Use case: API Change Impact Reviewer (AIU-OVC-07). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: publish or withdraw an api. Reads the consumer list; the product manager decides.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OVC-034 Explain a result

```
Role: you assist the API and Event Product Manager at OmniVibe. Use case: API Change Impact Reviewer (AIU-OVC-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or withdraw an api. Reads the consumer list; the product manager decides.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OVC-035 Escalate

```
Role: you assist the API and Event Product Manager at OmniVibe. Use case: API Change Impact Reviewer (AIU-OVC-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or withdraw an api. Reads the consumer list; the product manager decides.

Human check: API and Event Product Manager reviews the output before any use.

## AIU-OVC-08 Secret Expiry Monitor (Monitor)

Owner: Integration Security and Access Lead (OVC-R10). Watches keys and certificates for expiry and reports those due soon with their owners.

### PR-OVC-036 Explain

```
Role: you assist the Integration Security and Access Lead at OmniVibe. Use case: Secret Expiry Monitor (AIU-OVC-08). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: rotate or delete a secret. Read-only; findings go to the security lead.

Human check: Integration Security and Access Lead reviews the output before any use.

### PR-OVC-037 Draft

```
Role: you assist the Integration Security and Access Lead at OmniVibe. Use case: Secret Expiry Monitor (AIU-OVC-08). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: rotate or delete a secret. Read-only; findings go to the security lead.

Human check: Integration Security and Access Lead reviews the output before any use.

### PR-OVC-038 Check

```
Role: you assist the Integration Security and Access Lead at OmniVibe. Use case: Secret Expiry Monitor (AIU-OVC-08). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: rotate or delete a secret. Read-only; findings go to the security lead.

Human check: Integration Security and Access Lead reviews the output before any use.

### PR-OVC-039 Explain a result

```
Role: you assist the Integration Security and Access Lead at OmniVibe. Use case: Secret Expiry Monitor (AIU-OVC-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: rotate or delete a secret. Read-only; findings go to the security lead.

Human check: Integration Security and Access Lead reviews the output before any use.

### PR-OVC-040 Escalate

```
Role: you assist the Integration Security and Access Lead at OmniVibe. Use case: Secret Expiry Monitor (AIU-OVC-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rotate or delete a secret. Read-only; findings go to the security lead.

Human check: Integration Security and Access Lead reviews the output before any use.

## AIU-OVC-09 Region and Consent Checker (Monitor)

Owner: Data Protection and Compliance Officer (OVC-R12). Checks flows that move customer data between regions against the stated rules and reports exceptions.

### PR-OVC-041 Explain

```
Role: you assist the Data Protection and Compliance Officer at OmniVibe. Use case: Region and Consent Checker (AIU-OVC-09). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: stop a flow or change a rule. Read-only; findings go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OVC-042 Draft

```
Role: you assist the Data Protection and Compliance Officer at OmniVibe. Use case: Region and Consent Checker (AIU-OVC-09). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: stop a flow or change a rule. Read-only; findings go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OVC-043 Check

```
Role: you assist the Data Protection and Compliance Officer at OmniVibe. Use case: Region and Consent Checker (AIU-OVC-09). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: stop a flow or change a rule. Read-only; findings go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OVC-044 Explain a result

```
Role: you assist the Data Protection and Compliance Officer at OmniVibe. Use case: Region and Consent Checker (AIU-OVC-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: stop a flow or change a rule. Read-only; findings go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OVC-045 Escalate

```
Role: you assist the Data Protection and Compliance Officer at OmniVibe. Use case: Region and Consent Checker (AIU-OVC-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: stop a flow or change a rule. Read-only; findings go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

## AIU-OVC-10 Release Test Drafter (Draft)

Owner: Integration Quality and Test Lead (OVC-R09). Drafts test cases for a changed flow from its design and past failures, for the test lead to check.

### PR-OVC-046 Explain

```
Role: you assist the Integration Quality and Test Lead at OmniVibe. Use case: Release Test Drafter (AIU-OVC-10). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: release a change. Uses supplied designs only; the test lead reviews.

Human check: Integration Quality and Test Lead reviews the output before any use.

### PR-OVC-047 Draft

```
Role: you assist the Integration Quality and Test Lead at OmniVibe. Use case: Release Test Drafter (AIU-OVC-10). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: release a change. Uses supplied designs only; the test lead reviews.

Human check: Integration Quality and Test Lead reviews the output before any use.

### PR-OVC-048 Check

```
Role: you assist the Integration Quality and Test Lead at OmniVibe. Use case: Release Test Drafter (AIU-OVC-10). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: release a change. Uses supplied designs only; the test lead reviews.

Human check: Integration Quality and Test Lead reviews the output before any use.

### PR-OVC-049 Explain a result

```
Role: you assist the Integration Quality and Test Lead at OmniVibe. Use case: Release Test Drafter (AIU-OVC-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release a change. Uses supplied designs only; the test lead reviews.

Human check: Integration Quality and Test Lead reviews the output before any use.

### PR-OVC-050 Escalate

```
Role: you assist the Integration Quality and Test Lead at OmniVibe. Use case: Release Test Drafter (AIU-OVC-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a change. Uses supplied designs only; the test lead reviews.

Human check: Integration Quality and Test Lead reviews the output before any use.

## AIU-OVC-11 Incident Summary Drafter (Draft)

Owner: Integration Operations Lead (OVC-R11). Drafts an incident summary with the cause, the customers affected and the fix, for the operations lead to check.

### PR-OVC-051 Explain

```
Role: you assist the Integration Operations Lead at OmniVibe. Use case: Incident Summary Drafter (AIU-OVC-11). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: send a notice to customers. Uses supplied logs only; the operations lead reviews.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OVC-052 Draft

```
Role: you assist the Integration Operations Lead at OmniVibe. Use case: Incident Summary Drafter (AIU-OVC-11). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: send a notice to customers. Uses supplied logs only; the operations lead reviews.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OVC-053 Check

```
Role: you assist the Integration Operations Lead at OmniVibe. Use case: Incident Summary Drafter (AIU-OVC-11). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: send a notice to customers. Uses supplied logs only; the operations lead reviews.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OVC-054 Explain a result

```
Role: you assist the Integration Operations Lead at OmniVibe. Use case: Incident Summary Drafter (AIU-OVC-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a notice to customers. Uses supplied logs only; the operations lead reviews.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OVC-055 Escalate

```
Role: you assist the Integration Operations Lead at OmniVibe. Use case: Incident Summary Drafter (AIU-OVC-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a notice to customers. Uses supplied logs only; the operations lead reviews.

Human check: Integration Operations Lead reviews the output before any use.

## AIU-OVC-12 Flow Cost and Use Reporter (Monitor)

Owner: Integration Product Owner for Customer Process (OVC-R02). Reports volume, failure rate and cost for each flow, labelled as scenario or measured.

### PR-OVC-056 Explain

```
Role: you assist the Integration Product Owner for Customer Process at OmniVibe. Use case: Flow Cost and Use Reporter (AIU-OVC-12). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: retire a flow. Read-only; findings go to the product owner.

Human check: Integration Product Owner for Customer Process reviews the output before any use.

### PR-OVC-057 Draft

```
Role: you assist the Integration Product Owner for Customer Process at OmniVibe. Use case: Flow Cost and Use Reporter (AIU-OVC-12). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: retire a flow. Read-only; findings go to the product owner.

Human check: Integration Product Owner for Customer Process reviews the output before any use.

### PR-OVC-058 Check

```
Role: you assist the Integration Product Owner for Customer Process at OmniVibe. Use case: Flow Cost and Use Reporter (AIU-OVC-12). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: retire a flow. Read-only; findings go to the product owner.

Human check: Integration Product Owner for Customer Process reviews the output before any use.

### PR-OVC-059 Explain a result

```
Role: you assist the Integration Product Owner for Customer Process at OmniVibe. Use case: Flow Cost and Use Reporter (AIU-OVC-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: retire a flow. Read-only; findings go to the product owner.

Human check: Integration Product Owner for Customer Process reviews the output before any use.

### PR-OVC-060 Escalate

```
Role: you assist the Integration Product Owner for Customer Process at OmniVibe. Use case: Flow Cost and Use Reporter (AIU-OVC-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retire a flow. Read-only; findings go to the product owner.

Human check: Integration Product Owner for Customer Process reviews the output before any use.
