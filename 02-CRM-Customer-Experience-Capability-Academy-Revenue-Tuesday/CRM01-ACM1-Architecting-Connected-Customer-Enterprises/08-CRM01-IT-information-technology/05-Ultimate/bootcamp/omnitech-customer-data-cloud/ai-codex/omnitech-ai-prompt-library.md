# OmniTech AI prompt library (CRM01)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OTS-01 Duplicate Match Assistant (Recommend)

Owner: Customer Data Steward (OTS-R04). Proposes likely duplicate customer records with the reason for each match for a steward to accept or reject.

### PR-OTS-001 Explain

```
Role: you assist the Customer Data Steward at OmniTech. Use case: Duplicate Match Assistant (AIU-OTS-01). Explain in plain words what this use case does for enterprise IT buyers and renewal contacts, and list what it must never do.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OTS-002 Draft

```
Role: you assist the Customer Data Steward at OmniTech. Use case: Duplicate Match Assistant (AIU-OTS-01). Using only the approved inputs below, draft the output for reseller and partner contacts about product release and security notices. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OTS-003 Check

```
Role: you assist the Customer Data Steward at OmniTech. Use case: Duplicate Match Assistant (AIU-OTS-01). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OTS-004 Explain a result

```
Role: you assist the Customer Data Steward at OmniTech. Use case: Duplicate Match Assistant (AIU-OTS-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OTS-005 Escalate

```
Role: you assist the Customer Data Steward at OmniTech. Use case: Duplicate Match Assistant (AIU-OTS-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

## AIU-OTS-02 Consent Gap Finder (Recommend)

Owner: Consent and Privacy Officer (OTS-R06). Flags customer records whose consent is missing, expired or unclear for a stated purpose.

### PR-OTS-006 Explain

```
Role: you assist the Consent and Privacy Officer at OmniTech. Use case: Consent Gap Finder (AIU-OTS-02). Explain in plain words what this use case does for developer and trial users, and list what it must never do.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OTS-007 Draft

```
Role: you assist the Consent and Privacy Officer at OmniTech. Use case: Consent Gap Finder (AIU-OTS-02). Using only the approved inputs below, draft the output for enterprise IT buyers and renewal contacts about renewal and expansion offers. Mark anything you are unsure of.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OTS-008 Check

```
Role: you assist the Consent and Privacy Officer at OmniTech. Use case: Consent Gap Finder (AIU-OTS-02). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OTS-009 Explain a result

```
Role: you assist the Consent and Privacy Officer at OmniTech. Use case: Consent Gap Finder (AIU-OTS-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OTS-010 Escalate

```
Role: you assist the Consent and Privacy Officer at OmniTech. Use case: Consent Gap Finder (AIU-OTS-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

## AIU-OTS-03 Profile Completeness Monitor (Monitor)

Owner: Data Quality Analyst (OTS-R05). Tracks completeness and duplication by field and source and reports drift.

### PR-OTS-011 Explain

```
Role: you assist the Data Quality Analyst at OmniTech. Use case: Profile Completeness Monitor (AIU-OTS-03). Explain in plain words what this use case does for reseller and partner contacts, and list what it must never do.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OTS-012 Draft

```
Role: you assist the Data Quality Analyst at OmniTech. Use case: Profile Completeness Monitor (AIU-OTS-03). Using only the approved inputs below, draft the output for developer and trial users about trial-to-paid conversion. Mark anything you are unsure of.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OTS-013 Check

```
Role: you assist the Data Quality Analyst at OmniTech. Use case: Profile Completeness Monitor (AIU-OTS-03). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OTS-014 Explain a result

```
Role: you assist the Data Quality Analyst at OmniTech. Use case: Profile Completeness Monitor (AIU-OTS-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OTS-015 Escalate

```
Role: you assist the Data Quality Analyst at OmniTech. Use case: Profile Completeness Monitor (AIU-OTS-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

## AIU-OTS-04 Sign-In Risk Summariser (Draft)

Owner: Security Operations Analyst (OTS-R10). Drafts a plain summary of suspicious sign-in patterns for an analyst to review.

### PR-OTS-016 Explain

```
Role: you assist the Security Operations Analyst at OmniTech. Use case: Sign-In Risk Summariser (AIU-OTS-04). Explain in plain words what this use case does for enterprise IT buyers and renewal contacts, and list what it must never do.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OTS-017 Draft

```
Role: you assist the Security Operations Analyst at OmniTech. Use case: Sign-In Risk Summariser (AIU-OTS-04). Using only the approved inputs below, draft the output for reseller and partner contacts about product release and security notices. Mark anything you are unsure of.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OTS-018 Check

```
Role: you assist the Security Operations Analyst at OmniTech. Use case: Sign-In Risk Summariser (AIU-OTS-04). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OTS-019 Explain a result

```
Role: you assist the Security Operations Analyst at OmniTech. Use case: Sign-In Risk Summariser (AIU-OTS-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OTS-020 Escalate

```
Role: you assist the Security Operations Analyst at OmniTech. Use case: Sign-In Risk Summariser (AIU-OTS-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

## AIU-OTS-05 Data-Subject Request Triage Assistant (Recommend)

Owner: Consent and Privacy Officer (OTS-R06). Classifies an incoming request and lists the systems to check, with the deadline.

### PR-OTS-021 Explain

```
Role: you assist the Consent and Privacy Officer at OmniTech. Use case: Data-Subject Request Triage Assistant (AIU-OTS-05). Explain in plain words what this use case does for developer and trial users, and list what it must never do.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OTS-022 Draft

```
Role: you assist the Consent and Privacy Officer at OmniTech. Use case: Data-Subject Request Triage Assistant (AIU-OTS-05). Using only the approved inputs below, draft the output for enterprise IT buyers and renewal contacts about renewal and expansion offers. Mark anything you are unsure of.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OTS-023 Check

```
Role: you assist the Consent and Privacy Officer at OmniTech. Use case: Data-Subject Request Triage Assistant (AIU-OTS-05). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OTS-024 Explain a result

```
Role: you assist the Consent and Privacy Officer at OmniTech. Use case: Data-Subject Request Triage Assistant (AIU-OTS-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OTS-025 Escalate

```
Role: you assist the Consent and Privacy Officer at OmniTech. Use case: Data-Subject Request Triage Assistant (AIU-OTS-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

## AIU-OTS-06 Source Mapping Drafter (Draft)

Owner: Integration Lead for Customer Data (OTS-R07). Drafts field mappings between a source system and the customer record for review.

### PR-OTS-026 Explain

```
Role: you assist the Integration Lead for Customer Data at OmniTech. Use case: Source Mapping Drafter (AIU-OTS-06). Explain in plain words what this use case does for reseller and partner contacts, and list what it must never do.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OTS-027 Draft

```
Role: you assist the Integration Lead for Customer Data at OmniTech. Use case: Source Mapping Drafter (AIU-OTS-06). Using only the approved inputs below, draft the output for developer and trial users about trial-to-paid conversion. Mark anything you are unsure of.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OTS-028 Check

```
Role: you assist the Integration Lead for Customer Data at OmniTech. Use case: Source Mapping Drafter (AIU-OTS-06). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OTS-029 Explain a result

```
Role: you assist the Integration Lead for Customer Data at OmniTech. Use case: Source Mapping Drafter (AIU-OTS-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OTS-030 Escalate

```
Role: you assist the Integration Lead for Customer Data at OmniTech. Use case: Source Mapping Drafter (AIU-OTS-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

## AIU-OTS-07 Preference Centre Copy Assistant (Draft)

Owner: Preference Centre Product Owner (OTS-R08). Drafts clear wording for choices and confirmations in the customer's language.

### PR-OTS-031 Explain

```
Role: you assist the Preference Centre Product Owner at OmniTech. Use case: Preference Centre Copy Assistant (AIU-OTS-07). Explain in plain words what this use case does for enterprise IT buyers and renewal contacts, and list what it must never do.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OTS-032 Draft

```
Role: you assist the Preference Centre Product Owner at OmniTech. Use case: Preference Centre Copy Assistant (AIU-OTS-07). Using only the approved inputs below, draft the output for reseller and partner contacts about product release and security notices. Mark anything you are unsure of.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OTS-033 Check

```
Role: you assist the Preference Centre Product Owner at OmniTech. Use case: Preference Centre Copy Assistant (AIU-OTS-07). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OTS-034 Explain a result

```
Role: you assist the Preference Centre Product Owner at OmniTech. Use case: Preference Centre Copy Assistant (AIU-OTS-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OTS-035 Escalate

```
Role: you assist the Preference Centre Product Owner at OmniTech. Use case: Preference Centre Copy Assistant (AIU-OTS-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

## AIU-OTS-08 Data-Sharing Register Assistant (Recommend)

Owner: Data Sharing and Partnerships Lead (OTS-R09). Checks a proposed share against recorded purposes and consent and lists the gaps.

### PR-OTS-036 Explain

```
Role: you assist the Data Sharing and Partnerships Lead at OmniTech. Use case: Data-Sharing Register Assistant (AIU-OTS-08). Explain in plain words what this use case does for developer and trial users, and list what it must never do.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OTS-037 Draft

```
Role: you assist the Data Sharing and Partnerships Lead at OmniTech. Use case: Data-Sharing Register Assistant (AIU-OTS-08). Using only the approved inputs below, draft the output for enterprise IT buyers and renewal contacts about renewal and expansion offers. Mark anything you are unsure of.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OTS-038 Check

```
Role: you assist the Data Sharing and Partnerships Lead at OmniTech. Use case: Data-Sharing Register Assistant (AIU-OTS-08). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OTS-039 Explain a result

```
Role: you assist the Data Sharing and Partnerships Lead at OmniTech. Use case: Data-Sharing Register Assistant (AIU-OTS-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OTS-040 Escalate

```
Role: you assist the Data Sharing and Partnerships Lead at OmniTech. Use case: Data-Sharing Register Assistant (AIU-OTS-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

## AIU-OTS-09 Merge Risk Reviewer (Monitor)

Owner: AI Data Quality Steward (OTS-A02). Watches merges for patterns that suggest wrong matches and raises them.

### PR-OTS-041 Explain

```
Role: you assist the AI Data Quality Steward at OmniTech. Use case: Merge Risk Reviewer (AIU-OTS-09). Explain in plain words what this use case does for reseller and partner contacts, and list what it must never do.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OTS-042 Draft

```
Role: you assist the AI Data Quality Steward at OmniTech. Use case: Merge Risk Reviewer (AIU-OTS-09). Using only the approved inputs below, draft the output for developer and trial users about trial-to-paid conversion. Mark anything you are unsure of.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OTS-043 Check

```
Role: you assist the AI Data Quality Steward at OmniTech. Use case: Merge Risk Reviewer (AIU-OTS-09). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OTS-044 Explain a result

```
Role: you assist the AI Data Quality Steward at OmniTech. Use case: Merge Risk Reviewer (AIU-OTS-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OTS-045 Escalate

```
Role: you assist the AI Data Quality Steward at OmniTech. Use case: Merge Risk Reviewer (AIU-OTS-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

## AIU-OTS-10 Access Review Preparer (Draft)

Owner: Identity and Access Lead (OTS-R02). Prepares the quarterly list of who can reach customer data and flags unusual access.

### PR-OTS-046 Explain

```
Role: you assist the Identity and Access Lead at OmniTech. Use case: Access Review Preparer (AIU-OTS-10). Explain in plain words what this use case does for enterprise IT buyers and renewal contacts, and list what it must never do.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OTS-047 Draft

```
Role: you assist the Identity and Access Lead at OmniTech. Use case: Access Review Preparer (AIU-OTS-10). Using only the approved inputs below, draft the output for reseller and partner contacts about product release and security notices. Mark anything you are unsure of.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OTS-048 Check

```
Role: you assist the Identity and Access Lead at OmniTech. Use case: Access Review Preparer (AIU-OTS-10). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OTS-049 Explain a result

```
Role: you assist the Identity and Access Lead at OmniTech. Use case: Access Review Preparer (AIU-OTS-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OTS-050 Escalate

```
Role: you assist the Identity and Access Lead at OmniTech. Use case: Access Review Preparer (AIU-OTS-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

## AIU-OTS-11 Measures Narrator (Draft)

Owner: Customer Identity Product Owner (OTS-R01). Drafts a short reading of sign-up, consent and quality measures, labelling scenario and measured figures.

### PR-OTS-051 Explain

```
Role: you assist the Customer Identity Product Owner at OmniTech. Use case: Measures Narrator (AIU-OTS-11). Explain in plain words what this use case does for developer and trial users, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OTS-052 Draft

```
Role: you assist the Customer Identity Product Owner at OmniTech. Use case: Measures Narrator (AIU-OTS-11). Using only the approved inputs below, draft the output for enterprise IT buyers and renewal contacts about renewal and expansion offers. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OTS-053 Check

```
Role: you assist the Customer Identity Product Owner at OmniTech. Use case: Measures Narrator (AIU-OTS-11). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OTS-054 Explain a result

```
Role: you assist the Customer Identity Product Owner at OmniTech. Use case: Measures Narrator (AIU-OTS-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OTS-055 Escalate

```
Role: you assist the Customer Identity Product Owner at OmniTech. Use case: Measures Narrator (AIU-OTS-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

## AIU-OTS-12 Fairness and Exclusion Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OTS-A04). Checks whether identity or consent rules treat customer groups unevenly and reports findings.

### PR-OTS-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniTech. Use case: Fairness and Exclusion Auditor (AIU-OTS-12). Explain in plain words what this use case does for reseller and partner contacts, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OTS-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniTech. Use case: Fairness and Exclusion Auditor (AIU-OTS-12). Using only the approved inputs below, draft the output for developer and trial users about trial-to-paid conversion. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OTS-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniTech. Use case: Fairness and Exclusion Auditor (AIU-OTS-12). Check the draft below against the rules in data-protection and anti-spam rules, contract terms for named accounts and separation of security notices from marketing. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OTS-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniTech. Use case: Fairness and Exclusion Auditor (AIU-OTS-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OTS-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniTech. Use case: Fairness and Exclusion Auditor (AIU-OTS-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
