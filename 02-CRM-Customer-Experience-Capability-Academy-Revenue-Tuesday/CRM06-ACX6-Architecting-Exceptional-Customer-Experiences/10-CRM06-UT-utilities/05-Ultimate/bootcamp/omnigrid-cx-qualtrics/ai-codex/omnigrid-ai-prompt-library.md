# OmniGrid AI prompt library (CRM06)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OGU-01 Journey Moment Briefer (Draft)

Owner: Journey Owner (OGU-R03). Drafts a short brief of a journey moment from approved scores and records for the owner to check.

### PR-OGU-001 Explain

```
Role: you assist the Journey Owner at OmniGrid. Use case: Journey Moment Briefer (AIU-OGU-01). Explain in plain words what this use case does for commercial and municipal accounts, and list what it must never do.
```

Guardrail: Never: change a measure or owner. Uses supplied records only; marks anything unsure.

Human check: Journey Owner reviews the output before any use.

### PR-OGU-002 Draft

```
Role: you assist the Journey Owner at OmniGrid. Use case: Journey Moment Briefer (AIU-OGU-01). Using only the approved inputs below, draft the output for rooftop-solar and EV prosumers about energy-efficiency and solar programmes. Mark anything you are unsure of.
```

Guardrail: Never: change a measure or owner. Uses supplied records only; marks anything unsure.

Human check: Journey Owner reviews the output before any use.

### PR-OGU-003 Check

