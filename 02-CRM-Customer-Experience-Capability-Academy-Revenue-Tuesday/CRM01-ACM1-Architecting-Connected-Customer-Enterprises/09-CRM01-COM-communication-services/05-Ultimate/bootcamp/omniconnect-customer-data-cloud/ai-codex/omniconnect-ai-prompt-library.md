# OmniConnect AI prompt library (CRM01)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OCN-01 Duplicate Match Assistant (Recommend)

Owner: Customer Data Steward (OCN-R04). Proposes likely duplicate customer records with the reason for each match for a steward to accept or reject.

### PR-OCN-001 Explain

```
Role: you assist the Customer Data Steward at OmniConnect. Use case: Duplicate Match Assistant (AIU-OCN-01). Explain in plain words what this use case does for fixed broadband households, and list what it must never do.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OCN-002 Draft

```
Role: you assist the Customer Data Steward at OmniConnect. Use case: Duplicate Match Assistant (AIU-OCN-01). Using only the approved inputs below, draft the output for enterprise connectivity and media advertisers about device and bundle promotions. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OCN-003 Check

```
Role: you assist the Customer Data Steward at OmniConnect. Use case: Duplicate Match Assistant (AIU-OCN-01). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OCN-004 Explain a result

```
Role: you assist the Customer Data Steward at OmniConnect. Use case: Duplicate Match Assistant (AIU-OCN-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OCN-005 Escalate

```
Role: you assist the Customer Data Steward at OmniConnect. Use case: Duplicate Match Assistant (AIU-OCN-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

## AIU-OCN-02 Consent Gap Finder (Recommend)

Owner: Consent and Privacy Officer (OCN-R06). Flags customer records whose consent is missing, expired or unclear for a stated purpose.

### PR-OCN-006 Explain

```
Role: you assist the Consent and Privacy Officer at OmniConnect. Use case: Consent Gap Finder (AIU-OCN-02). Explain in plain words what this use case does for mobile and 5G subscribers, and list what it must never do.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OCN-007 Draft

```
Role: you assist the Consent and Privacy Officer at OmniConnect. Use case: Consent Gap Finder (AIU-OCN-02). Using only the approved inputs below, draft the output for fixed broadband households about retention and churn-save offers. Mark anything you are unsure of.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OCN-008 Check

```
Role: you assist the Consent and Privacy Officer at OmniConnect. Use case: Consent Gap Finder (AIU-OCN-02). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OCN-009 Explain a result

```
Role: you assist the Consent and Privacy Officer at OmniConnect. Use case: Consent Gap Finder (AIU-OCN-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OCN-010 Escalate

```
Role: you assist the Consent and Privacy Officer at OmniConnect. Use case: Consent Gap Finder (AIU-OCN-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

## AIU-OCN-03 Profile Completeness Monitor (Monitor)

Owner: Data Quality Analyst (OCN-R05). Tracks completeness and duplication by field and source and reports drift.

### PR-OCN-011 Explain

```
Role: you assist the Data Quality Analyst at OmniConnect. Use case: Profile Completeness Monitor (AIU-OCN-03). Explain in plain words what this use case does for enterprise connectivity and media advertisers, and list what it must never do.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OCN-012 Draft

```
Role: you assist the Data Quality Analyst at OmniConnect. Use case: Profile Completeness Monitor (AIU-OCN-03). Using only the approved inputs below, draft the output for mobile and 5G subscribers about plan upgrade offers. Mark anything you are unsure of.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OCN-013 Check

```
Role: you assist the Data Quality Analyst at OmniConnect. Use case: Profile Completeness Monitor (AIU-OCN-03). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OCN-014 Explain a result

```
Role: you assist the Data Quality Analyst at OmniConnect. Use case: Profile Completeness Monitor (AIU-OCN-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OCN-015 Escalate

```
Role: you assist the Data Quality Analyst at OmniConnect. Use case: Profile Completeness Monitor (AIU-OCN-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

## AIU-OCN-04 Sign-In Risk Summariser (Draft)

Owner: Security Operations Analyst (OCN-R10). Drafts a plain summary of suspicious sign-in patterns for an analyst to review.

### PR-OCN-016 Explain

```
Role: you assist the Security Operations Analyst at OmniConnect. Use case: Sign-In Risk Summariser (AIU-OCN-04). Explain in plain words what this use case does for fixed broadband households, and list what it must never do.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OCN-017 Draft

```
Role: you assist the Security Operations Analyst at OmniConnect. Use case: Sign-In Risk Summariser (AIU-OCN-04). Using only the approved inputs below, draft the output for enterprise connectivity and media advertisers about device and bundle promotions. Mark anything you are unsure of.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OCN-018 Check

```
Role: you assist the Security Operations Analyst at OmniConnect. Use case: Sign-In Risk Summariser (AIU-OCN-04). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OCN-019 Explain a result

```
Role: you assist the Security Operations Analyst at OmniConnect. Use case: Sign-In Risk Summariser (AIU-OCN-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OCN-020 Escalate

```
Role: you assist the Security Operations Analyst at OmniConnect. Use case: Sign-In Risk Summariser (AIU-OCN-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

## AIU-OCN-05 Data-Subject Request Triage Assistant (Recommend)

Owner: Consent and Privacy Officer (OCN-R06). Classifies an incoming request and lists the systems to check, with the deadline.

### PR-OCN-021 Explain

```
Role: you assist the Consent and Privacy Officer at OmniConnect. Use case: Data-Subject Request Triage Assistant (AIU-OCN-05). Explain in plain words what this use case does for mobile and 5G subscribers, and list what it must never do.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OCN-022 Draft

```
Role: you assist the Consent and Privacy Officer at OmniConnect. Use case: Data-Subject Request Triage Assistant (AIU-OCN-05). Using only the approved inputs below, draft the output for fixed broadband households about retention and churn-save offers. Mark anything you are unsure of.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OCN-023 Check

```
Role: you assist the Consent and Privacy Officer at OmniConnect. Use case: Data-Subject Request Triage Assistant (AIU-OCN-05). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OCN-024 Explain a result

```
Role: you assist the Consent and Privacy Officer at OmniConnect. Use case: Data-Subject Request Triage Assistant (AIU-OCN-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OCN-025 Escalate

```
Role: you assist the Consent and Privacy Officer at OmniConnect. Use case: Data-Subject Request Triage Assistant (AIU-OCN-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

## AIU-OCN-06 Source Mapping Drafter (Draft)

Owner: Integration Lead for Customer Data (OCN-R07). Drafts field mappings between a source system and the customer record for review.

### PR-OCN-026 Explain

```
Role: you assist the Integration Lead for Customer Data at OmniConnect. Use case: Source Mapping Drafter (AIU-OCN-06). Explain in plain words what this use case does for enterprise connectivity and media advertisers, and list what it must never do.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OCN-027 Draft

```
Role: you assist the Integration Lead for Customer Data at OmniConnect. Use case: Source Mapping Drafter (AIU-OCN-06). Using only the approved inputs below, draft the output for mobile and 5G subscribers about plan upgrade offers. Mark anything you are unsure of.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OCN-028 Check

```
Role: you assist the Integration Lead for Customer Data at OmniConnect. Use case: Source Mapping Drafter (AIU-OCN-06). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OCN-029 Explain a result

```
Role: you assist the Integration Lead for Customer Data at OmniConnect. Use case: Source Mapping Drafter (AIU-OCN-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OCN-030 Escalate

```
Role: you assist the Integration Lead for Customer Data at OmniConnect. Use case: Source Mapping Drafter (AIU-OCN-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

## AIU-OCN-07 Preference Centre Copy Assistant (Draft)

Owner: Preference Centre Product Owner (OCN-R08). Drafts clear wording for choices and confirmations in the customer's language.

### PR-OCN-031 Explain

```
Role: you assist the Preference Centre Product Owner at OmniConnect. Use case: Preference Centre Copy Assistant (AIU-OCN-07). Explain in plain words what this use case does for fixed broadband households, and list what it must never do.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OCN-032 Draft

```
Role: you assist the Preference Centre Product Owner at OmniConnect. Use case: Preference Centre Copy Assistant (AIU-OCN-07). Using only the approved inputs below, draft the output for enterprise connectivity and media advertisers about device and bundle promotions. Mark anything you are unsure of.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OCN-033 Check

```
Role: you assist the Preference Centre Product Owner at OmniConnect. Use case: Preference Centre Copy Assistant (AIU-OCN-07). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OCN-034 Explain a result

```
Role: you assist the Preference Centre Product Owner at OmniConnect. Use case: Preference Centre Copy Assistant (AIU-OCN-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OCN-035 Escalate

```
Role: you assist the Preference Centre Product Owner at OmniConnect. Use case: Preference Centre Copy Assistant (AIU-OCN-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

## AIU-OCN-08 Data-Sharing Register Assistant (Recommend)

Owner: Data Sharing and Partnerships Lead (OCN-R09). Checks a proposed share against recorded purposes and consent and lists the gaps.

### PR-OCN-036 Explain

```
Role: you assist the Data Sharing and Partnerships Lead at OmniConnect. Use case: Data-Sharing Register Assistant (AIU-OCN-08). Explain in plain words what this use case does for mobile and 5G subscribers, and list what it must never do.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OCN-037 Draft

```
Role: you assist the Data Sharing and Partnerships Lead at OmniConnect. Use case: Data-Sharing Register Assistant (AIU-OCN-08). Using only the approved inputs below, draft the output for fixed broadband households about retention and churn-save offers. Mark anything you are unsure of.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OCN-038 Check

```
Role: you assist the Data Sharing and Partnerships Lead at OmniConnect. Use case: Data-Sharing Register Assistant (AIU-OCN-08). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OCN-039 Explain a result

```
Role: you assist the Data Sharing and Partnerships Lead at OmniConnect. Use case: Data-Sharing Register Assistant (AIU-OCN-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OCN-040 Escalate

```
Role: you assist the Data Sharing and Partnerships Lead at OmniConnect. Use case: Data-Sharing Register Assistant (AIU-OCN-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

## AIU-OCN-09 Merge Risk Reviewer (Monitor)

Owner: AI Data Quality Steward (OCN-A02). Watches merges for patterns that suggest wrong matches and raises them.

### PR-OCN-041 Explain

```
Role: you assist the AI Data Quality Steward at OmniConnect. Use case: Merge Risk Reviewer (AIU-OCN-09). Explain in plain words what this use case does for enterprise connectivity and media advertisers, and list what it must never do.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OCN-042 Draft

```
Role: you assist the AI Data Quality Steward at OmniConnect. Use case: Merge Risk Reviewer (AIU-OCN-09). Using only the approved inputs below, draft the output for mobile and 5G subscribers about plan upgrade offers. Mark anything you are unsure of.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OCN-043 Check

```
Role: you assist the AI Data Quality Steward at OmniConnect. Use case: Merge Risk Reviewer (AIU-OCN-09). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OCN-044 Explain a result

```
Role: you assist the AI Data Quality Steward at OmniConnect. Use case: Merge Risk Reviewer (AIU-OCN-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OCN-045 Escalate

```
Role: you assist the AI Data Quality Steward at OmniConnect. Use case: Merge Risk Reviewer (AIU-OCN-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

## AIU-OCN-10 Access Review Preparer (Draft)

Owner: Identity and Access Lead (OCN-R02). Prepares the quarterly list of who can reach customer data and flags unusual access.

### PR-OCN-046 Explain

```
Role: you assist the Identity and Access Lead at OmniConnect. Use case: Access Review Preparer (AIU-OCN-10). Explain in plain words what this use case does for fixed broadband households, and list what it must never do.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OCN-047 Draft

```
Role: you assist the Identity and Access Lead at OmniConnect. Use case: Access Review Preparer (AIU-OCN-10). Using only the approved inputs below, draft the output for enterprise connectivity and media advertisers about device and bundle promotions. Mark anything you are unsure of.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OCN-048 Check

```
Role: you assist the Identity and Access Lead at OmniConnect. Use case: Access Review Preparer (AIU-OCN-10). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OCN-049 Explain a result

```
Role: you assist the Identity and Access Lead at OmniConnect. Use case: Access Review Preparer (AIU-OCN-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OCN-050 Escalate

```
Role: you assist the Identity and Access Lead at OmniConnect. Use case: Access Review Preparer (AIU-OCN-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

## AIU-OCN-11 Measures Narrator (Draft)

Owner: Customer Identity Product Owner (OCN-R01). Drafts a short reading of sign-up, consent and quality measures, labelling scenario and measured figures.

### PR-OCN-051 Explain

```
Role: you assist the Customer Identity Product Owner at OmniConnect. Use case: Measures Narrator (AIU-OCN-11). Explain in plain words what this use case does for mobile and 5G subscribers, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OCN-052 Draft

```
Role: you assist the Customer Identity Product Owner at OmniConnect. Use case: Measures Narrator (AIU-OCN-11). Using only the approved inputs below, draft the output for fixed broadband households about retention and churn-save offers. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OCN-053 Check

```
Role: you assist the Customer Identity Product Owner at OmniConnect. Use case: Measures Narrator (AIU-OCN-11). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OCN-054 Explain a result

```
Role: you assist the Customer Identity Product Owner at OmniConnect. Use case: Measures Narrator (AIU-OCN-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OCN-055 Escalate

```
Role: you assist the Customer Identity Product Owner at OmniConnect. Use case: Measures Narrator (AIU-OCN-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

## AIU-OCN-12 Fairness and Exclusion Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OCN-A04). Checks whether identity or consent rules treat customer groups unevenly and reports findings.

### PR-OCN-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Fairness and Exclusion Auditor (AIU-OCN-12). Explain in plain words what this use case does for enterprise connectivity and media advertisers, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Fairness and Exclusion Auditor (AIU-OCN-12). Using only the approved inputs below, draft the output for mobile and 5G subscribers about plan upgrade offers. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Fairness and Exclusion Auditor (AIU-OCN-12). Check the draft below against the rules in telecom marketing-consent and do-not-call rules, mandatory service-notice duties and fair-usage disclosure. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Fairness and Exclusion Auditor (AIU-OCN-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OCN-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniConnect. Use case: Fairness and Exclusion Auditor (AIU-OCN-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
