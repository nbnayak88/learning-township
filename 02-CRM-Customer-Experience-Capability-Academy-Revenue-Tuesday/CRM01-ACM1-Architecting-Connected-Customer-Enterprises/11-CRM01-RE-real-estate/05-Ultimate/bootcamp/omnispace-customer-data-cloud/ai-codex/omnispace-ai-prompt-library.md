# OmniSpace AI prompt library (CRM01)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OSP-01 Duplicate Match Assistant (Recommend)

Owner: Customer Data Steward (OSP-R04). Proposes likely duplicate customer records with the reason for each match for a steward to accept or reject.

### PR-OSP-001 Explain

```
Role: you assist the Customer Data Steward at OmniSpace. Use case: Duplicate Match Assistant (AIU-OSP-01). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OSP-002 Draft

```
Role: you assist the Customer Data Steward at OmniSpace. Use case: Duplicate Match Assistant (AIU-OSP-01). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OSP-003 Check

```
Role: you assist the Customer Data Steward at OmniSpace. Use case: Duplicate Match Assistant (AIU-OSP-01). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OSP-004 Explain a result

```
Role: you assist the Customer Data Steward at OmniSpace. Use case: Duplicate Match Assistant (AIU-OSP-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-OSP-005 Escalate

```
Role: you assist the Customer Data Steward at OmniSpace. Use case: Duplicate Match Assistant (AIU-OSP-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

## AIU-OSP-02 Consent Gap Finder (Recommend)

Owner: Consent and Privacy Officer (OSP-R06). Flags customer records whose consent is missing, expired or unclear for a stated purpose.

### PR-OSP-006 Explain

```
Role: you assist the Consent and Privacy Officer at OmniSpace. Use case: Consent Gap Finder (AIU-OSP-02). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OSP-007 Draft

```
Role: you assist the Consent and Privacy Officer at OmniSpace. Use case: Consent Gap Finder (AIU-OSP-02). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OSP-008 Check

```
Role: you assist the Consent and Privacy Officer at OmniSpace. Use case: Consent Gap Finder (AIU-OSP-02). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OSP-009 Explain a result

```
Role: you assist the Consent and Privacy Officer at OmniSpace. Use case: Consent Gap Finder (AIU-OSP-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OSP-010 Escalate

```
Role: you assist the Consent and Privacy Officer at OmniSpace. Use case: Consent Gap Finder (AIU-OSP-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

## AIU-OSP-03 Profile Completeness Monitor (Monitor)

Owner: Data Quality Analyst (OSP-R05). Tracks completeness and duplication by field and source and reports drift.

### PR-OSP-011 Explain

```
Role: you assist the Data Quality Analyst at OmniSpace. Use case: Profile Completeness Monitor (AIU-OSP-03). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OSP-012 Draft

```
Role: you assist the Data Quality Analyst at OmniSpace. Use case: Profile Completeness Monitor (AIU-OSP-03). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OSP-013 Check

```
Role: you assist the Data Quality Analyst at OmniSpace. Use case: Profile Completeness Monitor (AIU-OSP-03). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OSP-014 Explain a result

```
Role: you assist the Data Quality Analyst at OmniSpace. Use case: Profile Completeness Monitor (AIU-OSP-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-OSP-015 Escalate

```
Role: you assist the Data Quality Analyst at OmniSpace. Use case: Profile Completeness Monitor (AIU-OSP-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

## AIU-OSP-04 Sign-In Risk Summariser (Draft)

Owner: Security Operations Analyst (OSP-R10). Drafts a plain summary of suspicious sign-in patterns for an analyst to review.

### PR-OSP-016 Explain

```
Role: you assist the Security Operations Analyst at OmniSpace. Use case: Sign-In Risk Summariser (AIU-OSP-04). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OSP-017 Draft

```
Role: you assist the Security Operations Analyst at OmniSpace. Use case: Sign-In Risk Summariser (AIU-OSP-04). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OSP-018 Check

```
Role: you assist the Security Operations Analyst at OmniSpace. Use case: Sign-In Risk Summariser (AIU-OSP-04). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OSP-019 Explain a result

```
Role: you assist the Security Operations Analyst at OmniSpace. Use case: Sign-In Risk Summariser (AIU-OSP-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-OSP-020 Escalate

```
Role: you assist the Security Operations Analyst at OmniSpace. Use case: Sign-In Risk Summariser (AIU-OSP-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

## AIU-OSP-05 Data-Subject Request Triage Assistant (Recommend)

Owner: Consent and Privacy Officer (OSP-R06). Classifies an incoming request and lists the systems to check, with the deadline.

### PR-OSP-021 Explain

```
Role: you assist the Consent and Privacy Officer at OmniSpace. Use case: Data-Subject Request Triage Assistant (AIU-OSP-05). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OSP-022 Draft

```
Role: you assist the Consent and Privacy Officer at OmniSpace. Use case: Data-Subject Request Triage Assistant (AIU-OSP-05). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OSP-023 Check

```
Role: you assist the Consent and Privacy Officer at OmniSpace. Use case: Data-Subject Request Triage Assistant (AIU-OSP-05). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OSP-024 Explain a result

```
Role: you assist the Consent and Privacy Officer at OmniSpace. Use case: Data-Subject Request Triage Assistant (AIU-OSP-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OSP-025 Escalate

```
Role: you assist the Consent and Privacy Officer at OmniSpace. Use case: Data-Subject Request Triage Assistant (AIU-OSP-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

## AIU-OSP-06 Source Mapping Drafter (Draft)

Owner: Integration Lead for Customer Data (OSP-R07). Drafts field mappings between a source system and the customer record for review.

### PR-OSP-026 Explain

```
Role: you assist the Integration Lead for Customer Data at OmniSpace. Use case: Source Mapping Drafter (AIU-OSP-06). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OSP-027 Draft

```
Role: you assist the Integration Lead for Customer Data at OmniSpace. Use case: Source Mapping Drafter (AIU-OSP-06). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OSP-028 Check

```
Role: you assist the Integration Lead for Customer Data at OmniSpace. Use case: Source Mapping Drafter (AIU-OSP-06). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OSP-029 Explain a result

```
Role: you assist the Integration Lead for Customer Data at OmniSpace. Use case: Source Mapping Drafter (AIU-OSP-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-OSP-030 Escalate

```
Role: you assist the Integration Lead for Customer Data at OmniSpace. Use case: Source Mapping Drafter (AIU-OSP-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

## AIU-OSP-07 Preference Centre Copy Assistant (Draft)

Owner: Preference Centre Product Owner (OSP-R08). Drafts clear wording for choices and confirmations in the customer's language.

### PR-OSP-031 Explain

```
Role: you assist the Preference Centre Product Owner at OmniSpace. Use case: Preference Centre Copy Assistant (AIU-OSP-07). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OSP-032 Draft

```
Role: you assist the Preference Centre Product Owner at OmniSpace. Use case: Preference Centre Copy Assistant (AIU-OSP-07). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OSP-033 Check

```
Role: you assist the Preference Centre Product Owner at OmniSpace. Use case: Preference Centre Copy Assistant (AIU-OSP-07). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OSP-034 Explain a result

```
Role: you assist the Preference Centre Product Owner at OmniSpace. Use case: Preference Centre Copy Assistant (AIU-OSP-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-OSP-035 Escalate

```
Role: you assist the Preference Centre Product Owner at OmniSpace. Use case: Preference Centre Copy Assistant (AIU-OSP-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

## AIU-OSP-08 Data-Sharing Register Assistant (Recommend)

Owner: Data Sharing and Partnerships Lead (OSP-R09). Checks a proposed share against recorded purposes and consent and lists the gaps.

### PR-OSP-036 Explain

```
Role: you assist the Data Sharing and Partnerships Lead at OmniSpace. Use case: Data-Sharing Register Assistant (AIU-OSP-08). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OSP-037 Draft

```
Role: you assist the Data Sharing and Partnerships Lead at OmniSpace. Use case: Data-Sharing Register Assistant (AIU-OSP-08). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OSP-038 Check

```
Role: you assist the Data Sharing and Partnerships Lead at OmniSpace. Use case: Data-Sharing Register Assistant (AIU-OSP-08). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OSP-039 Explain a result

```
Role: you assist the Data Sharing and Partnerships Lead at OmniSpace. Use case: Data-Sharing Register Assistant (AIU-OSP-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-OSP-040 Escalate

```
Role: you assist the Data Sharing and Partnerships Lead at OmniSpace. Use case: Data-Sharing Register Assistant (AIU-OSP-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

## AIU-OSP-09 Merge Risk Reviewer (Monitor)

Owner: AI Data Quality Steward (OSP-A02). Watches merges for patterns that suggest wrong matches and raises them.

### PR-OSP-041 Explain

```
Role: you assist the AI Data Quality Steward at OmniSpace. Use case: Merge Risk Reviewer (AIU-OSP-09). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OSP-042 Draft

```
Role: you assist the AI Data Quality Steward at OmniSpace. Use case: Merge Risk Reviewer (AIU-OSP-09). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OSP-043 Check

```
Role: you assist the AI Data Quality Steward at OmniSpace. Use case: Merge Risk Reviewer (AIU-OSP-09). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OSP-044 Explain a result

```
Role: you assist the AI Data Quality Steward at OmniSpace. Use case: Merge Risk Reviewer (AIU-OSP-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OSP-045 Escalate

```
Role: you assist the AI Data Quality Steward at OmniSpace. Use case: Merge Risk Reviewer (AIU-OSP-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

## AIU-OSP-10 Access Review Preparer (Draft)

Owner: Identity and Access Lead (OSP-R02). Prepares the quarterly list of who can reach customer data and flags unusual access.

### PR-OSP-046 Explain

```
Role: you assist the Identity and Access Lead at OmniSpace. Use case: Access Review Preparer (AIU-OSP-10). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OSP-047 Draft

```
Role: you assist the Identity and Access Lead at OmniSpace. Use case: Access Review Preparer (AIU-OSP-10). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OSP-048 Check

```
Role: you assist the Identity and Access Lead at OmniSpace. Use case: Access Review Preparer (AIU-OSP-10). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OSP-049 Explain a result

```
Role: you assist the Identity and Access Lead at OmniSpace. Use case: Access Review Preparer (AIU-OSP-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-OSP-050 Escalate

```
Role: you assist the Identity and Access Lead at OmniSpace. Use case: Access Review Preparer (AIU-OSP-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

## AIU-OSP-11 Measures Narrator (Draft)

Owner: Customer Identity Product Owner (OSP-R01). Drafts a short reading of sign-up, consent and quality measures, labelling scenario and measured figures.

### PR-OSP-051 Explain

```
Role: you assist the Customer Identity Product Owner at OmniSpace. Use case: Measures Narrator (AIU-OSP-11). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OSP-052 Draft

```
Role: you assist the Customer Identity Product Owner at OmniSpace. Use case: Measures Narrator (AIU-OSP-11). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OSP-053 Check

```
Role: you assist the Customer Identity Product Owner at OmniSpace. Use case: Measures Narrator (AIU-OSP-11). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OSP-054 Explain a result

```
Role: you assist the Customer Identity Product Owner at OmniSpace. Use case: Measures Narrator (AIU-OSP-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-OSP-055 Escalate

```
Role: you assist the Customer Identity Product Owner at OmniSpace. Use case: Measures Narrator (AIU-OSP-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

## AIU-OSP-12 Fairness and Exclusion Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OSP-A04). Checks whether identity or consent rules treat customer groups unevenly and reports findings.

### PR-OSP-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Fairness and Exclusion Auditor (AIU-OSP-12). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Fairness and Exclusion Auditor (AIU-OSP-12). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Fairness and Exclusion Auditor (AIU-OSP-12). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Fairness and Exclusion Auditor (AIU-OSP-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Fairness and Exclusion Auditor (AIU-OSP-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