```
Role: you assist the Journey Owner at OmniGrid. Use case: Journey Moment Briefer (AIU-OGU-01). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: change a measure or owner. Uses supplied records only; marks anything unsure.

Human check: Journey Owner reviews the output before any use.

### PR-OGU-004 Explain a result

```
Role: you assist the Journey Owner at OmniGrid. Use case: Journey Moment Briefer (AIU-OGU-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a measure or owner. Uses supplied records only; marks anything unsure.

Human check: Journey Owner reviews the output before any use.

### PR-OGU-005 Escalate

```
Role: you assist the Journey Owner at OmniGrid. Use case: Journey Moment Briefer (AIU-OGU-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a measure or owner. Uses supplied records only; marks anything unsure.

Human check: Journey Owner reviews the output before any use.

## AIU-OGU-02 Response Link Monitor (Monitor)

Owner: Experience Data Steward (OGU-R05). Tracks responses that cannot be linked to a customer record and reports the trend.

### PR-OGU-006 Explain

```
Role: you assist the Experience Data Steward at OmniGrid. Use case: Response Link Monitor (AIU-OGU-02). Explain in plain words what this use case does for residential electricity and water customers, and list what it must never do.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Experience Data Steward reviews the output before any use.

### PR-OGU-007 Draft

```
Role: you assist the Experience Data Steward at OmniGrid. Use case: Response Link Monitor (AIU-OGU-02). Using only the approved inputs below, draft the output for commercial and municipal accounts about payment-plan and assistance programmes. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Experience Data Steward reviews the output before any use.

### PR-OGU-008 Check

```
Role: you assist the Experience Data Steward at OmniGrid. Use case: Response Link Monitor (AIU-OGU-02). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Experience Data Steward reviews the output before any use.

### PR-OGU-009 Explain a result

```
Role: you assist the Experience Data Steward at OmniGrid. Use case: Response Link Monitor (AIU-OGU-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Experience Data Steward reviews the output before any use.

### PR-OGU-010 Escalate

```
Role: you assist the Experience Data Steward at OmniGrid. Use case: Response Link Monitor (AIU-OGU-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Experience Data Steward reviews the output before any use.

## AIU-OGU-03 Survey Wording Reviewer (Recommend)

Owner: Survey and Research Designer (OGU-R04). Flags long, leading or unclear questions with the reason, for a person to accept or change.

### PR-OGU-011 Explain

```
Role: you assist the Survey and Research Designer at OmniGrid. Use case: Survey Wording Reviewer (AIU-OGU-03). Explain in plain words what this use case does for rooftop-solar and EV prosumers, and list what it must never do.
```

Guardrail: Never: publish or change a survey. Suggestions only; the designer decides.

Human check: Survey and Research Designer reviews the output before any use.

### PR-OGU-012 Draft

```
Role: you assist the Survey and Research Designer at OmniGrid. Use case: Survey Wording Reviewer (AIU-OGU-03). Using only the approved inputs below, draft the output for residential electricity and water customers about demand-response programme enrolment. Mark anything you are unsure of.
```

Guardrail: Never: publish or change a survey. Suggestions only; the designer decides.

Human check: Survey and Research Designer reviews the output before any use.

### PR-OGU-013 Check

```
Role: you assist the Survey and Research Designer at OmniGrid. Use case: Survey Wording Reviewer (AIU-OGU-03). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: publish or change a survey. Suggestions only; the designer decides.

Human check: Survey and Research Designer reviews the output before any use.

### PR-OGU-014 Explain a result

```
Role: you assist the Survey and Research Designer at OmniGrid. Use case: Survey Wording Reviewer (AIU-OGU-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or change a survey. Suggestions only; the designer decides.

Human check: Survey and Research Designer reviews the output before any use.

### PR-OGU-015 Escalate

```
Role: you assist the Survey and Research Designer at OmniGrid. Use case: Survey Wording Reviewer (AIU-OGU-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or change a survey. Suggestions only; the designer decides.

Human check: Survey and Research Designer reviews the output before any use.

## AIU-OGU-04 Survey Fatigue Monitor (Monitor)

Owner: Experience Programme Lead (OGU-R02). Flags customers surveyed more often than the rule allows across programmes.

### PR-OGU-016 Explain

```
Role: you assist the Experience Programme Lead at OmniGrid. Use case: Survey Fatigue Monitor (AIU-OGU-04). Explain in plain words what this use case does for commercial and municipal accounts, and list what it must never do.
```

Guardrail: Never: suppress or send an invitation. Read-only; flags go to the programme lead.

Human check: Experience Programme Lead reviews the output before any use.

### PR-OGU-017 Draft

```
Role: you assist the Experience Programme Lead at OmniGrid. Use case: Survey Fatigue Monitor (AIU-OGU-04). Using only the approved inputs below, draft the output for rooftop-solar and EV prosumers about energy-efficiency and solar programmes. Mark anything you are unsure of.
```

Guardrail: Never: suppress or send an invitation. Read-only; flags go to the programme lead.

Human check: Experience Programme Lead reviews the output before any use.

### PR-OGU-018 Check

```
Role: you assist the Experience Programme Lead at OmniGrid. Use case: Survey Fatigue Monitor (AIU-OGU-04). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: suppress or send an invitation. Read-only; flags go to the programme lead.

Human check: Experience Programme Lead reviews the output before any use.

### PR-OGU-019 Explain a result

```
Role: you assist the Experience Programme Lead at OmniGrid. Use case: Survey Fatigue Monitor (AIU-OGU-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: suppress or send an invitation. Read-only; flags go to the programme lead.

Human check: Experience Programme Lead reviews the output before any use.

### PR-OGU-020 Escalate

```
Role: you assist the Experience Programme Lead at OmniGrid. Use case: Survey Fatigue Monitor (AIU-OGU-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: suppress or send an invitation. Read-only; flags go to the programme lead.

Human check: Experience Programme Lead reviews the output before any use.

## AIU-OGU-05 Consent Gap Checker (Monitor)

Owner: Data Protection and Compliance Officer (OGU-R12). Watches invitations that went to contacts without a recorded permission.

### PR-OGU-021 Explain

```
Role: you assist the Data Protection and Compliance Officer at OmniGrid. Use case: Consent Gap Checker (AIU-OGU-05). Explain in plain words what this use case does for residential electricity and water customers, and list what it must never do.
```

Guardrail: Never: change a permission. Read-only; exceptions go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OGU-022 Draft

```
Role: you assist the Data Protection and Compliance Officer at OmniGrid. Use case: Consent Gap Checker (AIU-OGU-05). Using only the approved inputs below, draft the output for commercial and municipal accounts about payment-plan and assistance programmes. Mark anything you are unsure of.
```

Guardrail: Never: change a permission. Read-only; exceptions go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OGU-023 Check

```
Role: you assist the Data Protection and Compliance Officer at OmniGrid. Use case: Consent Gap Checker (AIU-OGU-05). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: change a permission. Read-only; exceptions go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OGU-024 Explain a result

```
Role: you assist the Data Protection and Compliance Officer at OmniGrid. Use case: Consent Gap Checker (AIU-OGU-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a permission. Read-only; exceptions go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OGU-025 Escalate

```
Role: you assist the Data Protection and Compliance Officer at OmniGrid. Use case: Consent Gap Checker (AIU-OGU-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a permission. Read-only; exceptions go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

## AIU-OGU-06 Follow-up Ticket Triage Assistant (Recommend)

Owner: Closed-Loop Operations Lead (OGU-R07). Suggests an owner and priority for each follow-up ticket, with the reason, for a person to accept.

### PR-OGU-026 Explain

```
Role: you assist the Closed-Loop Operations Lead at OmniGrid. Use case: Follow-up Ticket Triage Assistant (AIU-OGU-06). Explain in plain words what this use case does for rooftop-solar and EV prosumers, and list what it must never do.
```

Guardrail: Never: close or reassign a ticket. Reads ticket and score fields with a recorded purpose; the lead decides.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-OGU-027 Draft

```
Role: you assist the Closed-Loop Operations Lead at OmniGrid. Use case: Follow-up Ticket Triage Assistant (AIU-OGU-06). Using only the approved inputs below, draft the output for residential electricity and water customers about demand-response programme enrolment. Mark anything you are unsure of.
```

Guardrail: Never: close or reassign a ticket. Reads ticket and score fields with a recorded purpose; the lead decides.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-OGU-028 Check

```
Role: you assist the Closed-Loop Operations Lead at OmniGrid. Use case: Follow-up Ticket Triage Assistant (AIU-OGU-06). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: close or reassign a ticket. Reads ticket and score fields with a recorded purpose; the lead decides.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-OGU-029 Explain a result

```
Role: you assist the Closed-Loop Operations Lead at OmniGrid. Use case: Follow-up Ticket Triage Assistant (AIU-OGU-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: close or reassign a ticket. Reads ticket and score fields with a recorded purpose; the lead decides.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-OGU-030 Escalate

```
Role: you assist the Closed-Loop Operations Lead at OmniGrid. Use case: Follow-up Ticket Triage Assistant (AIU-OGU-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close or reassign a ticket. Reads ticket and score fields with a recorded purpose; the lead decides.

Human check: Closed-Loop Operations Lead reviews the output before any use.

## AIU-OGU-07 Late Loop Monitor (Monitor)

Owner: Closed-Loop Operations Lead (OGU-R07). Flags follow-ups that are near or past their limit.

### PR-OGU-031 Explain

```
Role: you assist the Closed-Loop Operations Lead at OmniGrid. Use case: Late Loop Monitor (AIU-OGU-07). Explain in plain words what this use case does for commercial and municipal accounts, and list what it must never do.
```

Guardrail: Never: change a limit or close a ticket. Read-only; flags go to the lead.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-OGU-032 Draft

```
Role: you assist the Closed-Loop Operations Lead at OmniGrid. Use case: Late Loop Monitor (AIU-OGU-07). Using only the approved inputs below, draft the output for rooftop-solar and EV prosumers about energy-efficiency and solar programmes. Mark anything you are unsure of.
```

Guardrail: Never: change a limit or close a ticket. Read-only; flags go to the lead.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-OGU-033 Check

```
Role: you assist the Closed-Loop Operations Lead at OmniGrid. Use case: Late Loop Monitor (AIU-OGU-07). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: change a limit or close a ticket. Read-only; flags go to the lead.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-OGU-034 Explain a result

```
Role: you assist the Closed-Loop Operations Lead at OmniGrid. Use case: Late Loop Monitor (AIU-OGU-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a limit or close a ticket. Read-only; flags go to the lead.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-OGU-035 Escalate

```
Role: you assist the Closed-Loop Operations Lead at OmniGrid. Use case: Late Loop Monitor (AIU-OGU-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a limit or close a ticket. Read-only; flags go to the lead.

Human check: Closed-Loop Operations Lead reviews the output before any use.

## AIU-OGU-08 Theme Summary Drafter (Draft)

Owner: AI Text and Theme Analysis Steward (OGU-A02). Drafts a summary of comment themes with examples and counts for an analyst to check.

### PR-OGU-036 Explain

```
Role: you assist the AI Text and Theme Analysis Steward at OmniGrid. Use case: Theme Summary Drafter (AIU-OGU-08). Explain in plain words what this use case does for residential electricity and water customers, and list what it must never do.
```

Guardrail: Never: publish a result. Uses supplied comments only; an analyst checks before use.

Human check: AI Text and Theme Analysis Steward reviews the output before any use.

### PR-OGU-037 Draft

```
Role: you assist the AI Text and Theme Analysis Steward at OmniGrid. Use case: Theme Summary Drafter (AIU-OGU-08). Using only the approved inputs below, draft the output for commercial and municipal accounts about payment-plan and assistance programmes. Mark anything you are unsure of.
```

Guardrail: Never: publish a result. Uses supplied comments only; an analyst checks before use.

Human check: AI Text and Theme Analysis Steward reviews the output before any use.

### PR-OGU-038 Check

```
Role: you assist the AI Text and Theme Analysis Steward at OmniGrid. Use case: Theme Summary Drafter (AIU-OGU-08). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: publish a result. Uses supplied comments only; an analyst checks before use.

Human check: AI Text and Theme Analysis Steward reviews the output before any use.

### PR-OGU-039 Explain a result

```
Role: you assist the AI Text and Theme Analysis Steward at OmniGrid. Use case: Theme Summary Drafter (AIU-OGU-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish a result. Uses supplied comments only; an analyst checks before use.

Human check: AI Text and Theme Analysis Steward reviews the output before any use.

### PR-OGU-040 Escalate

```
Role: you assist the AI Text and Theme Analysis Steward at OmniGrid. Use case: Theme Summary Drafter (AIU-OGU-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish a result. Uses supplied comments only; an analyst checks before use.

Human check: AI Text and Theme Analysis Steward reviews the output before any use.

## AIU-OGU-09 Driver Insight Narrator (Draft)

Owner: Insight and Analytics Lead (OGU-R06). Drafts a plain reading of score drivers, labelling scenario and measured figures.

### PR-OGU-041 Explain

```
Role: you assist the Insight and Analytics Lead at OmniGrid. Use case: Driver Insight Narrator (AIU-OGU-09). Explain in plain words what this use case does for rooftop-solar and EV prosumers, and list what it must never do.
```

Guardrail: Never: publish or change a result. Uses supplied figures only; an analyst checks before use.

Human check: Insight and Analytics Lead reviews the output before any use.

### PR-OGU-042 Draft

```
Role: you assist the Insight and Analytics Lead at OmniGrid. Use case: Driver Insight Narrator (AIU-OGU-09). Using only the approved inputs below, draft the output for residential electricity and water customers about demand-response programme enrolment. Mark anything you are unsure of.
```

Guardrail: Never: publish or change a result. Uses supplied figures only; an analyst checks before use.

Human check: Insight and Analytics Lead reviews the output before any use.

### PR-OGU-043 Check

```
Role: you assist the Insight and Analytics Lead at OmniGrid. Use case: Driver Insight Narrator (AIU-OGU-09). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: publish or change a result. Uses supplied figures only; an analyst checks before use.

Human check: Insight and Analytics Lead reviews the output before any use.

### PR-OGU-044 Explain a result

```
Role: you assist the Insight and Analytics Lead at OmniGrid. Use case: Driver Insight Narrator (AIU-OGU-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or change a result. Uses supplied figures only; an analyst checks before use.

Human check: Insight and Analytics Lead reviews the output before any use.

### PR-OGU-045 Escalate

```
Role: you assist the Insight and Analytics Lead at OmniGrid. Use case: Driver Insight Narrator (AIU-OGU-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or change a result. Uses supplied figures only; an analyst checks before use.

Human check: Insight and Analytics Lead reviews the output before any use.

## AIU-OGU-10 Frontline Action Coach (Recommend)

Owner: Frontline Team Leader (OGU-R08). Proposes an action for a team from its results, with the reason, for the leader to accept or dismiss.

### PR-OGU-046 Explain

```
Role: you assist the Frontline Team Leader at OmniGrid. Use case: Frontline Action Coach (AIU-OGU-10). Explain in plain words what this use case does for commercial and municipal accounts, and list what it must never do.
```

Guardrail: Never: assign work to a person. Suggestions only; the leader decides.

Human check: Frontline Team Leader reviews the output before any use.

### PR-OGU-047 Draft

```
Role: you assist the Frontline Team Leader at OmniGrid. Use case: Frontline Action Coach (AIU-OGU-10). Using only the approved inputs below, draft the output for rooftop-solar and EV prosumers about energy-efficiency and solar programmes. Mark anything you are unsure of.
```

Guardrail: Never: assign work to a person. Suggestions only; the leader decides.

Human check: Frontline Team Leader reviews the output before any use.

### PR-OGU-048 Check

```
Role: you assist the Frontline Team Leader at OmniGrid. Use case: Frontline Action Coach (AIU-OGU-10). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: assign work to a person. Suggestions only; the leader decides.

Human check: Frontline Team Leader reviews the output before any use.

### PR-OGU-049 Explain a result

```
Role: you assist the Frontline Team Leader at OmniGrid. Use case: Frontline Action Coach (AIU-OGU-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: assign work to a person. Suggestions only; the leader decides.

Human check: Frontline Team Leader reviews the output before any use.

### PR-OGU-050 Escalate

```
Role: you assist the Frontline Team Leader at OmniGrid. Use case: Frontline Action Coach (AIU-OGU-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: assign work to a person. Suggestions only; the leader decides.

Human check: Frontline Team Leader reviews the output before any use.

## AIU-OGU-11 Case Hand-off Checker (Monitor)

Owner: Integration Lead for Experience and Operational Data (OGU-R11). Watches response-to-case hand-offs for missing context or duplicates.

### PR-OGU-051 Explain

```
Role: you assist the Integration Lead for Experience and Operational Data at OmniGrid. Use case: Case Hand-off Checker (AIU-OGU-11). Explain in plain words what this use case does for residential electricity and water customers, and list what it must never do.
```

Guardrail: Never: edit a case. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Experience and Operational Data reviews the output before any use.

### PR-OGU-052 Draft

```
Role: you assist the Integration Lead for Experience and Operational Data at OmniGrid. Use case: Case Hand-off Checker (AIU-OGU-11). Using only the approved inputs below, draft the output for commercial and municipal accounts about payment-plan and assistance programmes. Mark anything you are unsure of.
```

Guardrail: Never: edit a case. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Experience and Operational Data reviews the output before any use.

### PR-OGU-053 Check

```
Role: you assist the Integration Lead for Experience and Operational Data at OmniGrid. Use case: Case Hand-off Checker (AIU-OGU-11). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: edit a case. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Experience and Operational Data reviews the output before any use.

### PR-OGU-054 Explain a result

```
Role: you assist the Integration Lead for Experience and Operational Data at OmniGrid. Use case: Case Hand-off Checker (AIU-OGU-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit a case. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Experience and Operational Data reviews the output before any use.

### PR-OGU-055 Escalate

```
Role: you assist the Integration Lead for Experience and Operational Data at OmniGrid. Use case: Case Hand-off Checker (AIU-OGU-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit a case. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Experience and Operational Data reviews the output before any use.

## AIU-OGU-12 Fairness and Sampling Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OGU-A05). Checks whether sampling and follow-up treat customer groups unevenly and reports findings.

### PR-OGU-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Fairness and Sampling Auditor (AIU-OGU-12). Explain in plain words what this use case does for rooftop-solar and EV prosumers, and list what it must never do.
```

Guardrail: Never: change a sample or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Fairness and Sampling Auditor (AIU-OGU-12). Using only the approved inputs below, draft the output for residential electricity and water customers about demand-response programme enrolment. Mark anything you are unsure of.
```

Guardrail: Never: change a sample or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Fairness and Sampling Auditor (AIU-OGU-12). Check the draft below against the rules in regulator-mandated customer notices that must be kept apart from marketing, and vulnerable-customer registers. List each problem with the line it affects.
```

Guardrail: Never: change a sample or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Fairness and Sampling Auditor (AIU-OGU-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a sample or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OGU-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniGrid. Use case: Fairness and Sampling Auditor (AIU-OGU-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a sample or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
