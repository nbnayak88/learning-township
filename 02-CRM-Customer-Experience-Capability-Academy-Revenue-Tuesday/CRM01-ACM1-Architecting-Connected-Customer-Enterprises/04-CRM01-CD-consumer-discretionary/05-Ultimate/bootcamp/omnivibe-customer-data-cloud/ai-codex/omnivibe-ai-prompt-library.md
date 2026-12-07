# OmniVibe AI prompt library (CRM01)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVC-01 Duplicate Match Assistant (Recommend)

Owner: Customer Data Steward (OVC-R04). Proposes likely duplicate customer records with the reason for each match for a steward to accept or reject.

### PR-OVC-001 Explain

```
Role: you assist the Customer Data Steward at OmniVibe. Use case: Duplicate Match Assistant (AIU-OVC-01). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OVC-002 Draft

```
Role: you assist the Customer Data Steward at OmniVibe. Use case: Duplicate Match Assistant (AIU-OVC-01). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OVC-003 Check

```
Role: you assist the Customer Data Steward at OmniVibe. Use case: Duplicate Match Assistant (AIU-OVC-01). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OVC-004 Explain a result

```
Role: you assist the Customer Data Steward at OmniVibe. Use case: Duplicate Match Assistant (AIU-OVC-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OVC-005 Escalate

```
Role: you assist the Customer Data Steward at OmniVibe. Use case: Duplicate Match Assistant (AIU-OVC-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

## AIU-OVC-02 Consent Gap Finder (Recommend)

Owner: Consent and Privacy Officer (OVC-R06). Flags customer records whose consent is missing, expired or unclear for a stated purpose.

### PR-OVC-006 Explain

```
Role: you assist the Consent and Privacy Officer at OmniVibe. Use case: Consent Gap Finder (AIU-OVC-02). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OVC-007 Draft

```
Role: you assist the Consent and Privacy Officer at OmniVibe. Use case: Consent Gap Finder (AIU-OVC-02). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OVC-008 Check

```
Role: you assist the Consent and Privacy Officer at OmniVibe. Use case: Consent Gap Finder (AIU-OVC-02). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OVC-009 Explain a result

```
Role: you assist the Consent and Privacy Officer at OmniVibe. Use case: Consent Gap Finder (AIU-OVC-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OVC-010 Escalate

```
Role: you assist the Consent and Privacy Officer at OmniVibe. Use case: Consent Gap Finder (AIU-OVC-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

## AIU-OVC-03 Profile Completeness Monitor (Monitor)

Owner: Data Quality Analyst (OVC-R05). Tracks completeness and duplication by field and source and reports drift.

### PR-OVC-011 Explain

```
Role: you assist the Data Quality Analyst at OmniVibe. Use case: Profile Completeness Monitor (AIU-OVC-03). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OVC-012 Draft

```
Role: you assist the Data Quality Analyst at OmniVibe. Use case: Profile Completeness Monitor (AIU-OVC-03). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OVC-013 Check

```
Role: you assist the Data Quality Analyst at OmniVibe. Use case: Profile Completeness Monitor (AIU-OVC-03). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OVC-014 Explain a result

```
Role: you assist the Data Quality Analyst at OmniVibe. Use case: Profile Completeness Monitor (AIU-OVC-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OVC-015 Escalate

```
Role: you assist the Data Quality Analyst at OmniVibe. Use case: Profile Completeness Monitor (AIU-OVC-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

## AIU-OVC-04 Sign-In Risk Summariser (Draft)

Owner: Security Operations Analyst (OVC-R10). Drafts a plain summary of suspicious sign-in patterns for an analyst to review.

### PR-OVC-016 Explain

```
Role: you assist the Security Operations Analyst at OmniVibe. Use case: Sign-In Risk Summariser (AIU-OVC-04). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OVC-017 Draft

```
Role: you assist the Security Operations Analyst at OmniVibe. Use case: Sign-In Risk Summariser (AIU-OVC-04). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OVC-018 Check

```
Role: you assist the Security Operations Analyst at OmniVibe. Use case: Sign-In Risk Summariser (AIU-OVC-04). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OVC-019 Explain a result

```
Role: you assist the Security Operations Analyst at OmniVibe. Use case: Sign-In Risk Summariser (AIU-OVC-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OVC-020 Escalate

```
Role: you assist the Security Operations Analyst at OmniVibe. Use case: Sign-In Risk Summariser (AIU-OVC-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

## AIU-OVC-05 Data-Subject Request Triage Assistant (Recommend)

Owner: Consent and Privacy Officer (OVC-R06). Classifies an incoming request and lists the systems to check, with the deadline.

### PR-OVC-021 Explain

```
Role: you assist the Consent and Privacy Officer at OmniVibe. Use case: Data-Subject Request Triage Assistant (AIU-OVC-05). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OVC-022 Draft

```
Role: you assist the Consent and Privacy Officer at OmniVibe. Use case: Data-Subject Request Triage Assistant (AIU-OVC-05). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OVC-023 Check

```
Role: you assist the Consent and Privacy Officer at OmniVibe. Use case: Data-Subject Request Triage Assistant (AIU-OVC-05). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OVC-024 Explain a result

```
Role: you assist the Consent and Privacy Officer at OmniVibe. Use case: Data-Subject Request Triage Assistant (AIU-OVC-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OVC-025 Escalate

```
Role: you assist the Consent and Privacy Officer at OmniVibe. Use case: Data-Subject Request Triage Assistant (AIU-OVC-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

## AIU-OVC-06 Source Mapping Drafter (Draft)

Owner: Integration Lead for Customer Data (OVC-R07). Drafts field mappings between a source system and the customer record for review.

### PR-OVC-026 Explain

```
Role: you assist the Integration Lead for Customer Data at OmniVibe. Use case: Source Mapping Drafter (AIU-OVC-06). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OVC-027 Draft

```
Role: you assist the Integration Lead for Customer Data at OmniVibe. Use case: Source Mapping Drafter (AIU-OVC-06). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OVC-028 Check

```
Role: you assist the Integration Lead for Customer Data at OmniVibe. Use case: Source Mapping Drafter (AIU-OVC-06). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OVC-029 Explain a result

```
Role: you assist the Integration Lead for Customer Data at OmniVibe. Use case: Source Mapping Drafter (AIU-OVC-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OVC-030 Escalate

```
Role: you assist the Integration Lead for Customer Data at OmniVibe. Use case: Source Mapping Drafter (AIU-OVC-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

## AIU-OVC-07 Preference Centre Copy Assistant (Draft)

Owner: Preference Centre Product Owner (OVC-R08). Drafts clear wording for choices and confirmations in the customer's language.

### PR-OVC-031 Explain

```
Role: you assist the Preference Centre Product Owner at OmniVibe. Use case: Preference Centre Copy Assistant (AIU-OVC-07). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OVC-032 Draft

```
Role: you assist the Preference Centre Product Owner at OmniVibe. Use case: Preference Centre Copy Assistant (AIU-OVC-07). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OVC-033 Check

```
Role: you assist the Preference Centre Product Owner at OmniVibe. Use case: Preference Centre Copy Assistant (AIU-OVC-07). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OVC-034 Explain a result

```
Role: you assist the Preference Centre Product Owner at OmniVibe. Use case: Preference Centre Copy Assistant (AIU-OVC-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OVC-035 Escalate

```
Role: you assist the Preference Centre Product Owner at OmniVibe. Use case: Preference Centre Copy Assistant (AIU-OVC-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

## AIU-OVC-08 Data-Sharing Register Assistant (Recommend)

Owner: Data Sharing and Partnerships Lead (OVC-R09). Checks a proposed share against recorded purposes and consent and lists the gaps.

### PR-OVC-036 Explain

```
Role: you assist the Data Sharing and Partnerships Lead at OmniVibe. Use case: Data-Sharing Register Assistant (AIU-OVC-08). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OVC-037 Draft

```
Role: you assist the Data Sharing and Partnerships Lead at OmniVibe. Use case: Data-Sharing Register Assistant (AIU-OVC-08). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OVC-038 Check

```
Role: you assist the Data Sharing and Partnerships Lead at OmniVibe. Use case: Data-Sharing Register Assistant (AIU-OVC-08). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OVC-039 Explain a result

```
Role: you assist the Data Sharing and Partnerships Lead at OmniVibe. Use case: Data-Sharing Register Assistant (AIU-OVC-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OVC-040 Escalate

```
Role: you assist the Data Sharing and Partnerships Lead at OmniVibe. Use case: Data-Sharing Register Assistant (AIU-OVC-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

## AIU-OVC-09 Merge Risk Reviewer (Monitor)

Owner: AI Data Quality Steward (OVC-A02). Watches merges for patterns that suggest wrong matches and raises them.

### PR-OVC-041 Explain

```
Role: you assist the AI Data Quality Steward at OmniVibe. Use case: Merge Risk Reviewer (AIU-OVC-09). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OVC-042 Draft

```
Role: you assist the AI Data Quality Steward at OmniVibe. Use case: Merge Risk Reviewer (AIU-OVC-09). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OVC-043 Check

```
Role: you assist the AI Data Quality Steward at OmniVibe. Use case: Merge Risk Reviewer (AIU-OVC-09). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OVC-044 Explain a result

```
Role: you assist the AI Data Quality Steward at OmniVibe. Use case: Merge Risk Reviewer (AIU-OVC-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OVC-045 Escalate

```
Role: you assist the AI Data Quality Steward at OmniVibe. Use case: Merge Risk Reviewer (AIU-OVC-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

## AIU-OVC-10 Access Review Preparer (Draft)

Owner: Identity and Access Lead (OVC-R02). Prepares the quarterly list of who can reach customer data and flags unusual access.

### PR-OVC-046 Explain

```
Role: you assist the Identity and Access Lead at OmniVibe. Use case: Access Review Preparer (AIU-OVC-10). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OVC-047 Draft

```
Role: you assist the Identity and Access Lead at OmniVibe. Use case: Access Review Preparer (AIU-OVC-10). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OVC-048 Check

```
Role: you assist the Identity and Access Lead at OmniVibe. Use case: Access Review Preparer (AIU-OVC-10). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OVC-049 Explain a result

```
Role: you assist the Identity and Access Lead at OmniVibe. Use case: Access Review Preparer (AIU-OVC-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OVC-050 Escalate

```
Role: you assist the Identity and Access Lead at OmniVibe. Use case: Access Review Preparer (AIU-OVC-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

## AIU-OVC-11 Measures Narrator (Draft)

Owner: Customer Identity Product Owner (OVC-R01). Drafts a short reading of sign-up, consent and quality measures, labelling scenario and measured figures.

### PR-OVC-051 Explain

```
Role: you assist the Customer Identity Product Owner at OmniVibe. Use case: Measures Narrator (AIU-OVC-11). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OVC-052 Draft

```
Role: you assist the Customer Identity Product Owner at OmniVibe. Use case: Measures Narrator (AIU-OVC-11). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OVC-053 Check

```
Role: you assist the Customer Identity Product Owner at OmniVibe. Use case: Measures Narrator (AIU-OVC-11). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OVC-054 Explain a result

```
Role: you assist the Customer Identity Product Owner at OmniVibe. Use case: Measures Narrator (AIU-OVC-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OVC-055 Escalate

```
Role: you assist the Customer Identity Product Owner at OmniVibe. Use case: Measures Narrator (AIU-OVC-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

## AIU-OVC-12 Fairness and Exclusion Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OVC-A04). Checks whether identity or consent rules treat customer groups unevenly and reports findings.

### PR-OVC-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Exclusion Auditor (AIU-OVC-12). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Exclusion Auditor (AIU-OVC-12). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Exclusion Auditor (AIU-OVC-12). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Exclusion Auditor (AIU-OVC-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Exclusion Auditor (AIU-OVC-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
