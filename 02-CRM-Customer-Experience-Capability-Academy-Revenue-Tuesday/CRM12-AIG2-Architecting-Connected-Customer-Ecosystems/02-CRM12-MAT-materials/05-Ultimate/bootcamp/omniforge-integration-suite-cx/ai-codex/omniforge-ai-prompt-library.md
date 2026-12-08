# OmniForge AI prompt library (CRM12)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OMF-01 Interface Catalogue Checker (Monitor)

Owner: AI Interface Catalogue Steward (OMF-A01). Compares the catalogue with the flows actually running and reports interfaces with no owner or no reader.

### PR-OMF-001 Explain

```
Role: you assist the AI Interface Catalogue Steward at OmniForge. Use case: Interface Catalogue Checker (AIU-OMF-01). Explain in plain words what this use case does for specialty chemicals and packaging converters, and list what it must never do.
```

Guardrail: Never: change or retire an interface. Read-only; findings go to the steward.

Human check: AI Interface Catalogue Steward reviews the output before any use.

### PR-OMF-002 Draft

```
Role: you assist the AI Interface Catalogue Steward at OmniForge. Use case: Interface Catalogue Checker (AIU-OMF-01). Using only the approved inputs below, draft the output for mining and minerals trade accounts about technical-support service plans. Mark anything you are unsure of.
```

Guardrail: Never: change or retire an interface. Read-only; findings go to the steward.

Human check: AI Interface Catalogue Steward reviews the output before any use.

### PR-OMF-003 Check

