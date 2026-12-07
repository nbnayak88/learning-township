# OmniGrid AI prompt library (CRM01)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OGU-01 Duplicate Match Assistant (Recommend)

Owner: Customer Data Steward (OGU-R04). Proposes likely duplicate customer records with the reason for each match for a steward to accept or reject.

### PR-OGU-001 Explain

```
Role: you assist the Customer Data Steward at OmniGrid. Use case: Duplicate Match Assistant (AIU-OGU-01). Explain in plain words what this use case does for commercial and municipal accounts, and list what it must never do.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OGU-002 Draft

```
Role: you assist the Customer Data Steward at OmniGrid. Use case: Duplicate Match Assistant (AIU-OGU-01). Using only the approved inputs below, draft the output for rooftop-solar and EV prosumers about energy-efficiency and solar programmes. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OGU-003 Check

```
Role: you assist the Customer Data Steward at OmniGrid. Use case: Duplicate Match Assistant (AIU-OGU-01). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OGU-004 Explain a result

```
Role: you assist the Customer Data Steward at OmniGrid. Use case: Duplicate Match Assistant (AIU-OGU-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OGU-005 Escalate

```
Role: you assist the Customer Data Steward at OmniGrid. Use case: Duplicate Match Assistant (AIU-OGU-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

## AIU-OGU-02 Consent Gap Finder (Recommend)

Owner: Consent and Privacy Officer (OGU-R06). Flags customer records whose consent is missing, expired or unclear for a stated purpose.

### PR-OGU-006 Explain

```
Role: you assist the Consent and Privacy Officer at OmniGrid. Use case: Consent Gap Finder (AIU-OGU-02). Explain in plain words what this use case does for residential electricity and water customers, and list what it must never do.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OGU-007 Draft

```
Role: you assist the Consent and Privacy Officer at OmniGrid. Use case: Consent Gap Finder (AIU-OGU-02). Using only the approved inputs below, draft the output for commercial and municipal accounts about payment-plan and assistance programmes. Mark anything you are unsure of.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OGU-008 Check

```
Role: you assist the Consent and Privacy Officer at OmniGrid. Use case: Consent Gap Finder (AIU-OGU-02). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OGU-009 Explain a result

```
Role: you assist the Consent and Privacy Officer at OmniGrid. Use case: Consent Gap Finder (AIU-OGU-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OGU-010 Escalate

```
Role: you assist the Consent and Privacy Officer at OmniGrid. Use case: Consent Gap Finder (AIU-OGU-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

## AIU-OGU-03 Profile Completeness Monitor (Monitor)

Owner: Data Quality Analyst (OGU-R05). Tracks completeness and duplication by field and source and reports drift.

### PR-OGU-011 Explain

```
Role: you assist the Data Quality Analyst at OmniGrid. Use case: Profile Completeness Monitor (AIU-OGU-03). Explain in plain words what this use case does for rooftop-solar and EV prosumers, and list what it must never do.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OGU-012 Draft

```
Role: you assist the Data Quality Analyst at OmniGrid. Use case: Profile Completeness Monitor (AIU-OGU-03). Using only the approved inputs below, draft the output for residential electricity and water customers about demand-response programme enrolment. Mark anything you are unsure of.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OGU-013 Check

```
Role: you assist the Data Quality Analyst at OmniGrid. Use case: Profile Completeness Monitor (AIU-OGU-03). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OGU-014 Explain a result

```
Role: you assist the Data Quality Analyst at OmniGrid. Use case: Profile Completeness Monitor (AIU-OGU-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OGU-015 Escalate

```
Role: you assist the Data Quality Analyst at OmniGrid. Use case: Profile Completeness Monitor (AIU-OGU-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

## AIU-OGU-04 Sign-In Risk Summariser (Draft)

Owner: Security Operations Analyst (OGU-R10). Drafts a plain summary of suspicious sign-in patterns for an analyst to review.

### PR-OGU-016 Explain

```
Role: you assist the Security Operations Analyst at OmniGrid. Use case: Sign-In Risk Summariser (AIU-OGU-04). Explain in plain words what this use case does for commercial and municipal accounts, and list what it must never do.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OGU-017 Draft

```
Role: you assist the Security Operations Analyst at OmniGrid. Use case: Sign-In Risk Summariser (AIU-OGU-04). Using only the approved inputs below, draft the output for rooftop-solar and EV prosumers about energy-efficiency and solar programmes. Mark anything you are unsure of.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OGU-018 Check

```
Role: you assist the Security Operations Analyst at OmniGrid. Use case: Sign-In Risk Summariser (AIU-OGU-04). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OGU-019 Explain a result

```
Role: you assist the Security Operations Analyst at OmniGrid. Use case: Sign-In Risk Summariser (AIU-OGU-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OGU-020 Escalate

```
Role: you assist the Security Operations Analyst at OmniGrid. Use case: Sign-In Risk Summariser (AIU-OGU-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

## AIU-OGU-05 Data-Subject Request Triage Assistant (Recommend)

Owner: Consent and Privacy Officer (OGU-R06). Classifies an incoming request and lists the systems to check, with the deadline.

### PR-OGU-021 Explain

```
Role: you assist the Consent and Privacy Officer at OmniGrid. Use case: Data-Subject Request Triage Assistant (AIU-OGU-05). Explain in plain words what this use case does for residential electricity and water customers, and list what it must never do.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OGU-022 Draft

```
Role: you assist the Consent and Privacy Officer at OmniGrid. Use case: Data-Subject Request Triage Assistant (AIU-OGU-05). Using only the approved inputs below, draft the output for commercial and municipal accounts about payment-plan and assistance programmes. Mark anything you are unsure of.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OGU-023 Check

```
Role: you assist the Consent and Privacy Officer at OmniGrid. Use case: Data-Subject Request Triage Assistant (AIU-OGU-05). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OGU-024 Explain a result

```
Role: you assist the Consent and Privacy Officer at OmniGrid. Use case: Data-Subject Request Triage Assistant (AIU-OGU-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OGU-025 Escalate

```
Role: you assist the Consent and Privacy Officer at OmniGrid. Use case: Data-Subject Request Triage Assistant (AIU-OGU-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

## AIU-OGU-06 Source Mapping Drafter (Draft)

Owner: Integration Lead for Customer Data (OGU-R07). Drafts field mappings between a source system and the customer record for review.

### PR-OGU-026 Explain

```
Role: you assist the Integration Lead for Customer Data at OmniGrid. Use case: Source Mapping Drafter (AIU-OGU-06). Explain in plain words what this use case does for rooftop-solar and EV prosumers, and list what it must never do.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OGU-027 Draft

```
Role: you assist the Integration Lead for Customer Data at OmniGrid. Use case: Source Mapping Drafter (AIU-OGU-06). Using only the approved inputs below, draft the output for residential electricity and water customers about demand-response programme enrolment. Mark anything you are unsure of.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OGU-028 Check

```
Role: you assist the Integration Lead for Customer Data at OmniGrid. Use case: Source Mapping Drafter (AIU-OGU-06). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OGU-029 Explain a result

```
Role: you assist the Integration Lead for Customer Data at OmniGrid. Use case: Source Mapping Drafter (AIU-OGU-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OGU-030 Escalate

```
Role: you assist the Integration Lead for Customer Data at OmniGrid. Use case: Source Mapping Drafter (AIU-OGU-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

## AIU-OGU-07 Preference Centre Copy Assistant (Draft)

Owner: Preference Centre Product Owner (OGU-R08). Drafts clear wording for choices and confirmations in the customer's language.

### PR-OGU-031 Explain

```
Role: you assist the Preference Centre Product Owner at OmniGrid. Use case: Preference Centre Copy Assistant (AIU-OGU-07). Explain in plain words what this use case does for commercial and municipal accounts, and list what it must never do.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OGU-032 Draft

```
Role: you assist the Preference Centre Product Owner at OmniGrid. Use case: Preference Centre Copy Assistant (AIU-OGU-07). Using only the approved inputs below, draft the output for rooftop-solar and EV prosumers about energy-efficiency and solar programmes. Mark anything you are unsure of.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OGU-033 Check

```
Role: you assist the Preference Centre Product Owner at OmniGrid. Use case: Preference Centre Copy Assistant (AIU-OGU-07). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OGU-034 Explain a result

```
Role: you assist the Preference Centre Product Owner at OmniGrid. Use case: Preference Centre Copy Assistant (AIU-OGU-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OGU-035 Escalate

```
Role: you assist the Preference Centre Product Owner at OmniGrid. Use case: Preference Centre Copy Assistant (AIU-OGU-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

## AIU-OGU-08 Data-Sharing Register Assistant (Recommend)

Owner: Data Sharing and Partnerships Lead (OGU-R09). Checks a proposed share against recorded purposes and consent and lists the gaps.

### PR-OGU-036 Explain

```
Role: you assist the Data Sharing and Partnerships Lead at OmniGrid. Use case: Data-Sharing Register Assistant (AIU-OGU-08). Explain in plain words what this use case does for residential electricity and water customers, and list what it must never do.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OGU-037 Draft

```
Role: you assist the Data Sharing and Partnerships Lead at OmniGrid. Use case: Data-Sharing Register Assistant (AIU-OGU-08). Using only the approved inputs below, draft the output for commercial and municipal accounts about payment-plan and assistance programmes. Mark anything you are unsure of.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OGU-038 Check

```
Role: you assist the Data Sharing and Partnerships Lead at OmniGrid. Use case: Data-Sharing Register Assistant (AIU-OGU-08). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OGU-039 Explain a result

```
Role: you assist the Data Sharing and Partnerships Lead at OmniGrid. Use case: Data-Sharing Register Assistant (AIU-OGU-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OGU-040 Escalate

```
Role: you assist the Data Sharing and Partnerships Lead at OmniGrid. Use case: Data-Sharing Register Assistant (AIU-OGU-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

## AIU-OGU-09 Merge Risk Reviewer (Monitor)

Owner: AI Data Quality Steward (OGU-A02). Watches merges for patterns that suggest wrong matches and raises them.

### PR-OGU-041 Explain

```
Role: you assist the AI Data Quality Steward at OmniGrid. Use case: Merge Risk Reviewer (AIU-OGU-09). Explain in plain words what this use case does for rooftop-solar and EV prosumers, and list what it must never do.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OGU-042 Draft

```
Role: you assist the AI Data Quality Steward at OmniGrid. Use case: Merge Risk Reviewer (AIU-OGU-09). Using only the approved inputs below, draft the output for residential electricity and water customers about demand-response programme enrolment. Mark anything you are unsure of.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OGU-043 Check

```
Role: you assist the AI Data Quality Steward at OmniGrid. Use case: Merge Risk Reviewer (AIU-OGU-09). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OGU-044 Explain a result

```
Role: you assist the AI Data Quality Steward at OmniGrid. Use case: Merge Risk Reviewer (AIU-OGU-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OGU-045 Escalate

```
Role: you assist the AI Data Quality Steward at OmniGrid. Use case: Merge Risk Reviewer (AIU-OGU-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

## AIU-OGU-10 Access Review Preparer (Draft)

Owner: Identity and Access Lead (OGU-R02). Prepares the quarterly list of who can reach customer data and flags unusual access.

### PR-OGU-046 Explain

```
Role: you assist the Identity and Access Lead at OmniGrid. Use case: Access Review Preparer (AIU-OGU-10). Explain in plain words what this use case does for commercial and municipal accounts, and list what it must never do.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OGU-047 Draft

```
Role: you assist the Identity and Access Lead at OmniGrid. Use case: Access Review Preparer (AIU-OGU-10). Using only the approved inputs below, draft the output for rooftop-solar and EV prosumers about energy-efficiency and solar programmes. Mark anything you are unsure of.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OGU-048 Check

```
Role: you assist the Identity and Access Lead at OmniGrid. Use case: Access Review Preparer (AIU-OGU-10). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OGU-049 Explain a result

```
Role: you assist the Identity and Access Lead at OmniGrid. Use case: Access Review Preparer (AIU-OGU-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OGU-050 Escalate

```
Role: you assist the Identity and Access Lead at OmniGrid. Use case: Access Review Preparer (AIU-OGU-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

## AIU-OGU-11 Measures Narrator (Draft)

Owner: Customer Identity Product Owner (OGU-R01). Drafts a short reading of sign-up, consent and quality measures, labelling scenario and measured figures.

### PR-OGU-051 Explain

```
Role: you assist the Customer Identity Product Owner at OmniGrid. Use case: Measures Narrator (AIU-OGU-11). Explain in plain words what this use case does for residential electricity and water customers, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OGU-052 Draft

```
Role: you assist the Customer Identity Product Owner at OmniGrid. Use case: Measures Narrator (AIU-OGU-11). Using only the approved inputs below, draft the output for commercial and municipal accounts about payment-plan and assistance programmes. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OGU-053 Check

```
Role: you assist the Customer Identity Product Owner at OmniGrid. Use case: Measures Narrator (AIU-OGU-11). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OGU-054 Explain a result

```
Role: you assist the Customer Identity Product Owner at OmniGrid. Use case: Measures Narrator (AIU-OGU-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OGU-055 Escalate

```
Role: you assist the Customer Identity Product Owner at OmniGrid. Use case: Measures Narrator (AIU-OGU-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

## AIU-OGU-12 Fairness and Exclusion Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OGU-A04). Checks whether identity or consent rules treat customer groups unevenly and reports findings.

### PR-OGU-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Fairness and Exclusion Auditor (AIU-OGU-12). Explain in plain words what this use case does for rooftop-solar and EV prosumers, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Fairness and Exclusion Auditor (AIU-OGU-12). Using only the approved inputs below, draft the output for residential electricity and water customers about demand-response programme enrolment. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Fairness and Exclusion Auditor (AIU-OGU-12). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Fairness and Exclusion Auditor (AIU-OGU-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Fairness and Exclusion Auditor (AIU-OGU-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
