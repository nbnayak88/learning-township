# OmniDaily AI prompt library (CRM02)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-ODG-01 Audience Suggestion Assistant (Recommend)

Owner: Audience and Segmentation Analyst (ODG-R04). suggests possible segments from approved attributes for an analyst to accept or reject.

### PR-ODG-001 Explain

```
Role: you assist the Audience and Segmentation Analyst at OmniDaily. Use case: Audience Suggestion Assistant (AIU-ODG-01). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: create, change or send to any segment. Uses only fields with a recorded purpose; shows the reason for each suggestion.

Human check: Audience and Segmentation Analyst reviews the output before any use.

### PR-ODG-002 Draft

```
Role: you assist the Audience and Segmentation Analyst at OmniDaily. Use case: Audience Suggestion Assistant (AIU-ODG-01). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: create, change or send to any segment. Uses only fields with a recorded purpose; shows the reason for each suggestion.

Human check: Audience and Segmentation Analyst reviews the output before any use.

### PR-ODG-003 Check

```
Role: you assist the Audience and Segmentation Analyst at OmniDaily. Use case: Audience Suggestion Assistant (AIU-ODG-01). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: create, change or send to any segment. Uses only fields with a recorded purpose; shows the reason for each suggestion.

Human check: Audience and Segmentation Analyst reviews the output before any use.

### PR-ODG-004 Explain a result

```
Role: you assist the Audience and Segmentation Analyst at OmniDaily. Use case: Audience Suggestion Assistant (AIU-ODG-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: create, change or send to any segment. Uses only fields with a recorded purpose; shows the reason for each suggestion.

Human check: Audience and Segmentation Analyst reviews the output before any use.

### PR-ODG-005 Escalate

```
Role: you assist the Audience and Segmentation Analyst at OmniDaily. Use case: Audience Suggestion Assistant (AIU-ODG-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: create, change or send to any segment. Uses only fields with a recorded purpose; shows the reason for each suggestion.

Human check: Audience and Segmentation Analyst reviews the output before any use.

## AIU-ODG-02 Consent Check Assistant (Recommend)

Owner: Consent and Privacy Officer (ODG-R09). Flags contacts in a planned audience whose consent is missing, expired or unclear.

### PR-ODG-006 Explain

```
Role: you assist the Consent and Privacy Officer at OmniDaily. Use case: Consent Check Assistant (AIU-ODG-02). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: override a consent status or remove a suppression. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-ODG-007 Draft

```
Role: you assist the Consent and Privacy Officer at OmniDaily. Use case: Consent Check Assistant (AIU-ODG-02). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: override a consent status or remove a suppression. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-ODG-008 Check

```
Role: you assist the Consent and Privacy Officer at OmniDaily. Use case: Consent Check Assistant (AIU-ODG-02). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: override a consent status or remove a suppression. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-ODG-009 Explain a result

```
Role: you assist the Consent and Privacy Officer at OmniDaily. Use case: Consent Check Assistant (AIU-ODG-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: override a consent status or remove a suppression. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-ODG-010 Escalate

```
Role: you assist the Consent and Privacy Officer at OmniDaily. Use case: Consent Check Assistant (AIU-ODG-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: override a consent status or remove a suppression. Reads consent records only; every flag is reviewed by the privacy officer.

Human check: Consent and Privacy Officer reviews the output before any use.

## AIU-ODG-03 Journey Design Assistant (Draft)

Owner: CRM and Lifecycle Marketing Specialist (ODG-R03). Drafts a journey outline with entry, wait, exit and fallback rules for a specialist to edit.

### PR-ODG-011 Explain

```
Role: you assist the CRM and Lifecycle Marketing Specialist at OmniDaily. Use case: Journey Design Assistant (AIU-ODG-03). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: publish or activate a journey. A named specialist approves every journey before build.

Human check: CRM and Lifecycle Marketing Specialist reviews the output before any use.

### PR-ODG-012 Draft

```
Role: you assist the CRM and Lifecycle Marketing Specialist at OmniDaily. Use case: Journey Design Assistant (AIU-ODG-03). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: publish or activate a journey. A named specialist approves every journey before build.

Human check: CRM and Lifecycle Marketing Specialist reviews the output before any use.

### PR-ODG-013 Check

```
Role: you assist the CRM and Lifecycle Marketing Specialist at OmniDaily. Use case: Journey Design Assistant (AIU-ODG-03). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: publish or activate a journey. A named specialist approves every journey before build.

Human check: CRM and Lifecycle Marketing Specialist reviews the output before any use.

### PR-ODG-014 Explain a result

```
Role: you assist the CRM and Lifecycle Marketing Specialist at OmniDaily. Use case: Journey Design Assistant (AIU-ODG-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or activate a journey. A named specialist approves every journey before build.

Human check: CRM and Lifecycle Marketing Specialist reviews the output before any use.

### PR-ODG-015 Escalate

```
Role: you assist the CRM and Lifecycle Marketing Specialist at OmniDaily. Use case: Journey Design Assistant (AIU-ODG-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or activate a journey. A named specialist approves every journey before build.

Human check: CRM and Lifecycle Marketing Specialist reviews the output before any use.

## AIU-ODG-04 Content Draft Assistant (Draft)

Owner: Content and Creative Lead (ODG-R05). Drafts message copy from approved content blocks and tone rules.

### PR-ODG-016 Explain

```
Role: you assist the Content and Creative Lead at OmniDaily. Use case: Content Draft Assistant (AIU-ODG-04). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: send content or change approved legal wording. Required wording is locked; the content lead approves every draft.

Human check: Content and Creative Lead reviews the output before any use.

### PR-ODG-017 Draft

```
Role: you assist the Content and Creative Lead at OmniDaily. Use case: Content Draft Assistant (AIU-ODG-04). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: send content or change approved legal wording. Required wording is locked; the content lead approves every draft.

Human check: Content and Creative Lead reviews the output before any use.

### PR-ODG-018 Check

```
Role: you assist the Content and Creative Lead at OmniDaily. Use case: Content Draft Assistant (AIU-ODG-04). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: send content or change approved legal wording. Required wording is locked; the content lead approves every draft.

Human check: Content and Creative Lead reviews the output before any use.

### PR-ODG-019 Explain a result

```
Role: you assist the Content and Creative Lead at OmniDaily. Use case: Content Draft Assistant (AIU-ODG-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: send content or change approved legal wording. Required wording is locked; the content lead approves every draft.

Human check: Content and Creative Lead reviews the output before any use.

### PR-ODG-020 Escalate

```
Role: you assist the Content and Creative Lead at OmniDaily. Use case: Content Draft Assistant (AIU-ODG-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: send content or change approved legal wording. Required wording is locked; the content lead approves every draft.

Human check: Content and Creative Lead reviews the output before any use.

## AIU-ODG-05 Localisation Assistant (Draft)

Owner: Content and Creative Lead (ODG-R05). Drafts translations of approved content for a named language reviewer.

### PR-ODG-021 Explain

```
Role: you assist the Content and Creative Lead at OmniDaily. Use case: Localisation Assistant (AIU-ODG-05). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: release a translation without review. A named reviewer per language signs off; changes are recorded.

Human check: Content and Creative Lead reviews the output before any use.

### PR-ODG-022 Draft

```
Role: you assist the Content and Creative Lead at OmniDaily. Use case: Localisation Assistant (AIU-ODG-05). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: release a translation without review. A named reviewer per language signs off; changes are recorded.

Human check: Content and Creative Lead reviews the output before any use.

### PR-ODG-023 Check

```
Role: you assist the Content and Creative Lead at OmniDaily. Use case: Localisation Assistant (AIU-ODG-05). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: release a translation without review. A named reviewer per language signs off; changes are recorded.

Human check: Content and Creative Lead reviews the output before any use.

### PR-ODG-024 Explain a result

```
Role: you assist the Content and Creative Lead at OmniDaily. Use case: Localisation Assistant (AIU-ODG-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: release a translation without review. A named reviewer per language signs off; changes are recorded.

Human check: Content and Creative Lead reviews the output before any use.

### PR-ODG-025 Escalate

```
Role: you assist the Content and Creative Lead at OmniDaily. Use case: Localisation Assistant (AIU-ODG-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: release a translation without review. A named reviewer per language signs off; changes are recorded.

Human check: Content and Creative Lead reviews the output before any use.

## AIU-ODG-06 Send-Time and Channel Optimiser (Act with approval)

Owner: AI Send-Time and Channel Optimisation Owner (ODG-A04). Proposes send times and channels for contacts who agreed to those channels.

### PR-ODG-026 Explain

```
Role: you assist the AI Send-Time and Channel Optimisation Owner at OmniDaily. Use case: Send-Time and Channel Optimiser (AIU-ODG-06). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: use a channel the contact has not agreed to. Frequency cap applies; results are compared with a fixed-time control.

Human check: AI Send-Time and Channel Optimisation Owner reviews the output before any use.

### PR-ODG-027 Draft

```
Role: you assist the AI Send-Time and Channel Optimisation Owner at OmniDaily. Use case: Send-Time and Channel Optimiser (AIU-ODG-06). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: use a channel the contact has not agreed to. Frequency cap applies; results are compared with a fixed-time control.

Human check: AI Send-Time and Channel Optimisation Owner reviews the output before any use.

### PR-ODG-028 Check

```
Role: you assist the AI Send-Time and Channel Optimisation Owner at OmniDaily. Use case: Send-Time and Channel Optimiser (AIU-ODG-06). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: use a channel the contact has not agreed to. Frequency cap applies; results are compared with a fixed-time control.

Human check: AI Send-Time and Channel Optimisation Owner reviews the output before any use.

### PR-ODG-029 Explain a result

```
Role: you assist the AI Send-Time and Channel Optimisation Owner at OmniDaily. Use case: Send-Time and Channel Optimiser (AIU-ODG-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: use a channel the contact has not agreed to. Frequency cap applies; results are compared with a fixed-time control.

Human check: AI Send-Time and Channel Optimisation Owner reviews the output before any use.

### PR-ODG-030 Escalate

```
Role: you assist the AI Send-Time and Channel Optimisation Owner at OmniDaily. Use case: Send-Time and Channel Optimiser (AIU-ODG-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: use a channel the contact has not agreed to. Frequency cap applies; results are compared with a fixed-time control.

Human check: AI Send-Time and Channel Optimisation Owner reviews the output before any use.

## AIU-ODG-07 Next-Best-Action Recommender (Recommend)

Owner: AI Audience and Next-Best-Action Steward (ODG-A02). Suggests an approved action or offer to a marketer with the reason shown.

### PR-ODG-031 Explain

```
Role: you assist the AI Audience and Next-Best-Action Steward at OmniDaily. Use case: Next-Best-Action Recommender (AIU-ODG-07). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: present an offer the contact is not eligible for. Eligibility rules are checked first; the steward reviews the rules each quarter.

Human check: AI Audience and Next-Best-Action Steward reviews the output before any use.

### PR-ODG-032 Draft

```
Role: you assist the AI Audience and Next-Best-Action Steward at OmniDaily. Use case: Next-Best-Action Recommender (AIU-ODG-07). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: present an offer the contact is not eligible for. Eligibility rules are checked first; the steward reviews the rules each quarter.

Human check: AI Audience and Next-Best-Action Steward reviews the output before any use.

### PR-ODG-033 Check

```
Role: you assist the AI Audience and Next-Best-Action Steward at OmniDaily. Use case: Next-Best-Action Recommender (AIU-ODG-07). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: present an offer the contact is not eligible for. Eligibility rules are checked first; the steward reviews the rules each quarter.

Human check: AI Audience and Next-Best-Action Steward reviews the output before any use.

### PR-ODG-034 Explain a result

```
Role: you assist the AI Audience and Next-Best-Action Steward at OmniDaily. Use case: Next-Best-Action Recommender (AIU-ODG-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: present an offer the contact is not eligible for. Eligibility rules are checked first; the steward reviews the rules each quarter.

Human check: AI Audience and Next-Best-Action Steward reviews the output before any use.

### PR-ODG-035 Escalate

```
Role: you assist the AI Audience and Next-Best-Action Steward at OmniDaily. Use case: Next-Best-Action Recommender (AIU-ODG-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: present an offer the contact is not eligible for. Eligibility rules are checked first; the steward reviews the rules each quarter.

Human check: AI Audience and Next-Best-Action Steward reviews the output before any use.

## AIU-ODG-08 Reply Triage Assistant (Recommend)

Owner: Customer Service Liaison (ODG-R12). Sorts replies and enquiries by topic and urgency and suggests an owner.

### PR-ODG-036 Explain

```
Role: you assist the Customer Service Liaison at OmniDaily. Use case: Reply Triage Assistant (AIU-ODG-08). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: answer a customer or close a case. A person owns every reply; complaints are never auto-closed.

Human check: Customer Service Liaison reviews the output before any use.

### PR-ODG-037 Draft

```
Role: you assist the Customer Service Liaison at OmniDaily. Use case: Reply Triage Assistant (AIU-ODG-08). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: answer a customer or close a case. A person owns every reply; complaints are never auto-closed.

Human check: Customer Service Liaison reviews the output before any use.

### PR-ODG-038 Check

```
Role: you assist the Customer Service Liaison at OmniDaily. Use case: Reply Triage Assistant (AIU-ODG-08). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: answer a customer or close a case. A person owns every reply; complaints are never auto-closed.

Human check: Customer Service Liaison reviews the output before any use.

### PR-ODG-039 Explain a result

```
Role: you assist the Customer Service Liaison at OmniDaily. Use case: Reply Triage Assistant (AIU-ODG-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: answer a customer or close a case. A person owns every reply; complaints are never auto-closed.

Human check: Customer Service Liaison reviews the output before any use.

### PR-ODG-040 Escalate

```
Role: you assist the Customer Service Liaison at OmniDaily. Use case: Reply Triage Assistant (AIU-ODG-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: answer a customer or close a case. A person owns every reply; complaints are never auto-closed.

Human check: Customer Service Liaison reviews the output before any use.

## AIU-ODG-09 List Health Monitor (Monitor)

Owner: Channel Owner for Email, SMS and Messaging (ODG-R06). Watches bounce, complaint and opt-out signals and raises an alert against a threshold.

### PR-ODG-041 Explain

```
Role: you assist the Channel Owner for Email, SMS and Messaging at OmniDaily. Use case: List Health Monitor (AIU-ODG-09). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: delete contacts or change suppression lists. Alerts only; a channel owner decides the clean-up.

Human check: Channel Owner for Email, SMS and Messaging reviews the output before any use.

### PR-ODG-042 Draft

```
Role: you assist the Channel Owner for Email, SMS and Messaging at OmniDaily. Use case: List Health Monitor (AIU-ODG-09). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: delete contacts or change suppression lists. Alerts only; a channel owner decides the clean-up.

Human check: Channel Owner for Email, SMS and Messaging reviews the output before any use.

### PR-ODG-043 Check

```
Role: you assist the Channel Owner for Email, SMS and Messaging at OmniDaily. Use case: List Health Monitor (AIU-ODG-09). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: delete contacts or change suppression lists. Alerts only; a channel owner decides the clean-up.

Human check: Channel Owner for Email, SMS and Messaging reviews the output before any use.

### PR-ODG-044 Explain a result

```
Role: you assist the Channel Owner for Email, SMS and Messaging at OmniDaily. Use case: List Health Monitor (AIU-ODG-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: delete contacts or change suppression lists. Alerts only; a channel owner decides the clean-up.

Human check: Channel Owner for Email, SMS and Messaging reviews the output before any use.

### PR-ODG-045 Escalate

```
Role: you assist the Channel Owner for Email, SMS and Messaging at OmniDaily. Use case: List Health Monitor (AIU-ODG-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: delete contacts or change suppression lists. Alerts only; a channel owner decides the clean-up.

Human check: Channel Owner for Email, SMS and Messaging reviews the output before any use.

## AIU-ODG-10 Campaign Reporting Narrator (Draft)

Owner: Marketing Manager (ODG-R01). Drafts a short written summary of campaign results, labelled scenario or measured.

### PR-ODG-046 Explain

```
Role: you assist the Marketing Manager at OmniDaily. Use case: Campaign Reporting Narrator (AIU-ODG-10). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: publish figures without review. Every figure names its source; the manager reviews before sharing.

Human check: Marketing Manager reviews the output before any use.

### PR-ODG-047 Draft

```
Role: you assist the Marketing Manager at OmniDaily. Use case: Campaign Reporting Narrator (AIU-ODG-10). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: publish figures without review. Every figure names its source; the manager reviews before sharing.

Human check: Marketing Manager reviews the output before any use.

### PR-ODG-048 Check

```
Role: you assist the Marketing Manager at OmniDaily. Use case: Campaign Reporting Narrator (AIU-ODG-10). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: publish figures without review. Every figure names its source; the manager reviews before sharing.

Human check: Marketing Manager reviews the output before any use.

### PR-ODG-049 Explain a result

```
Role: you assist the Marketing Manager at OmniDaily. Use case: Campaign Reporting Narrator (AIU-ODG-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish figures without review. Every figure names its source; the manager reviews before sharing.

Human check: Marketing Manager reviews the output before any use.

### PR-ODG-050 Escalate

```
Role: you assist the Marketing Manager at OmniDaily. Use case: Campaign Reporting Narrator (AIU-ODG-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish figures without review. Every figure names its source; the manager reviews before sharing.

Human check: Marketing Manager reviews the output before any use.

## AIU-ODG-11 Pre-Send Compliance Reviewer (Recommend)

Owner: Consent and Privacy Officer (ODG-R09). Checks a send against a checklist of wording, suppression, frequency and sender rules.

### PR-ODG-051 Explain

```
Role: you assist the Consent and Privacy Officer at OmniDaily. Use case: Pre-Send Compliance Reviewer (AIU-ODG-11). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: approve or release a send. A human approver signs off; failed checks block scheduling.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-ODG-052 Draft

```
Role: you assist the Consent and Privacy Officer at OmniDaily. Use case: Pre-Send Compliance Reviewer (AIU-ODG-11). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: approve or release a send. A human approver signs off; failed checks block scheduling.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-ODG-053 Check

```
Role: you assist the Consent and Privacy Officer at OmniDaily. Use case: Pre-Send Compliance Reviewer (AIU-ODG-11). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: approve or release a send. A human approver signs off; failed checks block scheduling.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-ODG-054 Explain a result

```
Role: you assist the Consent and Privacy Officer at OmniDaily. Use case: Pre-Send Compliance Reviewer (AIU-ODG-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: approve or release a send. A human approver signs off; failed checks block scheduling.

Human check: Consent and Privacy Officer reviews the output before any use.

### PR-ODG-055 Escalate

```
Role: you assist the Consent and Privacy Officer at OmniDaily. Use case: Pre-Send Compliance Reviewer (AIU-ODG-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: approve or release a send. A human approver signs off; failed checks block scheduling.

Human check: Consent and Privacy Officer reviews the output before any use.

## AIU-ODG-12 Fairness and Suppression Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (ODG-A05). Reviews audiences and exclusions for unfair patterns and reports them to governance.

### PR-ODG-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Fairness and Suppression Auditor (AIU-ODG-12). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: change an audience or a rule. Reports to a named auditor; findings are kept as evidence.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Fairness and Suppression Auditor (AIU-ODG-12). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: change an audience or a rule. Reports to a named auditor; findings are kept as evidence.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Fairness and Suppression Auditor (AIU-ODG-12). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: change an audience or a rule. Reports to a named auditor; findings are kept as evidence.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Fairness and Suppression Auditor (AIU-ODG-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change an audience or a rule. Reports to a named auditor; findings are kept as evidence.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Fairness and Suppression Auditor (AIU-ODG-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change an audience or a rule. Reports to a named auditor; findings are kept as evidence.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
