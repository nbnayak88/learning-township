# OmniForge AI prompt library (CRM01)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OMF-01 Duplicate Match Assistant (Recommend)

Owner: Customer Data Steward (OMF-R04). Proposes likely duplicate customer records with the reason for each match for a steward to accept or reject.

### PR-OMF-001 Explain

```
Role: you assist the Customer Data Steward at OmniForge. Use case: Duplicate Match Assistant (AIU-OMF-01). Explain in plain words what this use case does for specialty chemicals and packaging converters, and list what it must never do.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OMF-002 Draft

```
Role: you assist the Customer Data Steward at OmniForge. Use case: Duplicate Match Assistant (AIU-OMF-01). Using only the approved inputs below, draft the output for mining and minerals trade accounts about technical-support service plans. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OMF-003 Check

```
Role: you assist the Customer Data Steward at OmniForge. Use case: Duplicate Match Assistant (AIU-OMF-01). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OMF-004 Explain a result

```
Role: you assist the Customer Data Steward at OmniForge. Use case: Duplicate Match Assistant (AIU-OMF-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OMF-005 Escalate

```
Role: you assist the Customer Data Steward at OmniForge. Use case: Duplicate Match Assistant (AIU-OMF-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

## AIU-OMF-02 Consent Gap Finder (Recommend)

Owner: Consent and Privacy Officer (OMF-R06). Flags customer records whose consent is missing, expired or unclear for a stated purpose.

### PR-OMF-006 Explain

```
Role: you assist the Consent and Privacy Officer at OmniForge. Use case: Consent Gap Finder (AIU-OMF-02). Explain in plain words what this use case does for construction contractors and ready-mix buyers, and list what it must never do.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OMF-007 Draft

```
Role: you assist the Consent and Privacy Officer at OmniForge. Use case: Consent Gap Finder (AIU-OMF-02). Using only the approved inputs below, draft the output for specialty chemicals and packaging converters about specialty compound sample requests. Mark anything you are unsure of.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OMF-008 Check

```
Role: you assist the Consent and Privacy Officer at OmniForge. Use case: Consent Gap Finder (AIU-OMF-02). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OMF-009 Explain a result

```
Role: you assist the Consent and Privacy Officer at OmniForge. Use case: Consent Gap Finder (AIU-OMF-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OMF-010 Escalate

```
Role: you assist the Consent and Privacy Officer at OmniForge. Use case: Consent Gap Finder (AIU-OMF-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

## AIU-OMF-03 Profile Completeness Monitor (Monitor)

Owner: Data Quality Analyst (OMF-R05). Tracks completeness and duplication by field and source and reports drift.

### PR-OMF-011 Explain

```
Role: you assist the Data Quality Analyst at OmniForge. Use case: Profile Completeness Monitor (AIU-OMF-03). Explain in plain words what this use case does for mining and minerals trade accounts, and list what it must never do.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OMF-012 Draft

```
Role: you assist the Data Quality Analyst at OmniForge. Use case: Profile Completeness Monitor (AIU-OMF-03). Using only the approved inputs below, draft the output for construction contractors and ready-mix buyers about certified low-carbon cement lines. Mark anything you are unsure of.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OMF-013 Check

```
Role: you assist the Data Quality Analyst at OmniForge. Use case: Profile Completeness Monitor (AIU-OMF-03). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OMF-014 Explain a result

```
Role: you assist the Data Quality Analyst at OmniForge. Use case: Profile Completeness Monitor (AIU-OMF-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OMF-015 Escalate

```
Role: you assist the Data Quality Analyst at OmniForge. Use case: Profile Completeness Monitor (AIU-OMF-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

## AIU-OMF-04 Sign-In Risk Summariser (Draft)

Owner: Security Operations Analyst (OMF-R10). Drafts a plain summary of suspicious sign-in patterns for an analyst to review.

### PR-OMF-016 Explain

```
Role: you assist the Security Operations Analyst at OmniForge. Use case: Sign-In Risk Summariser (AIU-OMF-04). Explain in plain words what this use case does for specialty chemicals and packaging converters, and list what it must never do.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OMF-017 Draft

```
Role: you assist the Security Operations Analyst at OmniForge. Use case: Sign-In Risk Summariser (AIU-OMF-04). Using only the approved inputs below, draft the output for mining and minerals trade accounts about technical-support service plans. Mark anything you are unsure of.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OMF-018 Check

```
Role: you assist the Security Operations Analyst at OmniForge. Use case: Sign-In Risk Summariser (AIU-OMF-04). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OMF-019 Explain a result

```
Role: you assist the Security Operations Analyst at OmniForge. Use case: Sign-In Risk Summariser (AIU-OMF-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OMF-020 Escalate

```
Role: you assist the Security Operations Analyst at OmniForge. Use case: Sign-In Risk Summariser (AIU-OMF-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

## AIU-OMF-05 Data-Subject Request Triage Assistant (Recommend)

Owner: Consent and Privacy Officer (OMF-R06). Classifies an incoming request and lists the systems to check, with the deadline.

### PR-OMF-021 Explain

```
Role: you assist the Consent and Privacy Officer at OmniForge. Use case: Data-Subject Request Triage Assistant (AIU-OMF-05). Explain in plain words what this use case does for construction contractors and ready-mix buyers, and list what it must never do.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OMF-022 Draft

```
Role: you assist the Consent and Privacy Officer at OmniForge. Use case: Data-Subject Request Triage Assistant (AIU-OMF-05). Using only the approved inputs below, draft the output for specialty chemicals and packaging converters about specialty compound sample requests. Mark anything you are unsure of.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OMF-023 Check

```
Role: you assist the Consent and Privacy Officer at OmniForge. Use case: Data-Subject Request Triage Assistant (AIU-OMF-05). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OMF-024 Explain a result

```
Role: you assist the Consent and Privacy Officer at OmniForge. Use case: Data-Subject Request Triage Assistant (AIU-OMF-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OMF-025 Escalate

```
Role: you assist the Consent and Privacy Officer at OmniForge. Use case: Data-Subject Request Triage Assistant (AIU-OMF-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

## AIU-OMF-06 Source Mapping Drafter (Draft)

Owner: Integration Lead for Customer Data (OMF-R07). Drafts field mappings between a source system and the customer record for review.

### PR-OMF-026 Explain

```
Role: you assist the Integration Lead for Customer Data at OmniForge. Use case: Source Mapping Drafter (AIU-OMF-06). Explain in plain words what this use case does for mining and minerals trade accounts, and list what it must never do.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OMF-027 Draft

```
Role: you assist the Integration Lead for Customer Data at OmniForge. Use case: Source Mapping Drafter (AIU-OMF-06). Using only the approved inputs below, draft the output for construction contractors and ready-mix buyers about certified low-carbon cement lines. Mark anything you are unsure of.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OMF-028 Check

```
Role: you assist the Integration Lead for Customer Data at OmniForge. Use case: Source Mapping Drafter (AIU-OMF-06). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OMF-029 Explain a result

```
Role: you assist the Integration Lead for Customer Data at OmniForge. Use case: Source Mapping Drafter (AIU-OMF-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OMF-030 Escalate

```
Role: you assist the Integration Lead for Customer Data at OmniForge. Use case: Source Mapping Drafter (AIU-OMF-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

## AIU-OMF-07 Preference Centre Copy Assistant (Draft)

Owner: Preference Centre Product Owner (OMF-R08). Drafts clear wording for choices and confirmations in the customer's language.

### PR-OMF-031 Explain

```
Role: you assist the Preference Centre Product Owner at OmniForge. Use case: Preference Centre Copy Assistant (AIU-OMF-07). Explain in plain words what this use case does for specialty chemicals and packaging converters, and list what it must never do.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OMF-032 Draft

```
Role: you assist the Preference Centre Product Owner at OmniForge. Use case: Preference Centre Copy Assistant (AIU-OMF-07). Using only the approved inputs below, draft the output for mining and minerals trade accounts about technical-support service plans. Mark anything you are unsure of.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OMF-033 Check

```
Role: you assist the Preference Centre Product Owner at OmniForge. Use case: Preference Centre Copy Assistant (AIU-OMF-07). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OMF-034 Explain a result

```
Role: you assist the Preference Centre Product Owner at OmniForge. Use case: Preference Centre Copy Assistant (AIU-OMF-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OMF-035 Escalate

```
Role: you assist the Preference Centre Product Owner at OmniForge. Use case: Preference Centre Copy Assistant (AIU-OMF-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

## AIU-OMF-08 Data-Sharing Register Assistant (Recommend)

Owner: Data Sharing and Partnerships Lead (OMF-R09). Checks a proposed share against recorded purposes and consent and lists the gaps.

### PR-OMF-036 Explain

```
Role: you assist the Data Sharing and Partnerships Lead at OmniForge. Use case: Data-Sharing Register Assistant (AIU-OMF-08). Explain in plain words what this use case does for construction contractors and ready-mix buyers, and list what it must never do.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OMF-037 Draft

```
Role: you assist the Data Sharing and Partnerships Lead at OmniForge. Use case: Data-Sharing Register Assistant (AIU-OMF-08). Using only the approved inputs below, draft the output for specialty chemicals and packaging converters about specialty compound sample requests. Mark anything you are unsure of.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OMF-038 Check

```
Role: you assist the Data Sharing and Partnerships Lead at OmniForge. Use case: Data-Sharing Register Assistant (AIU-OMF-08). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OMF-039 Explain a result

```
Role: you assist the Data Sharing and Partnerships Lead at OmniForge. Use case: Data-Sharing Register Assistant (AIU-OMF-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OMF-040 Escalate

```
Role: you assist the Data Sharing and Partnerships Lead at OmniForge. Use case: Data-Sharing Register Assistant (AIU-OMF-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

## AIU-OMF-09 Merge Risk Reviewer (Monitor)

Owner: AI Data Quality Steward (OMF-A02). Watches merges for patterns that suggest wrong matches and raises them.

### PR-OMF-041 Explain

```
Role: you assist the AI Data Quality Steward at OmniForge. Use case: Merge Risk Reviewer (AIU-OMF-09). Explain in plain words what this use case does for mining and minerals trade accounts, and list what it must never do.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OMF-042 Draft

```
Role: you assist the AI Data Quality Steward at OmniForge. Use case: Merge Risk Reviewer (AIU-OMF-09). Using only the approved inputs below, draft the output for construction contractors and ready-mix buyers about certified low-carbon cement lines. Mark anything you are unsure of.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OMF-043 Check

```
Role: you assist the AI Data Quality Steward at OmniForge. Use case: Merge Risk Reviewer (AIU-OMF-09). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OMF-044 Explain a result

```
Role: you assist the AI Data Quality Steward at OmniForge. Use case: Merge Risk Reviewer (AIU-OMF-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OMF-045 Escalate

```
Role: you assist the AI Data Quality Steward at OmniForge. Use case: Merge Risk Reviewer (AIU-OMF-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

## AIU-OMF-10 Access Review Preparer (Draft)

Owner: Identity and Access Lead (OMF-R02). Prepares the quarterly list of who can reach customer data and flags unusual access.

### PR-OMF-046 Explain

```
Role: you assist the Identity and Access Lead at OmniForge. Use case: Access Review Preparer (AIU-OMF-10). Explain in plain words what this use case does for specialty chemicals and packaging converters, and list what it must never do.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OMF-047 Draft

```
Role: you assist the Identity and Access Lead at OmniForge. Use case: Access Review Preparer (AIU-OMF-10). Using only the approved inputs below, draft the output for mining and minerals trade accounts about technical-support service plans. Mark anything you are unsure of.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OMF-048 Check

```
Role: you assist the Identity and Access Lead at OmniForge. Use case: Access Review Preparer (AIU-OMF-10). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OMF-049 Explain a result

```
Role: you assist the Identity and Access Lead at OmniForge. Use case: Access Review Preparer (AIU-OMF-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OMF-050 Escalate

```
Role: you assist the Identity and Access Lead at OmniForge. Use case: Access Review Preparer (AIU-OMF-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

## AIU-OMF-11 Measures Narrator (Draft)

Owner: Customer Identity Product Owner (OMF-R01). Drafts a short reading of sign-up, consent and quality measures, labelling scenario and measured figures.

### PR-OMF-051 Explain

```
Role: you assist the Customer Identity Product Owner at OmniForge. Use case: Measures Narrator (AIU-OMF-11). Explain in plain words what this use case does for construction contractors and ready-mix buyers, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OMF-052 Draft

```
Role: you assist the Customer Identity Product Owner at OmniForge. Use case: Measures Narrator (AIU-OMF-11). Using only the approved inputs below, draft the output for specialty chemicals and packaging converters about specialty compound sample requests. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OMF-053 Check

```
Role: you assist the Customer Identity Product Owner at OmniForge. Use case: Measures Narrator (AIU-OMF-11). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OMF-054 Explain a result

```
Role: you assist the Customer Identity Product Owner at OmniForge. Use case: Measures Narrator (AIU-OMF-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OMF-055 Escalate

```
Role: you assist the Customer Identity Product Owner at OmniForge. Use case: Measures Narrator (AIU-OMF-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

## AIU-OMF-12 Fairness and Exclusion Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OMF-A04). Checks whether identity or consent rules treat customer groups unevenly and reports findings.

### PR-OMF-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Fairness and Exclusion Auditor (AIU-OMF-12). Explain in plain words what this use case does for mining and minerals trade accounts, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OMF-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Fairness and Exclusion Auditor (AIU-OMF-12). Using only the approved inputs below, draft the output for construction contractors and ready-mix buyers about certified low-carbon cement lines. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OMF-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Fairness and Exclusion Auditor (AIU-OMF-12). Check the draft below against the rules in product-safety and trade-compliance wording, and the account-level consent of named buyers. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OMF-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Fairness and Exclusion Auditor (AIU-OMF-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OMF-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniForge. Use case: Fairness and Exclusion Auditor (AIU-OMF-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