```
Role: you assist the AI Interface Catalogue Steward at OmniForge. Use case: Interface Catalogue Checker (AIU-OMF-01). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: change or retire an interface. Read-only; findings go to the steward.

Human check: AI Interface Catalogue Steward reviews the output before any use.

### PR-OMF-004 Explain a result

```
Role: you assist the AI Interface Catalogue Steward at OmniForge. Use case: Interface Catalogue Checker (AIU-OMF-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change or retire an interface. Read-only; findings go to the steward.

Human check: AI Interface Catalogue Steward reviews the output before any use.

### PR-OMF-005 Escalate

```
Role: you assist the AI Interface Catalogue Steward at OmniForge. Use case: Interface Catalogue Checker (AIU-OMF-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change or retire an interface. Read-only; findings go to the steward.

Human check: AI Interface Catalogue Steward reviews the output before any use.

## AIU-OMF-02 Mapping Suggestion Drafter (Draft)

Owner: Integration Developer (OMF-R06). Drafts a field mapping from the two schemas and the owner's rules, for a developer to check.

### PR-OMF-006 Explain

```
Role: you assist the Integration Developer at OmniForge. Use case: Mapping Suggestion Drafter (AIU-OMF-02). Explain in plain words what this use case does for construction contractors and ready-mix buyers, and list what it must never do.
```

Guardrail: Never: deploy a mapping. Uses supplied schemas only; the developer reviews.

Human check: Integration Developer reviews the output before any use.

### PR-OMF-007 Draft

```
Role: you assist the Integration Developer at OmniForge. Use case: Mapping Suggestion Drafter (AIU-OMF-02). Using only the approved inputs below, draft the output for specialty chemicals and packaging converters about specialty compound sample requests. Mark anything you are unsure of.
```

Guardrail: Never: deploy a mapping. Uses supplied schemas only; the developer reviews.

Human check: Integration Developer reviews the output before any use.

### PR-OMF-008 Check

```
Role: you assist the Integration Developer at OmniForge. Use case: Mapping Suggestion Drafter (AIU-OMF-02). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: deploy a mapping. Uses supplied schemas only; the developer reviews.

Human check: Integration Developer reviews the output before any use.

### PR-OMF-009 Explain a result

```
Role: you assist the Integration Developer at OmniForge. Use case: Mapping Suggestion Drafter (AIU-OMF-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: deploy a mapping. Uses supplied schemas only; the developer reviews.

Human check: Integration Developer reviews the output before any use.

### PR-OMF-010 Escalate

```
Role: you assist the Integration Developer at OmniForge. Use case: Mapping Suggestion Drafter (AIU-OMF-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: deploy a mapping. Uses supplied schemas only; the developer reviews.

Human check: Integration Developer reviews the output before any use.

## AIU-OMF-03 Unmatched Customer Finder (Recommend)

Owner: Customer Master Data Steward (OMF-R08). Suggests likely matches for customer records that share no key, with the reasons, for the steward to accept.

### PR-OMF-011 Explain

```
Role: you assist the Customer Master Data Steward at OmniForge. Use case: Unmatched Customer Finder (AIU-OMF-03). Explain in plain words what this use case does for mining and minerals trade accounts, and list what it must never do.
```

Guardrail: Never: merge or change a record. Suggestions only; the steward decides.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OMF-012 Draft

```
Role: you assist the Customer Master Data Steward at OmniForge. Use case: Unmatched Customer Finder (AIU-OMF-03). Using only the approved inputs below, draft the output for construction contractors and ready-mix buyers about certified low-carbon cement lines. Mark anything you are unsure of.
```

Guardrail: Never: merge or change a record. Suggestions only; the steward decides.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OMF-013 Check

```
Role: you assist the Customer Master Data Steward at OmniForge. Use case: Unmatched Customer Finder (AIU-OMF-03). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: merge or change a record. Suggestions only; the steward decides.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OMF-014 Explain a result

```
Role: you assist the Customer Master Data Steward at OmniForge. Use case: Unmatched Customer Finder (AIU-OMF-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or change a record. Suggestions only; the steward decides.

Human check: Customer Master Data Steward reviews the output before any use.

### PR-OMF-015 Escalate

```
Role: you assist the Customer Master Data Steward at OmniForge. Use case: Unmatched Customer Finder (AIU-OMF-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or change a record. Suggestions only; the steward decides.

Human check: Customer Master Data Steward reviews the output before any use.

## AIU-OMF-04 Failed Message Triage (Recommend)

Owner: Integration Operations Lead (OMF-R11). Groups failed messages by cause and suggests which can be retried safely, for the operations lead to approve.

### PR-OMF-016 Explain

```
Role: you assist the Integration Operations Lead at OmniForge. Use case: Failed Message Triage (AIU-OMF-04). Explain in plain words what this use case does for specialty chemicals and packaging converters, and list what it must never do.
```

Guardrail: Never: retry or delete a message. Reads failure logs; the operations lead decides.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OMF-017 Draft

```
Role: you assist the Integration Operations Lead at OmniForge. Use case: Failed Message Triage (AIU-OMF-04). Using only the approved inputs below, draft the output for mining and minerals trade accounts about technical-support service plans. Mark anything you are unsure of.
```

Guardrail: Never: retry or delete a message. Reads failure logs; the operations lead decides.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OMF-018 Check

```
Role: you assist the Integration Operations Lead at OmniForge. Use case: Failed Message Triage (AIU-OMF-04). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: retry or delete a message. Reads failure logs; the operations lead decides.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OMF-019 Explain a result

```
Role: you assist the Integration Operations Lead at OmniForge. Use case: Failed Message Triage (AIU-OMF-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: retry or delete a message. Reads failure logs; the operations lead decides.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OMF-020 Escalate

```
Role: you assist the Integration Operations Lead at OmniForge. Use case: Failed Message Triage (AIU-OMF-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retry or delete a message. Reads failure logs; the operations lead decides.

Human check: Integration Operations Lead reviews the output before any use.

## AIU-OMF-05 Reconciliation Reporter (Monitor)

Owner: AI Reconciliation Owner (OMF-A04). Compares counts and values sent with those received each day and reports differences with likely causes.

### PR-OMF-021 Explain

```
Role: you assist the AI Reconciliation Owner at OmniForge. Use case: Reconciliation Reporter (AIU-OMF-05). Explain in plain words what this use case does for construction contractors and ready-mix buyers, and list what it must never do.
```

Guardrail: Never: correct a record. Read-only; findings go to the reconciliation owner.

Human check: AI Reconciliation Owner reviews the output before any use.

### PR-OMF-022 Draft

```
Role: you assist the AI Reconciliation Owner at OmniForge. Use case: Reconciliation Reporter (AIU-OMF-05). Using only the approved inputs below, draft the output for specialty chemicals and packaging converters about specialty compound sample requests. Mark anything you are unsure of.
```

Guardrail: Never: correct a record. Read-only; findings go to the reconciliation owner.

Human check: AI Reconciliation Owner reviews the output before any use.

### PR-OMF-023 Check

```
Role: you assist the AI Reconciliation Owner at OmniForge. Use case: Reconciliation Reporter (AIU-OMF-05). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: correct a record. Read-only; findings go to the reconciliation owner.

Human check: AI Reconciliation Owner reviews the output before any use.

### PR-OMF-024 Explain a result

```
Role: you assist the AI Reconciliation Owner at OmniForge. Use case: Reconciliation Reporter (AIU-OMF-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: correct a record. Read-only; findings go to the reconciliation owner.

Human check: AI Reconciliation Owner reviews the output before any use.

### PR-OMF-025 Escalate

```
Role: you assist the AI Reconciliation Owner at OmniForge. Use case: Reconciliation Reporter (AIU-OMF-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: correct a record. Read-only; findings go to the reconciliation owner.

Human check: AI Reconciliation Owner reviews the output before any use.

## AIU-OMF-06 Event Delay Monitor (Monitor)

Owner: API and Event Product Manager (OMF-R07). Watches the delay between an event and its arrival and flags receivers beyond the agreed limit.

### PR-OMF-026 Explain

```
Role: you assist the API and Event Product Manager at OmniForge. Use case: Event Delay Monitor (AIU-OMF-06). Explain in plain words what this use case does for mining and minerals trade accounts, and list what it must never do.
```

Guardrail: Never: change an event or a receiver. Read-only; flags go to the product manager.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OMF-027 Draft

```
Role: you assist the API and Event Product Manager at OmniForge. Use case: Event Delay Monitor (AIU-OMF-06). Using only the approved inputs below, draft the output for construction contractors and ready-mix buyers about certified low-carbon cement lines. Mark anything you are unsure of.
```

Guardrail: Never: change an event or a receiver. Read-only; flags go to the product manager.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OMF-028 Check

```
Role: you assist the API and Event Product Manager at OmniForge. Use case: Event Delay Monitor (AIU-OMF-06). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: change an event or a receiver. Read-only; flags go to the product manager.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OMF-029 Explain a result

```
Role: you assist the API and Event Product Manager at OmniForge. Use case: Event Delay Monitor (AIU-OMF-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change an event or a receiver. Read-only; flags go to the product manager.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OMF-030 Escalate

```
Role: you assist the API and Event Product Manager at OmniForge. Use case: Event Delay Monitor (AIU-OMF-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change an event or a receiver. Read-only; flags go to the product manager.

Human check: API and Event Product Manager reviews the output before any use.

## AIU-OMF-07 API Change Impact Reviewer (Recommend)

Owner: API and Event Product Manager (OMF-R07). Lists the consumers affected by a proposed API change, with the dates, for the product manager to use.

### PR-OMF-031 Explain

```
Role: you assist the API and Event Product Manager at OmniForge. Use case: API Change Impact Reviewer (AIU-OMF-07). Explain in plain words what this use case does for specialty chemicals and packaging converters, and list what it must never do.
```

Guardrail: Never: publish or withdraw an api. Reads the consumer list; the product manager decides.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OMF-032 Draft

```
Role: you assist the API and Event Product Manager at OmniForge. Use case: API Change Impact Reviewer (AIU-OMF-07). Using only the approved inputs below, draft the output for mining and minerals trade accounts about technical-support service plans. Mark anything you are unsure of.
```

Guardrail: Never: publish or withdraw an api. Reads the consumer list; the product manager decides.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OMF-033 Check

```
Role: you assist the API and Event Product Manager at OmniForge. Use case: API Change Impact Reviewer (AIU-OMF-07). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: publish or withdraw an api. Reads the consumer list; the product manager decides.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OMF-034 Explain a result

```
Role: you assist the API and Event Product Manager at OmniForge. Use case: API Change Impact Reviewer (AIU-OMF-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or withdraw an api. Reads the consumer list; the product manager decides.

Human check: API and Event Product Manager reviews the output before any use.

### PR-OMF-035 Escalate

```
Role: you assist the API and Event Product Manager at OmniForge. Use case: API Change Impact Reviewer (AIU-OMF-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or withdraw an api. Reads the consumer list; the product manager decides.

Human check: API and Event Product Manager reviews the output before any use.

## AIU-OMF-08 Secret Expiry Monitor (Monitor)

Owner: Integration Security and Access Lead (OMF-R10). Watches keys and certificates for expiry and reports those due soon with their owners.

### PR-OMF-036 Explain

```
Role: you assist the Integration Security and Access Lead at OmniForge. Use case: Secret Expiry Monitor (AIU-OMF-08). Explain in plain words what this use case does for construction contractors and ready-mix buyers, and list what it must never do.
```

Guardrail: Never: rotate or delete a secret. Read-only; findings go to the security lead.

Human check: Integration Security and Access Lead reviews the output before any use.

### PR-OMF-037 Draft

```
Role: you assist the Integration Security and Access Lead at OmniForge. Use case: Secret Expiry Monitor (AIU-OMF-08). Using only the approved inputs below, draft the output for specialty chemicals and packaging converters about specialty compound sample requests. Mark anything you are unsure of.
```

Guardrail: Never: rotate or delete a secret. Read-only; findings go to the security lead.

Human check: Integration Security and Access Lead reviews the output before any use.

### PR-OMF-038 Check

```
Role: you assist the Integration Security and Access Lead at OmniForge. Use case: Secret Expiry Monitor (AIU-OMF-08). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: rotate or delete a secret. Read-only; findings go to the security lead.

Human check: Integration Security and Access Lead reviews the output before any use.

### PR-OMF-039 Explain a result

```
Role: you assist the Integration Security and Access Lead at OmniForge. Use case: Secret Expiry Monitor (AIU-OMF-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: rotate or delete a secret. Read-only; findings go to the security lead.

Human check: Integration Security and Access Lead reviews the output before any use.

### PR-OMF-040 Escalate

```
Role: you assist the Integration Security and Access Lead at OmniForge. Use case: Secret Expiry Monitor (AIU-OMF-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: rotate or delete a secret. Read-only; findings go to the security lead.

Human check: Integration Security and Access Lead reviews the output before any use.

## AIU-OMF-09 Region and Consent Checker (Monitor)

Owner: Data Protection and Compliance Officer (OMF-R12). Checks flows that move customer data between regions against the stated rules and reports exceptions.

### PR-OMF-041 Explain

```
Role: you assist the Data Protection and Compliance Officer at OmniForge. Use case: Region and Consent Checker (AIU-OMF-09). Explain in plain words what this use case does for mining and minerals trade accounts, and list what it must never do.
```

Guardrail: Never: stop a flow or change a rule. Read-only; findings go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OMF-042 Draft

```
Role: you assist the Data Protection and Compliance Officer at OmniForge. Use case: Region and Consent Checker (AIU-OMF-09). Using only the approved inputs below, draft the output for construction contractors and ready-mix buyers about certified low-carbon cement lines. Mark anything you are unsure of.
```

Guardrail: Never: stop a flow or change a rule. Read-only; findings go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OMF-043 Check

```
Role: you assist the Data Protection and Compliance Officer at OmniForge. Use case: Region and Consent Checker (AIU-OMF-09). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: stop a flow or change a rule. Read-only; findings go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OMF-044 Explain a result

```
Role: you assist the Data Protection and Compliance Officer at OmniForge. Use case: Region and Consent Checker (AIU-OMF-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: stop a flow or change a rule. Read-only; findings go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OMF-045 Escalate

```
Role: you assist the Data Protection and Compliance Officer at OmniForge. Use case: Region and Consent Checker (AIU-OMF-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: stop a flow or change a rule. Read-only; findings go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

## AIU-OMF-10 Release Test Drafter (Draft)

Owner: Integration Quality and Test Lead (OMF-R09). Drafts test cases for a changed flow from its design and past failures, for the test lead to check.

### PR-OMF-046 Explain

```
Role: you assist the Integration Quality and Test Lead at OmniForge. Use case: Release Test Drafter (AIU-OMF-10). Explain in plain words what this use case does for specialty chemicals and packaging converters, and list what it must never do.
```

Guardrail: Never: release a change. Uses supplied designs only; the test lead reviews.

Human check: Integration Quality and Test Lead reviews the output before any use.

### PR-OMF-047 Draft

```
Role: you assist the Integration Quality and Test Lead at OmniForge. Use case: Release Test Drafter (AIU-OMF-10). Using only the approved inputs below, draft the output for mining and minerals trade accounts about technical-support service plans. Mark anything you are unsure of.
```

Guardrail: Never: release a change. Uses supplied designs only; the test lead reviews.

Human check: Integration Quality and Test Lead reviews the output before any use.

### PR-OMF-048 Check

```
Role: you assist the Integration Quality and Test Lead at OmniForge. Use case: Release Test Drafter (AIU-OMF-10). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: release a change. Uses supplied designs only; the test lead reviews.

Human check: Integration Quality and Test Lead reviews the output before any use.

### PR-OMF-049 Explain a result

```
Role: you assist the Integration Quality and Test Lead at OmniForge. Use case: Release Test Drafter (AIU-OMF-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release a change. Uses supplied designs only; the test lead reviews.

Human check: Integration Quality and Test Lead reviews the output before any use.

### PR-OMF-050 Escalate

```
Role: you assist the Integration Quality and Test Lead at OmniForge. Use case: Release Test Drafter (AIU-OMF-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a change. Uses supplied designs only; the test lead reviews.

Human check: Integration Quality and Test Lead reviews the output before any use.

## AIU-OMF-11 Incident Summary Drafter (Draft)

Owner: Integration Operations Lead (OMF-R11). Drafts an incident summary with the cause, the customers affected and the fix, for the operations lead to check.

### PR-OMF-051 Explain

```
Role: you assist the Integration Operations Lead at OmniForge. Use case: Incident Summary Drafter (AIU-OMF-11). Explain in plain words what this use case does for construction contractors and ready-mix buyers, and list what it must never do.
```

Guardrail: Never: send a notice to customers. Uses supplied logs only; the operations lead reviews.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OMF-052 Draft

```
Role: you assist the Integration Operations Lead at OmniForge. Use case: Incident Summary Drafter (AIU-OMF-11). Using only the approved inputs below, draft the output for specialty chemicals and packaging converters about specialty compound sample requests. Mark anything you are unsure of.
```

Guardrail: Never: send a notice to customers. Uses supplied logs only; the operations lead reviews.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OMF-053 Check

```
Role: you assist the Integration Operations Lead at OmniForge. Use case: Incident Summary Drafter (AIU-OMF-11). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: send a notice to customers. Uses supplied logs only; the operations lead reviews.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OMF-054 Explain a result

```
Role: you assist the Integration Operations Lead at OmniForge. Use case: Incident Summary Drafter (AIU-OMF-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send a notice to customers. Uses supplied logs only; the operations lead reviews.

Human check: Integration Operations Lead reviews the output before any use.

### PR-OMF-055 Escalate

```
Role: you assist the Integration Operations Lead at OmniForge. Use case: Incident Summary Drafter (AIU-OMF-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send a notice to customers. Uses supplied logs only; the operations lead reviews.

Human check: Integration Operations Lead reviews the output before any use.

## AIU-OMF-12 Flow Cost and Use Reporter (Monitor)

Owner: Integration Product Owner for Customer Process (OMF-R02). Reports volume, failure rate and cost for each flow, labelled as scenario or measured.

### PR-OMF-056 Explain

```
Role: you assist the Integration Product Owner for Customer Process at OmniForge. Use case: Flow Cost and Use Reporter (AIU-OMF-12). Explain in plain words what this use case does for mining and minerals trade accounts, and list what it must never do.
```

Guardrail: Never: retire a flow. Read-only; findings go to the product owner.

Human check: Integration Product Owner for Customer Process reviews the output before any use.

### PR-OMF-057 Draft

```
Role: you assist the Integration Product Owner for Customer Process at OmniForge. Use case: Flow Cost and Use Reporter (AIU-OMF-12). Using only the approved inputs below, draft the output for construction contractors and ready-mix buyers about certified low-carbon cement lines. Mark anything you are unsure of.
```

Guardrail: Never: retire a flow. Read-only; findings go to the product owner.

Human check: Integration Product Owner for Customer Process reviews the output before any use.

### PR-OMF-058 Check

```
Role: you assist the Integration Product Owner for Customer Process at OmniForge. Use case: Flow Cost and Use Reporter (AIU-OMF-12). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: retire a flow. Read-only; findings go to the product owner.

Human check: Integration Product Owner for Customer Process reviews the output before any use.

### PR-OMF-059 Explain a result

```
Role: you assist the Integration Product Owner for Customer Process at OmniForge. Use case: Flow Cost and Use Reporter (AIU-OMF-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: retire a flow. Read-only; findings go to the product owner.

Human check: Integration Product Owner for Customer Process reviews the output before any use.

### PR-OMF-060 Escalate

```
Role: you assist the Integration Product Owner for Customer Process at OmniForge. Use case: Flow Cost and Use Reporter (AIU-OMF-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: retire a flow. Read-only; findings go to the product owner.

Human check: Integration Product Owner for Customer Process reviews the output before any use.
