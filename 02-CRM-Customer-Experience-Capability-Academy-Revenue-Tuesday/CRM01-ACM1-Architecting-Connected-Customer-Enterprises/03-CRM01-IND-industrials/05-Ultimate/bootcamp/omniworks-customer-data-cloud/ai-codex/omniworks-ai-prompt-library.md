# OmniWorks AI prompt library (CRM01)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OW-01 Duplicate Match Assistant (Recommend)

Owner: Customer Data Steward (OW-R04). Proposes likely duplicate customer records with the reason for each match for a steward to accept or reject.

### PR-OW-001 Explain

```
Role: you assist the Customer Data Steward at OmniWorks. Use case: Duplicate Match Assistant (AIU-OW-01). Explain in plain words what this use case does for service-contract fleet operators, and list what it must never do.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OW-002 Draft

```
Role: you assist the Customer Data Steward at OmniWorks. Use case: Duplicate Match Assistant (AIU-OW-01). Using only the approved inputs below, draft the output for distributors and channel partners about upgrade and retrofit kits. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OW-003 Check

```
Role: you assist the Customer Data Steward at OmniWorks. Use case: Duplicate Match Assistant (AIU-OW-01). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OW-004 Explain a result

```
Role: you assist the Customer Data Steward at OmniWorks. Use case: Duplicate Match Assistant (AIU-OW-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OW-005 Escalate

```
Role: you assist the Customer Data Steward at OmniWorks. Use case: Duplicate Match Assistant (AIU-OW-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

## AIU-OW-02 Consent Gap Finder (Recommend)

Owner: Consent and Privacy Officer (OW-R06). Flags customer records whose consent is missing, expired or unclear for a stated purpose.

### PR-OW-006 Explain

```
Role: you assist the Consent and Privacy Officer at OmniWorks. Use case: Consent Gap Finder (AIU-OW-02). Explain in plain words what this use case does for OEM and plant-operator buyers, and list what it must never do.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OW-007 Draft

```
Role: you assist the Consent and Privacy Officer at OmniWorks. Use case: Consent Gap Finder (AIU-OW-02). Using only the approved inputs below, draft the output for service-contract fleet operators about service-agreement renewals. Mark anything you are unsure of.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OW-008 Check

```
Role: you assist the Consent and Privacy Officer at OmniWorks. Use case: Consent Gap Finder (AIU-OW-02). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OW-009 Explain a result

```
Role: you assist the Consent and Privacy Officer at OmniWorks. Use case: Consent Gap Finder (AIU-OW-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OW-010 Escalate

```
Role: you assist the Consent and Privacy Officer at OmniWorks. Use case: Consent Gap Finder (AIU-OW-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

## AIU-OW-03 Profile Completeness Monitor (Monitor)

Owner: Data Quality Analyst (OW-R05). Tracks completeness and duplication by field and source and reports drift.

### PR-OW-011 Explain

```
Role: you assist the Data Quality Analyst at OmniWorks. Use case: Profile Completeness Monitor (AIU-OW-03). Explain in plain words what this use case does for distributors and channel partners, and list what it must never do.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OW-012 Draft

```
Role: you assist the Data Quality Analyst at OmniWorks. Use case: Profile Completeness Monitor (AIU-OW-03). Using only the approved inputs below, draft the output for OEM and plant-operator buyers about spare-parts reorder reminders. Mark anything you are unsure of.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OW-013 Check

```
Role: you assist the Data Quality Analyst at OmniWorks. Use case: Profile Completeness Monitor (AIU-OW-03). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OW-014 Explain a result

```
Role: you assist the Data Quality Analyst at OmniWorks. Use case: Profile Completeness Monitor (AIU-OW-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OW-015 Escalate

```
Role: you assist the Data Quality Analyst at OmniWorks. Use case: Profile Completeness Monitor (AIU-OW-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

## AIU-OW-04 Sign-In Risk Summariser (Draft)

Owner: Security Operations Analyst (OW-R10). Drafts a plain summary of suspicious sign-in patterns for an analyst to review.

### PR-OW-016 Explain

```
Role: you assist the Security Operations Analyst at OmniWorks. Use case: Sign-In Risk Summariser (AIU-OW-04). Explain in plain words what this use case does for service-contract fleet operators, and list what it must never do.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OW-017 Draft

```
Role: you assist the Security Operations Analyst at OmniWorks. Use case: Sign-In Risk Summariser (AIU-OW-04). Using only the approved inputs below, draft the output for distributors and channel partners about upgrade and retrofit kits. Mark anything you are unsure of.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OW-018 Check

```
Role: you assist the Security Operations Analyst at OmniWorks. Use case: Sign-In Risk Summariser (AIU-OW-04). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OW-019 Explain a result

```
Role: you assist the Security Operations Analyst at OmniWorks. Use case: Sign-In Risk Summariser (AIU-OW-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OW-020 Escalate

```
Role: you assist the Security Operations Analyst at OmniWorks. Use case: Sign-In Risk Summariser (AIU-OW-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

## AIU-OW-05 Data-Subject Request Triage Assistant (Recommend)

Owner: Consent and Privacy Officer (OW-R06). Classifies an incoming request and lists the systems to check, with the deadline.

### PR-OW-021 Explain

```
Role: you assist the Consent and Privacy Officer at OmniWorks. Use case: Data-Subject Request Triage Assistant (AIU-OW-05). Explain in plain words what this use case does for OEM and plant-operator buyers, and list what it must never do.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OW-022 Draft

```
Role: you assist the Consent and Privacy Officer at OmniWorks. Use case: Data-Subject Request Triage Assistant (AIU-OW-05). Using only the approved inputs below, draft the output for service-contract fleet operators about service-agreement renewals. Mark anything you are unsure of.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OW-023 Check

```
Role: you assist the Consent and Privacy Officer at OmniWorks. Use case: Data-Subject Request Triage Assistant (AIU-OW-05). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OW-024 Explain a result

```
Role: you assist the Consent and Privacy Officer at OmniWorks. Use case: Data-Subject Request Triage Assistant (AIU-OW-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OW-025 Escalate

```
Role: you assist the Consent and Privacy Officer at OmniWorks. Use case: Data-Subject Request Triage Assistant (AIU-OW-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

## AIU-OW-06 Source Mapping Drafter (Draft)

Owner: Integration Lead for Customer Data (OW-R07). Drafts field mappings between a source system and the customer record for review.

### PR-OW-026 Explain

```
Role: you assist the Integration Lead for Customer Data at OmniWorks. Use case: Source Mapping Drafter (AIU-OW-06). Explain in plain words what this use case does for distributors and channel partners, and list what it must never do.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OW-027 Draft

```
Role: you assist the Integration Lead for Customer Data at OmniWorks. Use case: Source Mapping Drafter (AIU-OW-06). Using only the approved inputs below, draft the output for OEM and plant-operator buyers about spare-parts reorder reminders. Mark anything you are unsure of.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OW-028 Check

```
Role: you assist the Integration Lead for Customer Data at OmniWorks. Use case: Source Mapping Drafter (AIU-OW-06). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OW-029 Explain a result

```
Role: you assist the Integration Lead for Customer Data at OmniWorks. Use case: Source Mapping Drafter (AIU-OW-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OW-030 Escalate

```
Role: you assist the Integration Lead for Customer Data at OmniWorks. Use case: Source Mapping Drafter (AIU-OW-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

## AIU-OW-07 Preference Centre Copy Assistant (Draft)

Owner: Preference Centre Product Owner (OW-R08). Drafts clear wording for choices and confirmations in the customer's language.

### PR-OW-031 Explain

```
Role: you assist the Preference Centre Product Owner at OmniWorks. Use case: Preference Centre Copy Assistant (AIU-OW-07). Explain in plain words what this use case does for service-contract fleet operators, and list what it must never do.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OW-032 Draft

```
Role: you assist the Preference Centre Product Owner at OmniWorks. Use case: Preference Centre Copy Assistant (AIU-OW-07). Using only the approved inputs below, draft the output for distributors and channel partners about upgrade and retrofit kits. Mark anything you are unsure of.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OW-033 Check

```
Role: you assist the Preference Centre Product Owner at OmniWorks. Use case: Preference Centre Copy Assistant (AIU-OW-07). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OW-034 Explain a result

```
Role: you assist the Preference Centre Product Owner at OmniWorks. Use case: Preference Centre Copy Assistant (AIU-OW-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OW-035 Escalate

```
Role: you assist the Preference Centre Product Owner at OmniWorks. Use case: Preference Centre Copy Assistant (AIU-OW-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

## AIU-OW-08 Data-Sharing Register Assistant (Recommend)

Owner: Data Sharing and Partnerships Lead (OW-R09). Checks a proposed share against recorded purposes and consent and lists the gaps.

### PR-OW-036 Explain

```
Role: you assist the Data Sharing and Partnerships Lead at OmniWorks. Use case: Data-Sharing Register Assistant (AIU-OW-08). Explain in plain words what this use case does for OEM and plant-operator buyers, and list what it must never do.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OW-037 Draft

```
Role: you assist the Data Sharing and Partnerships Lead at OmniWorks. Use case: Data-Sharing Register Assistant (AIU-OW-08). Using only the approved inputs below, draft the output for service-contract fleet operators about service-agreement renewals. Mark anything you are unsure of.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OW-038 Check

```
Role: you assist the Data Sharing and Partnerships Lead at OmniWorks. Use case: Data-Sharing Register Assistant (AIU-OW-08). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OW-039 Explain a result

```
Role: you assist the Data Sharing and Partnerships Lead at OmniWorks. Use case: Data-Sharing Register Assistant (AIU-OW-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OW-040 Escalate

```
Role: you assist the Data Sharing and Partnerships Lead at OmniWorks. Use case: Data-Sharing Register Assistant (AIU-OW-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

## AIU-OW-09 Merge Risk Reviewer (Monitor)

Owner: AI Data Quality Steward (OW-A02). Watches merges for patterns that suggest wrong matches and raises them.

### PR-OW-041 Explain

```
Role: you assist the AI Data Quality Steward at OmniWorks. Use case: Merge Risk Reviewer (AIU-OW-09). Explain in plain words what this use case does for distributors and channel partners, and list what it must never do.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OW-042 Draft

```
Role: you assist the AI Data Quality Steward at OmniWorks. Use case: Merge Risk Reviewer (AIU-OW-09). Using only the approved inputs below, draft the output for OEM and plant-operator buyers about spare-parts reorder reminders. Mark anything you are unsure of.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OW-043 Check

```
Role: you assist the AI Data Quality Steward at OmniWorks. Use case: Merge Risk Reviewer (AIU-OW-09). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OW-044 Explain a result

```
Role: you assist the AI Data Quality Steward at OmniWorks. Use case: Merge Risk Reviewer (AIU-OW-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OW-045 Escalate

```
Role: you assist the AI Data Quality Steward at OmniWorks. Use case: Merge Risk Reviewer (AIU-OW-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

## AIU-OW-10 Access Review Preparer (Draft)

Owner: Identity and Access Lead (OW-R02). Prepares the quarterly list of who can reach customer data and flags unusual access.

### PR-OW-046 Explain

```
Role: you assist the Identity and Access Lead at OmniWorks. Use case: Access Review Preparer (AIU-OW-10). Explain in plain words what this use case does for service-contract fleet operators, and list what it must never do.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OW-047 Draft

```
Role: you assist the Identity and Access Lead at OmniWorks. Use case: Access Review Preparer (AIU-OW-10). Using only the approved inputs below, draft the output for distributors and channel partners about upgrade and retrofit kits. Mark anything you are unsure of.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OW-048 Check

```
Role: you assist the Identity and Access Lead at OmniWorks. Use case: Access Review Preparer (AIU-OW-10). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OW-049 Explain a result

```
Role: you assist the Identity and Access Lead at OmniWorks. Use case: Access Review Preparer (AIU-OW-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OW-050 Escalate

```
Role: you assist the Identity and Access Lead at OmniWorks. Use case: Access Review Preparer (AIU-OW-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

## AIU-OW-11 Measures Narrator (Draft)

Owner: Customer Identity Product Owner (OW-R01). Drafts a short reading of sign-up, consent and quality measures, labelling scenario and measured figures.

### PR-OW-051 Explain

```
Role: you assist the Customer Identity Product Owner at OmniWorks. Use case: Measures Narrator (AIU-OW-11). Explain in plain words what this use case does for OEM and plant-operator buyers, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OW-052 Draft

```
Role: you assist the Customer Identity Product Owner at OmniWorks. Use case: Measures Narrator (AIU-OW-11). Using only the approved inputs below, draft the output for service-contract fleet operators about service-agreement renewals. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OW-053 Check

```
Role: you assist the Customer Identity Product Owner at OmniWorks. Use case: Measures Narrator (AIU-OW-11). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OW-054 Explain a result

```
Role: you assist the Customer Identity Product Owner at OmniWorks. Use case: Measures Narrator (AIU-OW-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OW-055 Escalate

```
Role: you assist the Customer Identity Product Owner at OmniWorks. Use case: Measures Narrator (AIU-OW-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

## AIU-OW-12 Fairness and Exclusion Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OW-A04). Checks whether identity or consent rules treat customer groups unevenly and reports findings.

### PR-OW-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Fairness and Exclusion Auditor (AIU-OW-12). Explain in plain words what this use case does for distributors and channel partners, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Fairness and Exclusion Auditor (AIU-OW-12). Using only the approved inputs below, draft the output for OEM and plant-operator buyers about spare-parts reorder reminders. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Fairness and Exclusion Auditor (AIU-OW-12). Check the draft below against the rules in export-control restrictions and the entitlements written in each service contract. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Fairness and Exclusion Auditor (AIU-OW-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OW-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniWorks. Use case: Fairness and Exclusion Auditor (AIU-OW-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
