# OmniDaily AI prompt library (CRM06)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-ODG-01 Journey Moment Briefer (Draft)

Owner: Journey Owner (ODG-R03). Drafts a short brief of a journey moment from approved scores and records for the owner to check.

### PR-ODG-001 Explain

```
Role: you assist the Journey Owner at OmniDaily. Use case: Journey Moment Briefer (AIU-ODG-01). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: change a measure or owner. Uses supplied records only; marks anything unsure.

Human check: Journey Owner reviews the output before any use.

### PR-ODG-002 Draft

```
Role: you assist the Journey Owner at OmniDaily. Use case: Journey Moment Briefer (AIU-ODG-01). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: change a measure or owner. Uses supplied records only; marks anything unsure.

Human check: Journey Owner reviews the output before any use.

### PR-ODG-003 Check

```
Role: you assist the Journey Owner at OmniDaily. Use case: Journey Moment Briefer (AIU-ODG-01). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: change a measure or owner. Uses supplied records only; marks anything unsure.

Human check: Journey Owner reviews the output before any use.

### PR-ODG-004 Explain a result

```
Role: you assist the Journey Owner at OmniDaily. Use case: Journey Moment Briefer (AIU-ODG-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a measure or owner. Uses supplied records only; marks anything unsure.

Human check: Journey Owner reviews the output before any use.

### PR-ODG-005 Escalate

```
Role: you assist the Journey Owner at OmniDaily. Use case: Journey Moment Briefer (AIU-ODG-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a measure or owner. Uses supplied records only; marks anything unsure.

Human check: Journey Owner reviews the output before any use.

## AIU-ODG-02 Response Link Monitor (Monitor)

Owner: Experience Data Steward (ODG-R05). Tracks responses that cannot be linked to a customer record and reports the trend.

### PR-ODG-006 Explain

```
Role: you assist the Experience Data Steward at OmniDaily. Use case: Response Link Monitor (AIU-ODG-02). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Experience Data Steward reviews the output before any use.

### PR-ODG-007 Draft

```
Role: you assist the Experience Data Steward at OmniDaily. Use case: Response Link Monitor (AIU-ODG-02). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Experience Data Steward reviews the output before any use.

### PR-ODG-008 Check

```
Role: you assist the Experience Data Steward at OmniDaily. Use case: Response Link Monitor (AIU-ODG-02). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Experience Data Steward reviews the output before any use.

### PR-ODG-009 Explain a result

```
Role: you assist the Experience Data Steward at OmniDaily. Use case: Response Link Monitor (AIU-ODG-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Experience Data Steward reviews the output before any use.

### PR-ODG-010 Escalate

```
Role: you assist the Experience Data Steward at OmniDaily. Use case: Response Link Monitor (AIU-ODG-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Experience Data Steward reviews the output before any use.

## AIU-ODG-03 Survey Wording Reviewer (Recommend)

Owner: Survey and Research Designer (ODG-R04). Flags long, leading or unclear questions with the reason, for a person to accept or change.

### PR-ODG-011 Explain

```
Role: you assist the Survey and Research Designer at OmniDaily. Use case: Survey Wording Reviewer (AIU-ODG-03). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: publish or change a survey. Suggestions only; the designer decides.

Human check: Survey and Research Designer reviews the output before any use.

### PR-ODG-012 Draft

```
Role: you assist the Survey and Research Designer at OmniDaily. Use case: Survey Wording Reviewer (AIU-ODG-03). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: publish or change a survey. Suggestions only; the designer decides.

Human check: Survey and Research Designer reviews the output before any use.

### PR-ODG-013 Check

```
Role: you assist the Survey and Research Designer at OmniDaily. Use case: Survey Wording Reviewer (AIU-ODG-03). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: publish or change a survey. Suggestions only; the designer decides.

Human check: Survey and Research Designer reviews the output before any use.

### PR-ODG-014 Explain a result

```
Role: you assist the Survey and Research Designer at OmniDaily. Use case: Survey Wording Reviewer (AIU-ODG-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or change a survey. Suggestions only; the designer decides.

Human check: Survey and Research Designer reviews the output before any use.

### PR-ODG-015 Escalate

```
Role: you assist the Survey and Research Designer at OmniDaily. Use case: Survey Wording Reviewer (AIU-ODG-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or change a survey. Suggestions only; the designer decides.

Human check: Survey and Research Designer reviews the output before any use.

## AIU-ODG-04 Survey Fatigue Monitor (Monitor)

Owner: Experience Programme Lead (ODG-R02). Flags customers surveyed more often than the rule allows across programmes.

### PR-ODG-016 Explain

```
Role: you assist the Experience Programme Lead at OmniDaily. Use case: Survey Fatigue Monitor (AIU-ODG-04). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: suppress or send an invitation. Read-only; flags go to the programme lead.

Human check: Experience Programme Lead reviews the output before any use.

### PR-ODG-017 Draft

```
Role: you assist the Experience Programme Lead at OmniDaily. Use case: Survey Fatigue Monitor (AIU-ODG-04). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: suppress or send an invitation. Read-only; flags go to the programme lead.

Human check: Experience Programme Lead reviews the output before any use.

### PR-ODG-018 Check

```
Role: you assist the Experience Programme Lead at OmniDaily. Use case: Survey Fatigue Monitor (AIU-ODG-04). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: suppress or send an invitation. Read-only; flags go to the programme lead.

Human check: Experience Programme Lead reviews the output before any use.

### PR-ODG-019 Explain a result

```
Role: you assist the Experience Programme Lead at OmniDaily. Use case: Survey Fatigue Monitor (AIU-ODG-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: suppress or send an invitation. Read-only; flags go to the programme lead.

Human check: Experience Programme Lead reviews the output before any use.

### PR-ODG-020 Escalate

```
Role: you assist the Experience Programme Lead at OmniDaily. Use case: Survey Fatigue Monitor (AIU-ODG-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: suppress or send an invitation. Read-only; flags go to the programme lead.

Human check: Experience Programme Lead reviews the output before any use.

## AIU-ODG-05 Consent Gap Checker (Monitor)

Owner: Data Protection and Compliance Officer (ODG-R12). Watches invitations that went to contacts without a recorded permission.

### PR-ODG-021 Explain

```
Role: you assist the Data Protection and Compliance Officer at OmniDaily. Use case: Consent Gap Checker (AIU-ODG-05). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: change a permission. Read-only; exceptions go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-ODG-022 Draft

```
Role: you assist the Data Protection and Compliance Officer at OmniDaily. Use case: Consent Gap Checker (AIU-ODG-05). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: change a permission. Read-only; exceptions go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-ODG-023 Check

```
Role: you assist the Data Protection and Compliance Officer at OmniDaily. Use case: Consent Gap Checker (AIU-ODG-05). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: change a permission. Read-only; exceptions go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-ODG-024 Explain a result

```
Role: you assist the Data Protection and Compliance Officer at OmniDaily. Use case: Consent Gap Checker (AIU-ODG-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a permission. Read-only; exceptions go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-ODG-025 Escalate

```
Role: you assist the Data Protection and Compliance Officer at OmniDaily. Use case: Consent Gap Checker (AIU-ODG-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a permission. Read-only; exceptions go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

## AIU-ODG-06 Follow-up Ticket Triage Assistant (Recommend)

Owner: Closed-Loop Operations Lead (ODG-R07). Suggests an owner and priority for each follow-up ticket, with the reason, for a person to accept.

### PR-ODG-026 Explain

```
Role: you assist the Closed-Loop Operations Lead at OmniDaily. Use case: Follow-up Ticket Triage Assistant (AIU-ODG-06). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: close or reassign a ticket. Reads ticket and score fields with a recorded purpose; the lead decides.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-ODG-027 Draft

```
Role: you assist the Closed-Loop Operations Lead at OmniDaily. Use case: Follow-up Ticket Triage Assistant (AIU-ODG-06). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: close or reassign a ticket. Reads ticket and score fields with a recorded purpose; the lead decides.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-ODG-028 Check

```
Role: you assist the Closed-Loop Operations Lead at OmniDaily. Use case: Follow-up Ticket Triage Assistant (AIU-ODG-06). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: close or reassign a ticket. Reads ticket and score fields with a recorded purpose; the lead decides.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-ODG-029 Explain a result

```
Role: you assist the Closed-Loop Operations Lead at OmniDaily. Use case: Follow-up Ticket Triage Assistant (AIU-ODG-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: close or reassign a ticket. Reads ticket and score fields with a recorded purpose; the lead decides.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-ODG-030 Escalate

```
Role: you assist the Closed-Loop Operations Lead at OmniDaily. Use case: Follow-up Ticket Triage Assistant (AIU-ODG-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close or reassign a ticket. Reads ticket and score fields with a recorded purpose; the lead decides.

Human check: Closed-Loop Operations Lead reviews the output before any use.

## AIU-ODG-07 Late Loop Monitor (Monitor)

Owner: Closed-Loop Operations Lead (ODG-R07). Flags follow-ups that are near or past their limit.

### PR-ODG-031 Explain

```
Role: you assist the Closed-Loop Operations Lead at OmniDaily. Use case: Late Loop Monitor (AIU-ODG-07). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: change a limit or close a ticket. Read-only; flags go to the lead.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-ODG-032 Draft

```
Role: you assist the Closed-Loop Operations Lead at OmniDaily. Use case: Late Loop Monitor (AIU-ODG-07). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: change a limit or close a ticket. Read-only; flags go to the lead.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-ODG-033 Check

```
Role: you assist the Closed-Loop Operations Lead at OmniDaily. Use case: Late Loop Monitor (AIU-ODG-07). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: change a limit or close a ticket. Read-only; flags go to the lead.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-ODG-034 Explain a result

```
Role: you assist the Closed-Loop Operations Lead at OmniDaily. Use case: Late Loop Monitor (AIU-ODG-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a limit or close a ticket. Read-only; flags go to the lead.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-ODG-035 Escalate

```
Role: you assist the Closed-Loop Operations Lead at OmniDaily. Use case: Late Loop Monitor (AIU-ODG-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a limit or close a ticket. Read-only; flags go to the lead.

Human check: Closed-Loop Operations Lead reviews the output before any use.

## AIU-ODG-08 Theme Summary Drafter (Draft)

Owner: AI Text and Theme Analysis Steward (ODG-A02). Drafts a summary of comment themes with examples and counts for an analyst to check.

### PR-ODG-036 Explain

```
Role: you assist the AI Text and Theme Analysis Steward at OmniDaily. Use case: Theme Summary Drafter (AIU-ODG-08). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: publish a result. Uses supplied comments only; an analyst checks before use.

Human check: AI Text and Theme Analysis Steward reviews the output before any use.

### PR-ODG-037 Draft

```
Role: you assist the AI Text and Theme Analysis Steward at OmniDaily. Use case: Theme Summary Drafter (AIU-ODG-08). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: publish a result. Uses supplied comments only; an analyst checks before use.

Human check: AI Text and Theme Analysis Steward reviews the output before any use.

### PR-ODG-038 Check

```
Role: you assist the AI Text and Theme Analysis Steward at OmniDaily. Use case: Theme Summary Drafter (AIU-ODG-08). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: publish a result. Uses supplied comments only; an analyst checks before use.

Human check: AI Text and Theme Analysis Steward reviews the output before any use.

### PR-ODG-039 Explain a result

```
Role: you assist the AI Text and Theme Analysis Steward at OmniDaily. Use case: Theme Summary Drafter (AIU-ODG-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish a result. Uses supplied comments only; an analyst checks before use.

Human check: AI Text and Theme Analysis Steward reviews the output before any use.

### PR-ODG-040 Escalate

```
Role: you assist the AI Text and Theme Analysis Steward at OmniDaily. Use case: Theme Summary Drafter (AIU-ODG-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish a result. Uses supplied comments only; an analyst checks before use.

Human check: AI Text and Theme Analysis Steward reviews the output before any use.

## AIU-ODG-09 Driver Insight Narrator (Draft)

Owner: Insight and Analytics Lead (ODG-R06). Drafts a plain reading of score drivers, labelling scenario and measured figures.

### PR-ODG-041 Explain

```
Role: you assist the Insight and Analytics Lead at OmniDaily. Use case: Driver Insight Narrator (AIU-ODG-09). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: publish or change a result. Uses supplied figures only; an analyst checks before use.

Human check: Insight and Analytics Lead reviews the output before any use.

### PR-ODG-042 Draft

```
Role: you assist the Insight and Analytics Lead at OmniDaily. Use case: Driver Insight Narrator (AIU-ODG-09). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: publish or change a result. Uses supplied figures only; an analyst checks before use.

Human check: Insight and Analytics Lead reviews the output before any use.

### PR-ODG-043 Check

```
Role: you assist the Insight and Analytics Lead at OmniDaily. Use case: Driver Insight Narrator (AIU-ODG-09). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: publish or change a result. Uses supplied figures only; an analyst checks before use.

Human check: Insight and Analytics Lead reviews the output before any use.

### PR-ODG-044 Explain a result

```
Role: you assist the Insight and Analytics Lead at OmniDaily. Use case: Driver Insight Narrator (AIU-ODG-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or change a result. Uses supplied figures only; an analyst checks before use.

Human check: Insight and Analytics Lead reviews the output before any use.

### PR-ODG-045 Escalate

```
Role: you assist the Insight and Analytics Lead at OmniDaily. Use case: Driver Insight Narrator (AIU-ODG-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or change a result. Uses supplied figures only; an analyst checks before use.

Human check: Insight and Analytics Lead reviews the output before any use.

## AIU-ODG-10 Frontline Action Coach (Recommend)

Owner: Frontline Team Leader (ODG-R08). Proposes an action for a team from its results, with the reason, for the leader to accept or dismiss.

### PR-ODG-046 Explain

```
Role: you assist the Frontline Team Leader at OmniDaily. Use case: Frontline Action Coach (AIU-ODG-10). Explain in plain words what this use case does for retailer category buyers, and list what it must never do.
```

Guardrail: Never: assign work to a person. Suggestions only; the leader decides.

Human check: Frontline Team Leader reviews the output before any use.

### PR-ODG-047 Draft

```
Role: you assist the Frontline Team Leader at OmniDaily. Use case: Frontline Action Coach (AIU-ODG-10). Using only the approved inputs below, draft the output for subscription and replenishment customers about replenishment reminders. Mark anything you are unsure of.
```

Guardrail: Never: assign work to a person. Suggestions only; the leader decides.

Human check: Frontline Team Leader reviews the output before any use.

### PR-ODG-048 Check

```
Role: you assist the Frontline Team Leader at OmniDaily. Use case: Frontline Action Coach (AIU-ODG-10). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: assign work to a person. Suggestions only; the leader decides.

Human check: Frontline Team Leader reviews the output before any use.

### PR-ODG-049 Explain a result

```
Role: you assist the Frontline Team Leader at OmniDaily. Use case: Frontline Action Coach (AIU-ODG-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: assign work to a person. Suggestions only; the leader decides.

Human check: Frontline Team Leader reviews the output before any use.

### PR-ODG-050 Escalate

```
Role: you assist the Frontline Team Leader at OmniDaily. Use case: Frontline Action Coach (AIU-ODG-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: assign work to a person. Suggestions only; the leader decides.

Human check: Frontline Team Leader reviews the output before any use.

## AIU-ODG-11 Case Hand-off Checker (Monitor)

Owner: Integration Lead for Experience and Operational Data (ODG-R11). Watches response-to-case hand-offs for missing context or duplicates.

### PR-ODG-051 Explain

```
Role: you assist the Integration Lead for Experience and Operational Data at OmniDaily. Use case: Case Hand-off Checker (AIU-ODG-11). Explain in plain words what this use case does for household shoppers in the loyalty programme, and list what it must never do.
```

Guardrail: Never: edit a case. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Experience and Operational Data reviews the output before any use.

### PR-ODG-052 Draft

```
Role: you assist the Integration Lead for Experience and Operational Data at OmniDaily. Use case: Case Hand-off Checker (AIU-ODG-11). Using only the approved inputs below, draft the output for retailer category buyers about coupon and voucher offers. Mark anything you are unsure of.
```

Guardrail: Never: edit a case. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Experience and Operational Data reviews the output before any use.

### PR-ODG-053 Check

```
Role: you assist the Integration Lead for Experience and Operational Data at OmniDaily. Use case: Case Hand-off Checker (AIU-ODG-11). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: edit a case. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Experience and Operational Data reviews the output before any use.

### PR-ODG-054 Explain a result

```
Role: you assist the Integration Lead for Experience and Operational Data at OmniDaily. Use case: Case Hand-off Checker (AIU-ODG-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit a case. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Experience and Operational Data reviews the output before any use.

### PR-ODG-055 Escalate

```
Role: you assist the Integration Lead for Experience and Operational Data at OmniDaily. Use case: Case Hand-off Checker (AIU-ODG-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit a case. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Experience and Operational Data reviews the output before any use.

## AIU-ODG-12 Fairness and Sampling Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (ODG-A05). Checks whether sampling and follow-up treat customer groups unevenly and reports findings.

### PR-ODG-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Fairness and Sampling Auditor (AIU-ODG-12). Explain in plain words what this use case does for subscription and replenishment customers, and list what it must never do.
```

Guardrail: Never: change a sample or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Fairness and Sampling Auditor (AIU-ODG-12). Using only the approved inputs below, draft the output for household shoppers in the loyalty programme about recipe-led promotions. Mark anything you are unsure of.
```

Guardrail: Never: change a sample or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Fairness and Sampling Auditor (AIU-ODG-12). Check the draft below against the rules in food-safety and recall communication duties, allergen wording and promotion-pricing rules. List each problem with the line it affects.
```

Guardrail: Never: change a sample or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Fairness and Sampling Auditor (AIU-ODG-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a sample or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-ODG-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniDaily. Use case: Fairness and Sampling Auditor (AIU-ODG-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a sample or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
