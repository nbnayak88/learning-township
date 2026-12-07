# OmniDaily AI prompt library (CRM01)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-ODG-01 Duplicate Match Assistant (Recommend)

Owner: Customer Data Steward (ODG-R04). Proposes likely duplicate customer records with the reason for each match for a steward to accept or reject.

### PR-ODG-001 Explain

```
Role: you assist the Customer Data Steward at OmniDaily. Use case: Duplicate Match Assistant (AIU-ODG-01). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-ODG-002 Draft

```
Role: you assist the Customer Data Steward at OmniDaily. Use case: Duplicate Match Assistant (AIU-ODG-01). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-ODG-003 Check

```
Role: you assist the Customer Data Steward at OmniDaily. Use case: Duplicate Match Assistant (AIU-ODG-01). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-ODG-004 Explain a result

```
Role: you assist the Customer Data Steward at OmniDaily. Use case: Duplicate Match Assistant (AIU-ODG-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

### PR-ODG-005 Escalate

```
Role: you assist the Customer Data Steward at OmniDaily. Use case: Duplicate Match Assistant (AIU-ODG-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete a record. Reads matching fields only; every merge is approved by the steward.

Human check: Customer Data Steward reviews the output before any use.

## AIU-ODG-02 Consent Gap Finder (Recommend)

Owner: Consent and Privacy Officer (ODG-R06). Flags customer records whose consent is missing, expired or unclear for a stated purpose.

### PR-ODG-006 Explain

```
Role: you assist the Consent and Privacy Officer at OmniDaily. Use case: Consent Gap Finder (AIU-ODG-02). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-ODG-007 Draft

```
Role: you assist the Consent and Privacy Officer at OmniDaily. Use case: Consent Gap Finder (AIU-ODG-02). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-ODG-008 Check

```
Role: you assist the Consent and Privacy Officer at OmniDaily. Use case: Consent Gap Finder (AIU-ODG-02). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-ODG-009 Explain a result

```
Role: you assist the Consent and Privacy Officer at OmniDaily. Use case: Consent Gap Finder (AIU-ODG-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-ODG-010 Escalate

```
Role: you assist the Consent and Privacy Officer at OmniDaily. Use case: Consent Gap Finder (AIU-ODG-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a consent status. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

## AIU-ODG-03 Profile Completeness Monitor (Monitor)

Owner: Data Quality Analyst (ODG-R05). Tracks completeness and duplication by field and source and reports drift.

### PR-ODG-011 Explain

```
Role: you assist the Data Quality Analyst at OmniDaily. Use case: Profile Completeness Monitor (AIU-ODG-03). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-ODG-012 Draft

```
Role: you assist the Data Quality Analyst at OmniDaily. Use case: Profile Completeness Monitor (AIU-ODG-03). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-ODG-013 Check

```
Role: you assist the Data Quality Analyst at OmniDaily. Use case: Profile Completeness Monitor (AIU-ODG-03). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-ODG-014 Explain a result

```
Role: you assist the Data Quality Analyst at OmniDaily. Use case: Profile Completeness Monitor (AIU-ODG-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

### PR-ODG-015 Escalate

```
Role: you assist the Data Quality Analyst at OmniDaily. Use case: Profile Completeness Monitor (AIU-ODG-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit profile data. Read-only access; alerts go to the steward queue.

Human check: Data Quality Analyst reviews the output before any use.

## AIU-ODG-04 Sign-In Risk Summariser (Draft)

Owner: Security Operations Analyst (ODG-R10). Drafts a plain summary of suspicious sign-in patterns for an analyst to review.

### PR-ODG-016 Explain

```
Role: you assist the Security Operations Analyst at OmniDaily. Use case: Sign-In Risk Summariser (AIU-ODG-04). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-ODG-017 Draft

```
Role: you assist the Security Operations Analyst at OmniDaily. Use case: Sign-In Risk Summariser (AIU-ODG-04). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-ODG-018 Check

```
Role: you assist the Security Operations Analyst at OmniDaily. Use case: Sign-In Risk Summariser (AIU-ODG-04). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-ODG-019 Explain a result

```
Role: you assist the Security Operations Analyst at OmniDaily. Use case: Sign-In Risk Summariser (AIU-ODG-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

### PR-ODG-020 Escalate

```
Role: you assist the Security Operations Analyst at OmniDaily. Use case: Sign-In Risk Summariser (AIU-ODG-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: block or unblock an account. Uses masked identifiers; the analyst decides.

Human check: Security Operations Analyst reviews the output before any use.

## AIU-ODG-05 Data-Subject Request Triage Assistant (Recommend)

Owner: Consent and Privacy Officer (ODG-R06). Classifies an incoming request and lists the systems to check, with the deadline.

### PR-ODG-021 Explain

```
Role: you assist the Consent and Privacy Officer at OmniDaily. Use case: Data-Subject Request Triage Assistant (AIU-ODG-05). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-ODG-022 Draft

```
Role: you assist the Consent and Privacy Officer at OmniDaily. Use case: Data-Subject Request Triage Assistant (AIU-ODG-05). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-ODG-023 Check

```
Role: you assist the Consent and Privacy Officer at OmniDaily. Use case: Data-Subject Request Triage Assistant (AIU-ODG-05). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-ODG-024 Explain a result

```
Role: you assist the Consent and Privacy Officer at OmniDaily. Use case: Data-Subject Request Triage Assistant (AIU-ODG-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-ODG-025 Escalate

```
Role: you assist the Consent and Privacy Officer at OmniDaily. Use case: Data-Subject Request Triage Assistant (AIU-ODG-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close a request or delete data. Works on request text only; a person completes each step.

Human check: Consent and Privacy Officer reviews the output before any use.

## AIU-ODG-06 Source Mapping Drafter (Draft)

Owner: Integration Lead for Customer Data (ODG-R07). Drafts field mappings between a source system and the customer record for review.

### PR-ODG-026 Explain

```
Role: you assist the Integration Lead for Customer Data at OmniDaily. Use case: Source Mapping Drafter (AIU-ODG-06). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-ODG-027 Draft

```
Role: you assist the Integration Lead for Customer Data at OmniDaily. Use case: Source Mapping Drafter (AIU-ODG-06). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-ODG-028 Check

```
Role: you assist the Integration Lead for Customer Data at OmniDaily. Use case: Source Mapping Drafter (AIU-ODG-06). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-ODG-029 Explain a result

```
Role: you assist the Integration Lead for Customer Data at OmniDaily. Use case: Source Mapping Drafter (AIU-ODG-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

### PR-ODG-030 Escalate

```
Role: you assist the Integration Lead for Customer Data at OmniDaily. Use case: Source Mapping Drafter (AIU-ODG-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: deploy a mapping. Uses schema and sample structure only, never live customer values.

Human check: Integration Lead for Customer Data reviews the output before any use.

## AIU-ODG-07 Preference Centre Copy Assistant (Draft)

Owner: Preference Centre Product Owner (ODG-R08). Drafts clear wording for choices and confirmations in the customer's language.

### PR-ODG-031 Explain

```
Role: you assist the Preference Centre Product Owner at OmniDaily. Use case: Preference Centre Copy Assistant (AIU-ODG-07). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-ODG-032 Draft

```
Role: you assist the Preference Centre Product Owner at OmniDaily. Use case: Preference Centre Copy Assistant (AIU-ODG-07). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-ODG-033 Check

```
Role: you assist the Preference Centre Product Owner at OmniDaily. Use case: Preference Centre Copy Assistant (AIU-ODG-07). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-ODG-034 Explain a result

```
Role: you assist the Preference Centre Product Owner at OmniDaily. Use case: Preference Centre Copy Assistant (AIU-ODG-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

### PR-ODG-035 Escalate

```
Role: you assist the Preference Centre Product Owner at OmniDaily. Use case: Preference Centre Copy Assistant (AIU-ODG-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish text. Locked legal wording stays unchanged; a reviewer approves.

Human check: Preference Centre Product Owner reviews the output before any use.

## AIU-ODG-08 Data-Sharing Register Assistant (Recommend)

Owner: Data Sharing and Partnerships Lead (ODG-R09). Checks a proposed share against recorded purposes and consent and lists the gaps.

### PR-ODG-036 Explain

```
Role: you assist the Data Sharing and Partnerships Lead at OmniDaily. Use case: Data-Sharing Register Assistant (AIU-ODG-08). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-ODG-037 Draft

```
Role: you assist the Data Sharing and Partnerships Lead at OmniDaily. Use case: Data-Sharing Register Assistant (AIU-ODG-08). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-ODG-038 Check

```
Role: you assist the Data Sharing and Partnerships Lead at OmniDaily. Use case: Data-Sharing Register Assistant (AIU-ODG-08). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-ODG-039 Explain a result

```
Role: you assist the Data Sharing and Partnerships Lead at OmniDaily. Use case: Data-Sharing Register Assistant (AIU-ODG-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

### PR-ODG-040 Escalate

```
Role: you assist the Data Sharing and Partnerships Lead at OmniDaily. Use case: Data-Sharing Register Assistant (AIU-ODG-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve or start a share. Reads the register and consent summary only.

Human check: Data Sharing and Partnerships Lead reviews the output before any use.

## AIU-ODG-09 Merge Risk Reviewer (Monitor)

Owner: AI Data Quality Steward (ODG-A02). Watches merges for patterns that suggest wrong matches and raises them.

### PR-ODG-041 Explain

```
Role: you assist the AI Data Quality Steward at OmniDaily. Use case: Merge Risk Reviewer (AIU-ODG-09). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-ODG-042 Draft

```
Role: you assist the AI Data Quality Steward at OmniDaily. Use case: Merge Risk Reviewer (AIU-ODG-09). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-ODG-043 Check

```
Role: you assist the AI Data Quality Steward at OmniDaily. Use case: Merge Risk Reviewer (AIU-ODG-09). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-ODG-044 Explain a result

```
Role: you assist the AI Data Quality Steward at OmniDaily. Use case: Merge Risk Reviewer (AIU-ODG-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-ODG-045 Escalate

```
Role: you assist the AI Data Quality Steward at OmniDaily. Use case: Merge Risk Reviewer (AIU-ODG-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: reverse a merge. Alerts only; a steward decides.

Human check: AI Data Quality Steward reviews the output before any use.

## AIU-ODG-10 Access Review Preparer (Draft)

Owner: Identity and Access Lead (ODG-R02). Prepares the quarterly list of who can reach customer data and flags unusual access.

### PR-ODG-046 Explain

```
Role: you assist the Identity and Access Lead at OmniDaily. Use case: Access Review Preparer (AIU-ODG-10). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-ODG-047 Draft

```
Role: you assist the Identity and Access Lead at OmniDaily. Use case: Access Review Preparer (AIU-ODG-10). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-ODG-048 Check

```
Role: you assist the Identity and Access Lead at OmniDaily. Use case: Access Review Preparer (AIU-ODG-10). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-ODG-049 Explain a result

```
Role: you assist the Identity and Access Lead at OmniDaily. Use case: Access Review Preparer (AIU-ODG-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

### PR-ODG-050 Escalate

```
Role: you assist the Identity and Access Lead at OmniDaily. Use case: Access Review Preparer (AIU-ODG-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: remove or grant access. Uses role and group data only; the access owner decides.

Human check: Identity and Access Lead reviews the output before any use.

## AIU-ODG-11 Measures Narrator (Draft)

Owner: Customer Identity Product Owner (ODG-R01). Drafts a short reading of sign-up, consent and quality measures, labelling scenario and measured figures.

### PR-ODG-051 Explain

```
Role: you assist the Customer Identity Product Owner at OmniDaily. Use case: Measures Narrator (AIU-ODG-11). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-ODG-052 Draft

```
Role: you assist the Customer Identity Product Owner at OmniDaily. Use case: Measures Narrator (AIU-ODG-11). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-ODG-053 Check

```
Role: you assist the Customer Identity Product Owner at OmniDaily. Use case: Measures Narrator (AIU-ODG-11). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-ODG-054 Explain a result

```
Role: you assist the Customer Identity Product Owner at OmniDaily. Use case: Measures Narrator (AIU-ODG-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

### PR-ODG-055 Escalate

```
Role: you assist the Customer Identity Product Owner at OmniDaily. Use case: Measures Narrator (AIU-ODG-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Uses supplied figures only; a person checks before use.

Human check: Customer Identity Product Owner reviews the output before any use.

## AIU-ODG-12 Fairness and Exclusion Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (ODG-A04). Checks whether identity or consent rules treat customer groups unevenly and reports findings.

### PR-ODG-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Fairness and Exclusion Auditor (AIU-ODG-12). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Fairness and Exclusion Auditor (AIU-ODG-12). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Fairness and Exclusion Auditor (AIU-ODG-12). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Fairness and Exclusion Auditor (AIU-ODG-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Fairness and Exclusion Auditor (AIU-ODG-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
