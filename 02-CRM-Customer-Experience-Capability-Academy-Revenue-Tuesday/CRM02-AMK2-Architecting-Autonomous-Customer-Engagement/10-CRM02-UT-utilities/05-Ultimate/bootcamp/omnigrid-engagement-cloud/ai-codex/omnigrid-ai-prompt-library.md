# OmniGrid AI prompt library (CRM02)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OGU-01 Audience Suggestion Assistant (Recommend)

Owner: Audience and Segmentation Analyst (OGU-R04). suggests possible segments from approved attributes for an analyst to accept or reject.

### PR-OGU-001 Explain

```
Role: you assist the Audience and Segmentation Analyst at OmniGrid. Use case: Audience Suggestion Assistant (AIU-OGU-01). Explain in plain words what this use case does for commercial and municipal accounts, and list what it must never do.
```

Guardrail: Never: create, change or send to any segment. Uses only fields with a recorded purpose; shows the reason for each suggestion.

Human check: Audience and Segmentation Analyst reviews the output before any use.

### PR-OGU-002 Draft

```
Role: you assist the Audience and Segmentation Analyst at OmniGrid. Use case: Audience Suggestion Assistant (AIU-OGU-01). Using only the approved inputs below, draft the output for rooftop-solar and EV prosumers about energy-efficiency and solar programmes. Mark anything you are unsure of.
```

Guardrail: Never: create, change or send to any segment. Uses only fields with a recorded purpose; shows the reason for each suggestion.

Human check: Audience and Segmentation Analyst reviews the output before any use.

### PR-OGU-003 Check

```
Role: you assist the Audience and Segmentation Analyst at OmniGrid. Use case: Audience Suggestion Assistant (AIU-OGU-01). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: create, change or send to any segment. Uses only fields with a recorded purpose; shows the reason for each suggestion.

Human check: Audience and Segmentation Analyst reviews the output before any use.

### PR-OGU-004 Explain a result

```
Role: you assist the Audience and Segmentation Analyst at OmniGrid. Use case: Audience Suggestion Assistant (AIU-OGU-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: create, change or send to any segment. Uses only fields with a recorded purpose; shows the reason for each suggestion.

Human check: Audience and Segmentation Analyst reviews the output before any use.

### PR-OGU-005 Escalate

```
Role: you assist the Audience and Segmentation Analyst at OmniGrid. Use case: Audience Suggestion Assistant (AIU-OGU-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create, change or send to any segment. Uses only fields with a recorded purpose; shows the reason for each suggestion.

Human check: Audience and Segmentation Analyst reviews the output before any use.

## AIU-OGU-02 Consent Check Assistant (Recommend)

Owner: Consent and Privacy Officer (OGU-R09). Flags contacts in a planned audience whose consent is missing, expired or unclear.

### PR-OGU-006 Explain

```
Role: you assist the Consent and Privacy Officer at OmniGrid. Use case: Consent Check Assistant (AIU-OGU-02). Explain in plain words what this use case does for residential electricity and water customers, and list what it must never do.
```

Guardrail: Never: override a consent status or remove a suppression. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OGU-007 Draft

```
Role: you assist the Consent and Privacy Officer at OmniGrid. Use case: Consent Check Assistant (AIU-OGU-02). Using only the approved inputs below, draft the output for commercial and municipal accounts about payment-plan and assistance programmes. Mark anything you are unsure of.
```

Guardrail: Never: override a consent status or remove a suppression. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OGU-008 Check

```
Role: you assist the Consent and Privacy Officer at OmniGrid. Use case: Consent Check Assistant (AIU-OGU-02). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: override a consent status or remove a suppression. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OGU-009 Explain a result

```
Role: you assist the Consent and Privacy Officer at OmniGrid. Use case: Consent Check Assistant (AIU-OGU-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: override a consent status or remove a suppression. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OGU-010 Escalate

```
Role: you assist the Consent and Privacy Officer at OmniGrid. Use case: Consent Check Assistant (AIU-OGU-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: override a consent status or remove a suppression. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

## AIU-OGU-03 Journey Design Assistant (Draft)

Owner: CRM and Lifecycle Marketing Specialist (OGU-R03). Drafts a journey outline with entry, wait, exit and fallback rules for a specialist to edit.

### PR-OGU-011 Explain

```
Role: you assist the CRM and Lifecycle Marketing Specialist at OmniGrid. Use case: Journey Design Assistant (AIU-OGU-03). Explain in plain words what this use case does for rooftop-solar and EV prosumers, and list what it must never do.
```

Guardrail: Never: publish or activate a journey. A named specialist approves every journey before build.

Human check: CRM and Lifecycle Marketing Specialist reviews the output before any use.

### PR-OGU-012 Draft

```
Role: you assist the CRM and Lifecycle Marketing Specialist at OmniGrid. Use case: Journey Design Assistant (AIU-OGU-03). Using only the approved inputs below, draft the output for residential electricity and water customers about demand-response programme enrolment. Mark anything you are unsure of.
```

Guardrail: Never: publish or activate a journey. A named specialist approves every journey before build.

Human check: CRM and Lifecycle Marketing Specialist reviews the output before any use.

### PR-OGU-013 Check

```
Role: you assist the CRM and Lifecycle Marketing Specialist at OmniGrid. Use case: Journey Design Assistant (AIU-OGU-03). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: publish or activate a journey. A named specialist approves every journey before build.

Human check: CRM and Lifecycle Marketing Specialist reviews the output before any use.

### PR-OGU-014 Explain a result

```
Role: you assist the CRM and Lifecycle Marketing Specialist at OmniGrid. Use case: Journey Design Assistant (AIU-OGU-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or activate a journey. A named specialist approves every journey before build.

Human check: CRM and Lifecycle Marketing Specialist reviews the output before any use.

### PR-OGU-015 Escalate

```
Role: you assist the CRM and Lifecycle Marketing Specialist at OmniGrid. Use case: Journey Design Assistant (AIU-OGU-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or activate a journey. A named specialist approves every journey before build.

Human check: CRM and Lifecycle Marketing Specialist reviews the output before any use.

## AIU-OGU-04 Content Draft Assistant (Draft)

Owner: Content and Creative Lead (OGU-R05). Drafts message copy from approved content blocks and tone rules.

### PR-OGU-016 Explain

```
Role: you assist the Content and Creative Lead at OmniGrid. Use case: Content Draft Assistant (AIU-OGU-04). Explain in plain words what this use case does for commercial and municipal accounts, and list what it must never do.
```

Guardrail: Never: send content or change approved legal wording. Required wording is locked; the content lead approves every draft.

Human check: Content and Creative Lead reviews the output before any use.

### PR-OGU-017 Draft

```
Role: you assist the Content and Creative Lead at OmniGrid. Use case: Content Draft Assistant (AIU-OGU-04). Using only the approved inputs below, draft the output for rooftop-solar and EV prosumers about energy-efficiency and solar programmes. Mark anything you are unsure of.
```

Guardrail: Never: send content or change approved legal wording. Required wording is locked; the content lead approves every draft.

Human check: Content and Creative Lead reviews the output before any use.

### PR-OGU-018 Check

```
Role: you assist the Content and Creative Lead at OmniGrid. Use case: Content Draft Assistant (AIU-OGU-04). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: send content or change approved legal wording. Required wording is locked; the content lead approves every draft.

Human check: Content and Creative Lead reviews the output before any use.

### PR-OGU-019 Explain a result

```
Role: you assist the Content and Creative Lead at OmniGrid. Use case: Content Draft Assistant (AIU-OGU-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send content or change approved legal wording. Required wording is locked; the content lead approves every draft.

Human check: Content and Creative Lead reviews the output before any use.

### PR-OGU-020 Escalate

```
Role: you assist the Content and Creative Lead at OmniGrid. Use case: Content Draft Assistant (AIU-OGU-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send content or change approved legal wording. Required wording is locked; the content lead approves every draft.

Human check: Content and Creative Lead reviews the output before any use.

## AIU-OGU-05 Localisation Assistant (Draft)

Owner: Content and Creative Lead (OGU-R05). Drafts translations of approved content for a named language reviewer.

### PR-OGU-021 Explain

```
Role: you assist the Content and Creative Lead at OmniGrid. Use case: Localisation Assistant (AIU-OGU-05). Explain in plain words what this use case does for residential electricity and water customers, and list what it must never do.
```

Guardrail: Never: release a translation without review. A named reviewer per language signs off; changes are recorded.

Human check: Content and Creative Lead reviews the output before any use.

### PR-OGU-022 Draft

```
Role: you assist the Content and Creative Lead at OmniGrid. Use case: Localisation Assistant (AIU-OGU-05). Using only the approved inputs below, draft the output for commercial and municipal accounts about payment-plan and assistance programmes. Mark anything you are unsure of.
```

Guardrail: Never: release a translation without review. A named reviewer per language signs off; changes are recorded.

Human check: Content and Creative Lead reviews the output before any use.

### PR-OGU-023 Check

```
Role: you assist the Content and Creative Lead at OmniGrid. Use case: Localisation Assistant (AIU-OGU-05). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: release a translation without review. A named reviewer per language signs off; changes are recorded.

Human check: Content and Creative Lead reviews the output before any use.

### PR-OGU-024 Explain a result

```
Role: you assist the Content and Creative Lead at OmniGrid. Use case: Localisation Assistant (AIU-OGU-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release a translation without review. A named reviewer per language signs off; changes are recorded.

Human check: Content and Creative Lead reviews the output before any use.

### PR-OGU-025 Escalate

```
Role: you assist the Content and Creative Lead at OmniGrid. Use case: Localisation Assistant (AIU-OGU-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a translation without review. A named reviewer per language signs off; changes are recorded.

Human check: Content and Creative Lead reviews the output before any use.

## AIU-OGU-06 Send-Time and Channel Optimiser (Act with approval)

Owner: AI Send-Time and Channel Optimisation Owner (OGU-A04). Proposes send times and channels for contacts who agreed to those channels.

### PR-OGU-026 Explain

```
Role: you assist the AI Send-Time and Channel Optimisation Owner at OmniGrid. Use case: Send-Time and Channel Optimiser (AIU-OGU-06). Explain in plain words what this use case does for rooftop-solar and EV prosumers, and list what it must never do.
```

Guardrail: Never: use a channel the contact has not agreed to. Frequency cap applies; results are compared with a fixed-time control.

Human check: AI Send-Time and Channel Optimisation Owner reviews the output before any use.

### PR-OGU-027 Draft

```
Role: you assist the AI Send-Time and Channel Optimisation Owner at OmniGrid. Use case: Send-Time and Channel Optimiser (AIU-OGU-06). Using only the approved inputs below, draft the output for residential electricity and water customers about demand-response programme enrolment. Mark anything you are unsure of.
```

Guardrail: Never: use a channel the contact has not agreed to. Frequency cap applies; results are compared with a fixed-time control.

Human check: AI Send-Time and Channel Optimisation Owner reviews the output before any use.

### PR-OGU-028 Check

```
Role: you assist the AI Send-Time and Channel Optimisation Owner at OmniGrid. Use case: Send-Time and Channel Optimiser (AIU-OGU-06). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: use a channel the contact has not agreed to. Frequency cap applies; results are compared with a fixed-time control.

Human check: AI Send-Time and Channel Optimisation Owner reviews the output before any use.

### PR-OGU-029 Explain a result

```
Role: you assist the AI Send-Time and Channel Optimisation Owner at OmniGrid. Use case: Send-Time and Channel Optimiser (AIU-OGU-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: use a channel the contact has not agreed to. Frequency cap applies; results are compared with a fixed-time control.

Human check: AI Send-Time and Channel Optimisation Owner reviews the output before any use.

### PR-OGU-030 Escalate

```
Role: you assist the AI Send-Time and Channel Optimisation Owner at OmniGrid. Use case: Send-Time and Channel Optimiser (AIU-OGU-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: use a channel the contact has not agreed to. Frequency cap applies; results are compared with a fixed-time control.

Human check: AI Send-Time and Channel Optimisation Owner reviews the output before any use.

## AIU-OGU-07 Next-Best-Action Recommender (Recommend)

Owner: AI Audience and Next-Best-Action Steward (OGU-A02). Suggests an approved action or offer to a marketer with the reason shown.

### PR-OGU-031 Explain

```
Role: you assist the AI Audience and Next-Best-Action Steward at OmniGrid. Use case: Next-Best-Action Recommender (AIU-OGU-07). Explain in plain words what this use case does for commercial and municipal accounts, and list what it must never do.
```

Guardrail: Never: present an offer the contact is not eligible for. Eligibility rules are checked first; the steward reviews the rules each quarter.

Human check: AI Audience and Next-Best-Action Steward reviews the output before any use.

### PR-OGU-032 Draft

```
Role: you assist the AI Audience and Next-Best-Action Steward at OmniGrid. Use case: Next-Best-Action Recommender (AIU-OGU-07). Using only the approved inputs below, draft the output for rooftop-solar and EV prosumers about energy-efficiency and solar programmes. Mark anything you are unsure of.
```

Guardrail: Never: present an offer the contact is not eligible for. Eligibility rules are checked first; the steward reviews the rules each quarter.

Human check: AI Audience and Next-Best-Action Steward reviews the output before any use.

### PR-OGU-033 Check

```
Role: you assist the AI Audience and Next-Best-Action Steward at OmniGrid. Use case: Next-Best-Action Recommender (AIU-OGU-07). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: present an offer the contact is not eligible for. Eligibility rules are checked first; the steward reviews the rules each quarter.

Human check: AI Audience and Next-Best-Action Steward reviews the output before any use.

### PR-OGU-034 Explain a result

```
Role: you assist the AI Audience and Next-Best-Action Steward at OmniGrid. Use case: Next-Best-Action Recommender (AIU-OGU-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: present an offer the contact is not eligible for. Eligibility rules are checked first; the steward reviews the rules each quarter.

Human check: AI Audience and Next-Best-Action Steward reviews the output before any use.

### PR-OGU-035 Escalate

```
Role: you assist the AI Audience and Next-Best-Action Steward at OmniGrid. Use case: Next-Best-Action Recommender (AIU-OGU-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: present an offer the contact is not eligible for. Eligibility rules are checked first; the steward reviews the rules each quarter.

Human check: AI Audience and Next-Best-Action Steward reviews the output before any use.

## AIU-OGU-08 Reply Triage Assistant (Recommend)

Owner: Customer Service Liaison (OGU-R12). Sorts replies and enquiries by topic and urgency and suggests an owner.

### PR-OGU-036 Explain

```
Role: you assist the Customer Service Liaison at OmniGrid. Use case: Reply Triage Assistant (AIU-OGU-08). Explain in plain words what this use case does for residential electricity and water customers, and list what it must never do.
```

Guardrail: Never: answer a customer or close a case. A person owns every reply; complaints are never auto-closed.

Human check: Customer Service Liaison reviews the output before any use.

### PR-OGU-037 Draft

```
Role: you assist the Customer Service Liaison at OmniGrid. Use case: Reply Triage Assistant (AIU-OGU-08). Using only the approved inputs below, draft the output for commercial and municipal accounts about payment-plan and assistance programmes. Mark anything you are unsure of.
```

Guardrail: Never: answer a customer or close a case. A person owns every reply; complaints are never auto-closed.

Human check: Customer Service Liaison reviews the output before any use.

### PR-OGU-038 Check

```
Role: you assist the Customer Service Liaison at OmniGrid. Use case: Reply Triage Assistant (AIU-OGU-08). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: answer a customer or close a case. A person owns every reply; complaints are never auto-closed.

Human check: Customer Service Liaison reviews the output before any use.

### PR-OGU-039 Explain a result

```
Role: you assist the Customer Service Liaison at OmniGrid. Use case: Reply Triage Assistant (AIU-OGU-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: answer a customer or close a case. A person owns every reply; complaints are never auto-closed.

Human check: Customer Service Liaison reviews the output before any use.

### PR-OGU-040 Escalate

```
Role: you assist the Customer Service Liaison at OmniGrid. Use case: Reply Triage Assistant (AIU-OGU-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: answer a customer or close a case. A person owns every reply; complaints are never auto-closed.

Human check: Customer Service Liaison reviews the output before any use.

## AIU-OGU-09 List Health Monitor (Monitor)

Owner: Channel Owner for Email, SMS and Messaging (OGU-R06). Watches bounce, complaint and opt-out signals and raises an alert against a threshold.

### PR-OGU-041 Explain

```
Role: you assist the Channel Owner for Email, SMS and Messaging at OmniGrid. Use case: List Health Monitor (AIU-OGU-09). Explain in plain words what this use case does for rooftop-solar and EV prosumers, and list what it must never do.
```

Guardrail: Never: delete contacts or change suppression lists. Alerts only; a channel owner decides the clean-up.

Human check: Channel Owner for Email, SMS and Messaging reviews the output before any use.

### PR-OGU-042 Draft

```
Role: you assist the Channel Owner for Email, SMS and Messaging at OmniGrid. Use case: List Health Monitor (AIU-OGU-09). Using only the approved inputs below, draft the output for residential electricity and water customers about demand-response programme enrolment. Mark anything you are unsure of.
```

Guardrail: Never: delete contacts or change suppression lists. Alerts only; a channel owner decides the clean-up.

Human check: Channel Owner for Email, SMS and Messaging reviews the output before any use.

### PR-OGU-043 Check

```
Role: you assist the Channel Owner for Email, SMS and Messaging at OmniGrid. Use case: List Health Monitor (AIU-OGU-09). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: delete contacts or change suppression lists. Alerts only; a channel owner decides the clean-up.

Human check: Channel Owner for Email, SMS and Messaging reviews the output before any use.

### PR-OGU-044 Explain a result

```
Role: you assist the Channel Owner for Email, SMS and Messaging at OmniGrid. Use case: List Health Monitor (AIU-OGU-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: delete contacts or change suppression lists. Alerts only; a channel owner decides the clean-up.

Human check: Channel Owner for Email, SMS and Messaging reviews the output before any use.

### PR-OGU-045 Escalate

```
Role: you assist the Channel Owner for Email, SMS and Messaging at OmniGrid. Use case: List Health Monitor (AIU-OGU-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: delete contacts or change suppression lists. Alerts only; a channel owner decides the clean-up.

Human check: Channel Owner for Email, SMS and Messaging reviews the output before any use.

## AIU-OGU-10 Campaign Reporting Narrator (Draft)

Owner: Marketing Manager (OGU-R01). Drafts a short written summary of campaign results, labelled scenario or measured.

### PR-OGU-046 Explain

```
Role: you assist the Marketing Manager at OmniGrid. Use case: Campaign Reporting Narrator (AIU-OGU-10). Explain in plain words what this use case does for commercial and municipal accounts, and list what it must never do.
```

Guardrail: Never: publish figures without review. Every figure names its source; the manager reviews before sharing.

Human check: Marketing Manager reviews the output before any use.

### PR-OGU-047 Draft

```
Role: you assist the Marketing Manager at OmniGrid. Use case: Campaign Reporting Narrator (AIU-OGU-10). Using only the approved inputs below, draft the output for rooftop-solar and EV prosumers about energy-efficiency and solar programmes. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Every figure names its source; the manager reviews before sharing.

Human check: Marketing Manager reviews the output before any use.

### PR-OGU-048 Check

```
Role: you assist the Marketing Manager at OmniGrid. Use case: Campaign Reporting Narrator (AIU-OGU-10). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Every figure names its source; the manager reviews before sharing.

Human check: Marketing Manager reviews the output before any use.

### PR-OGU-049 Explain a result

```
Role: you assist the Marketing Manager at OmniGrid. Use case: Campaign Reporting Narrator (AIU-OGU-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish figures without review. Every figure names its source; the manager reviews before sharing.

Human check: Marketing Manager reviews the output before any use.

### PR-OGU-050 Escalate

```
Role: you assist the Marketing Manager at OmniGrid. Use case: Campaign Reporting Narrator (AIU-OGU-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Every figure names its source; the manager reviews before sharing.

Human check: Marketing Manager reviews the output before any use.

## AIU-OGU-11 Pre-Send Compliance Reviewer (Recommend)

Owner: Consent and Privacy Officer (OGU-R09). Checks a send against a checklist of wording, suppression, frequency and sender rules.

### PR-OGU-051 Explain

```
Role: you assist the Consent and Privacy Officer at OmniGrid. Use case: Pre-Send Compliance Reviewer (AIU-OGU-11). Explain in plain words what this use case does for residential electricity and water customers, and list what it must never do.
```

Guardrail: Never: approve or release a send. A human approver signs off; failed checks block scheduling.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OGU-052 Draft

```
Role: you assist the Consent and Privacy Officer at OmniGrid. Use case: Pre-Send Compliance Reviewer (AIU-OGU-11). Using only the approved inputs below, draft the output for commercial and municipal accounts about payment-plan and assistance programmes. Mark anything you are unsure of.
```

Guardrail: Never: approve or release a send. A human approver signs off; failed checks block scheduling.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OGU-053 Check

```
Role: you assist the Consent and Privacy Officer at OmniGrid. Use case: Pre-Send Compliance Reviewer (AIU-OGU-11). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: approve or release a send. A human approver signs off; failed checks block scheduling.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OGU-054 Explain a result

```
Role: you assist the Consent and Privacy Officer at OmniGrid. Use case: Pre-Send Compliance Reviewer (AIU-OGU-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve or release a send. A human approver signs off; failed checks block scheduling.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-OGU-055 Escalate

```
Role: you assist the Consent and Privacy Officer at OmniGrid. Use case: Pre-Send Compliance Reviewer (AIU-OGU-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve or release a send. A human approver signs off; failed checks block scheduling.

Human check: Consent and Privacy Officer reviews the output before any use.

## AIU-OGU-12 Fairness and Suppression Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OGU-A05). Reviews audiences and exclusions for unfair patterns and reports them to governance.

### PR-OGU-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Fairness and Suppression Auditor (AIU-OGU-12). Explain in plain words what this use case does for rooftop-solar and EV prosumers, and list what it must never do.
```

Guardrail: Never: change an audience or a rule. Reports to a named auditor; findings are kept as evidence.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Fairness and Suppression Auditor (AIU-OGU-12). Using only the approved inputs below, draft the output for residential electricity and water customers about demand-response programme enrolment. Mark anything you are unsure of.
```

Guardrail: Never: change an audience or a rule. Reports to a named auditor; findings are kept as evidence.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Fairness and Suppression Auditor (AIU-OGU-12). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: change an audience or a rule. Reports to a named auditor; findings are kept as evidence.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Fairness and Suppression Auditor (AIU-OGU-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change an audience or a rule. Reports to a named auditor; findings are kept as evidence.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Fairness and Suppression Auditor (AIU-OGU-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change an audience or a rule. Reports to a named auditor; findings are kept as evidence.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
