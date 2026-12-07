# OmniSpace AI prompt library (CRM06)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OSP-01 Journey Moment Briefer (Draft)

Owner: Journey Owner (OSP-R03). Drafts a short brief of a journey moment from approved scores and records for the owner to check.

### PR-OSP-001 Explain

```
Role: you assist the Journey Owner at OmniSpace. Use case: Journey Moment Briefer (AIU-OSP-01). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: change a measure or owner. Uses supplied records only; marks anything unsure.

Human check: Journey Owner reviews the output before any use.

### PR-OSP-002 Draft

```
Role: you assist the Journey Owner at OmniSpace. Use case: Journey Moment Briefer (AIU-OSP-01). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: change a measure or owner. Uses supplied records only; marks anything unsure.

Human check: Journey Owner reviews the output before any use.

### PR-OSP-003 Check

```
Role: you assist the Journey Owner at OmniSpace. Use case: Journey Moment Briefer (AIU-OSP-01). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: change a measure or owner. Uses supplied records only; marks anything unsure.

Human check: Journey Owner reviews the output before any use.

### PR-OSP-004 Explain a result

```
Role: you assist the Journey Owner at OmniSpace. Use case: Journey Moment Briefer (AIU-OSP-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a measure or owner. Uses supplied records only; marks anything unsure.

Human check: Journey Owner reviews the output before any use.

### PR-OSP-005 Escalate

```
Role: you assist the Journey Owner at OmniSpace. Use case: Journey Moment Briefer (AIU-OSP-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a measure or owner. Uses supplied records only; marks anything unsure.

Human check: Journey Owner reviews the output before any use.

## AIU-OSP-02 Response Link Monitor (Monitor)

Owner: Experience Data Steward (OSP-R05). Tracks responses that cannot be linked to a customer record and reports the trend.

### PR-OSP-006 Explain

```
Role: you assist the Experience Data Steward at OmniSpace. Use case: Response Link Monitor (AIU-OSP-02). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Experience Data Steward reviews the output before any use.

### PR-OSP-007 Draft

```
Role: you assist the Experience Data Steward at OmniSpace. Use case: Response Link Monitor (AIU-OSP-02). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Experience Data Steward reviews the output before any use.

### PR-OSP-008 Check

```
Role: you assist the Experience Data Steward at OmniSpace. Use case: Response Link Monitor (AIU-OSP-02). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Experience Data Steward reviews the output before any use.

### PR-OSP-009 Explain a result

```
Role: you assist the Experience Data Steward at OmniSpace. Use case: Response Link Monitor (AIU-OSP-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Experience Data Steward reviews the output before any use.

### PR-OSP-010 Escalate

```
Role: you assist the Experience Data Steward at OmniSpace. Use case: Response Link Monitor (AIU-OSP-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Experience Data Steward reviews the output before any use.

## AIU-OSP-03 Survey Wording Reviewer (Recommend)

Owner: Survey and Research Designer (OSP-R04). Flags long, leading or unclear questions with the reason, for a person to accept or change.

### PR-OSP-011 Explain

```
Role: you assist the Survey and Research Designer at OmniSpace. Use case: Survey Wording Reviewer (AIU-OSP-03). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: publish or change a survey. Suggestions only; the designer decides.

Human check: Survey and Research Designer reviews the output before any use.

### PR-OSP-012 Draft

```
Role: you assist the Survey and Research Designer at OmniSpace. Use case: Survey Wording Reviewer (AIU-OSP-03). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: publish or change a survey. Suggestions only; the designer decides.

Human check: Survey and Research Designer reviews the output before any use.

### PR-OSP-013 Check

```
Role: you assist the Survey and Research Designer at OmniSpace. Use case: Survey Wording Reviewer (AIU-OSP-03). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: publish or change a survey. Suggestions only; the designer decides.

Human check: Survey and Research Designer reviews the output before any use.

### PR-OSP-014 Explain a result

```
Role: you assist the Survey and Research Designer at OmniSpace. Use case: Survey Wording Reviewer (AIU-OSP-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or change a survey. Suggestions only; the designer decides.

Human check: Survey and Research Designer reviews the output before any use.

### PR-OSP-015 Escalate

```
Role: you assist the Survey and Research Designer at OmniSpace. Use case: Survey Wording Reviewer (AIU-OSP-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or change a survey. Suggestions only; the designer decides.

Human check: Survey and Research Designer reviews the output before any use.

## AIU-OSP-04 Survey Fatigue Monitor (Monitor)

Owner: Experience Programme Lead (OSP-R02). Flags customers surveyed more often than the rule allows across programmes.

### PR-OSP-016 Explain

```
Role: you assist the Experience Programme Lead at OmniSpace. Use case: Survey Fatigue Monitor (AIU-OSP-04). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: suppress or send an invitation. Read-only; flags go to the programme lead.

Human check: Experience Programme Lead reviews the output before any use.

### PR-OSP-017 Draft

```
Role: you assist the Experience Programme Lead at OmniSpace. Use case: Survey Fatigue Monitor (AIU-OSP-04). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: suppress or send an invitation. Read-only; flags go to the programme lead.

Human check: Experience Programme Lead reviews the output before any use.

### PR-OSP-018 Check

```
Role: you assist the Experience Programme Lead at OmniSpace. Use case: Survey Fatigue Monitor (AIU-OSP-04). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: suppress or send an invitation. Read-only; flags go to the programme lead.

Human check: Experience Programme Lead reviews the output before any use.

### PR-OSP-019 Explain a result

```
Role: you assist the Experience Programme Lead at OmniSpace. Use case: Survey Fatigue Monitor (AIU-OSP-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: suppress or send an invitation. Read-only; flags go to the programme lead.

Human check: Experience Programme Lead reviews the output before any use.

### PR-OSP-020 Escalate

```
Role: you assist the Experience Programme Lead at OmniSpace. Use case: Survey Fatigue Monitor (AIU-OSP-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: suppress or send an invitation. Read-only; flags go to the programme lead.

Human check: Experience Programme Lead reviews the output before any use.

## AIU-OSP-05 Consent Gap Checker (Monitor)

Owner: Data Protection and Compliance Officer (OSP-R12). Watches invitations that went to contacts without a recorded permission.

### PR-OSP-021 Explain

```
Role: you assist the Data Protection and Compliance Officer at OmniSpace. Use case: Consent Gap Checker (AIU-OSP-05). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: change a permission. Read-only; exceptions go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OSP-022 Draft

```
Role: you assist the Data Protection and Compliance Officer at OmniSpace. Use case: Consent Gap Checker (AIU-OSP-05). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: change a permission. Read-only; exceptions go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OSP-023 Check

```
Role: you assist the Data Protection and Compliance Officer at OmniSpace. Use case: Consent Gap Checker (AIU-OSP-05). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: change a permission. Read-only; exceptions go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OSP-024 Explain a result

```
Role: you assist the Data Protection and Compliance Officer at OmniSpace. Use case: Consent Gap Checker (AIU-OSP-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a permission. Read-only; exceptions go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OSP-025 Escalate

```
Role: you assist the Data Protection and Compliance Officer at OmniSpace. Use case: Consent Gap Checker (AIU-OSP-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a permission. Read-only; exceptions go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

## AIU-OSP-06 Follow-up Ticket Triage Assistant (Recommend)

Owner: Closed-Loop Operations Lead (OSP-R07). Suggests an owner and priority for each follow-up ticket, with the reason, for a person to accept.

### PR-OSP-026 Explain

```
Role: you assist the Closed-Loop Operations Lead at OmniSpace. Use case: Follow-up Ticket Triage Assistant (AIU-OSP-06). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: close or reassign a ticket. Reads ticket and score fields with a recorded purpose; the lead decides.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-OSP-027 Draft

```
Role: you assist the Closed-Loop Operations Lead at OmniSpace. Use case: Follow-up Ticket Triage Assistant (AIU-OSP-06). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: close or reassign a ticket. Reads ticket and score fields with a recorded purpose; the lead decides.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-OSP-028 Check

```
Role: you assist the Closed-Loop Operations Lead at OmniSpace. Use case: Follow-up Ticket Triage Assistant (AIU-OSP-06). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: close or reassign a ticket. Reads ticket and score fields with a recorded purpose; the lead decides.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-OSP-029 Explain a result

```
Role: you assist the Closed-Loop Operations Lead at OmniSpace. Use case: Follow-up Ticket Triage Assistant (AIU-OSP-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: close or reassign a ticket. Reads ticket and score fields with a recorded purpose; the lead decides.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-OSP-030 Escalate

```
Role: you assist the Closed-Loop Operations Lead at OmniSpace. Use case: Follow-up Ticket Triage Assistant (AIU-OSP-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close or reassign a ticket. Reads ticket and score fields with a recorded purpose; the lead decides.

Human check: Closed-Loop Operations Lead reviews the output before any use.

## AIU-OSP-07 Late Loop Monitor (Monitor)

Owner: Closed-Loop Operations Lead (OSP-R07). Flags follow-ups that are near or past their limit.

### PR-OSP-031 Explain

```
Role: you assist the Closed-Loop Operations Lead at OmniSpace. Use case: Late Loop Monitor (AIU-OSP-07). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: change a limit or close a ticket. Read-only; flags go to the lead.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-OSP-032 Draft

```
Role: you assist the Closed-Loop Operations Lead at OmniSpace. Use case: Late Loop Monitor (AIU-OSP-07). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: change a limit or close a ticket. Read-only; flags go to the lead.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-OSP-033 Check

```
Role: you assist the Closed-Loop Operations Lead at OmniSpace. Use case: Late Loop Monitor (AIU-OSP-07). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: change a limit or close a ticket. Read-only; flags go to the lead.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-OSP-034 Explain a result

```
Role: you assist the Closed-Loop Operations Lead at OmniSpace. Use case: Late Loop Monitor (AIU-OSP-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a limit or close a ticket. Read-only; flags go to the lead.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-OSP-035 Escalate

```
Role: you assist the Closed-Loop Operations Lead at OmniSpace. Use case: Late Loop Monitor (AIU-OSP-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a limit or close a ticket. Read-only; flags go to the lead.

Human check: Closed-Loop Operations Lead reviews the output before any use.

## AIU-OSP-08 Theme Summary Drafter (Draft)

Owner: AI Text and Theme Analysis Steward (OSP-A02). Drafts a summary of comment themes with examples and counts for an analyst to check.

### PR-OSP-036 Explain

```
Role: you assist the AI Text and Theme Analysis Steward at OmniSpace. Use case: Theme Summary Drafter (AIU-OSP-08). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: publish a result. Uses supplied comments only; an analyst checks before use.

Human check: AI Text and Theme Analysis Steward reviews the output before any use.

### PR-OSP-037 Draft

```
Role: you assist the AI Text and Theme Analysis Steward at OmniSpace. Use case: Theme Summary Drafter (AIU-OSP-08). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: publish a result. Uses supplied comments only; an analyst checks before use.

Human check: AI Text and Theme Analysis Steward reviews the output before any use.

### PR-OSP-038 Check

```
Role: you assist the AI Text and Theme Analysis Steward at OmniSpace. Use case: Theme Summary Drafter (AIU-OSP-08). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: publish a result. Uses supplied comments only; an analyst checks before use.

Human check: AI Text and Theme Analysis Steward reviews the output before any use.

### PR-OSP-039 Explain a result

```
Role: you assist the AI Text and Theme Analysis Steward at OmniSpace. Use case: Theme Summary Drafter (AIU-OSP-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish a result. Uses supplied comments only; an analyst checks before use.

Human check: AI Text and Theme Analysis Steward reviews the output before any use.

### PR-OSP-040 Escalate

```
Role: you assist the AI Text and Theme Analysis Steward at OmniSpace. Use case: Theme Summary Drafter (AIU-OSP-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish a result. Uses supplied comments only; an analyst checks before use.

Human check: AI Text and Theme Analysis Steward reviews the output before any use.

## AIU-OSP-09 Driver Insight Narrator (Draft)

Owner: Insight and Analytics Lead (OSP-R06). Drafts a plain reading of score drivers, labelling scenario and measured figures.

### PR-OSP-041 Explain

```
Role: you assist the Insight and Analytics Lead at OmniSpace. Use case: Driver Insight Narrator (AIU-OSP-09). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: publish or change a result. Uses supplied figures only; an analyst checks before use.

Human check: Insight and Analytics Lead reviews the output before any use.

### PR-OSP-042 Draft

```
Role: you assist the Insight and Analytics Lead at OmniSpace. Use case: Driver Insight Narrator (AIU-OSP-09). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: publish or change a result. Uses supplied figures only; an analyst checks before use.

Human check: Insight and Analytics Lead reviews the output before any use.

### PR-OSP-043 Check

```
Role: you assist the Insight and Analytics Lead at OmniSpace. Use case: Driver Insight Narrator (AIU-OSP-09). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: publish or change a result. Uses supplied figures only; an analyst checks before use.

Human check: Insight and Analytics Lead reviews the output before any use.

### PR-OSP-044 Explain a result

```
Role: you assist the Insight and Analytics Lead at OmniSpace. Use case: Driver Insight Narrator (AIU-OSP-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or change a result. Uses supplied figures only; an analyst checks before use.

Human check: Insight and Analytics Lead reviews the output before any use.

### PR-OSP-045 Escalate

```
Role: you assist the Insight and Analytics Lead at OmniSpace. Use case: Driver Insight Narrator (AIU-OSP-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or change a result. Uses supplied figures only; an analyst checks before use.

Human check: Insight and Analytics Lead reviews the output before any use.

## AIU-OSP-10 Frontline Action Coach (Recommend)

Owner: Frontline Team Leader (OSP-R08). Proposes an action for a team from its results, with the reason, for the leader to accept or dismiss.

### PR-OSP-046 Explain

```
Role: you assist the Frontline Team Leader at OmniSpace. Use case: Frontline Action Coach (AIU-OSP-10). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: assign work to a person. Suggestions only; the leader decides.

Human check: Frontline Team Leader reviews the output before any use.

### PR-OSP-047 Draft

```
Role: you assist the Frontline Team Leader at OmniSpace. Use case: Frontline Action Coach (AIU-OSP-10). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: assign work to a person. Suggestions only; the leader decides.

Human check: Frontline Team Leader reviews the output before any use.

### PR-OSP-048 Check

```
Role: you assist the Frontline Team Leader at OmniSpace. Use case: Frontline Action Coach (AIU-OSP-10). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: assign work to a person. Suggestions only; the leader decides.

Human check: Frontline Team Leader reviews the output before any use.

### PR-OSP-049 Explain a result

```
Role: you assist the Frontline Team Leader at OmniSpace. Use case: Frontline Action Coach (AIU-OSP-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: assign work to a person. Suggestions only; the leader decides.

Human check: Frontline Team Leader reviews the output before any use.

### PR-OSP-050 Escalate

```
Role: you assist the Frontline Team Leader at OmniSpace. Use case: Frontline Action Coach (AIU-OSP-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: assign work to a person. Suggestions only; the leader decides.

Human check: Frontline Team Leader reviews the output before any use.

## AIU-OSP-11 Case Hand-off Checker (Monitor)

Owner: Integration Lead for Experience and Operational Data (OSP-R11). Watches response-to-case hand-offs for missing context or duplicates.

### PR-OSP-051 Explain

```
Role: you assist the Integration Lead for Experience and Operational Data at OmniSpace. Use case: Case Hand-off Checker (AIU-OSP-11). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: edit a case. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Experience and Operational Data reviews the output before any use.

### PR-OSP-052 Draft

```
Role: you assist the Integration Lead for Experience and Operational Data at OmniSpace. Use case: Case Hand-off Checker (AIU-OSP-11). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: edit a case. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Experience and Operational Data reviews the output before any use.

### PR-OSP-053 Check

```
Role: you assist the Integration Lead for Experience and Operational Data at OmniSpace. Use case: Case Hand-off Checker (AIU-OSP-11). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: edit a case. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Experience and Operational Data reviews the output before any use.

### PR-OSP-054 Explain a result

```
Role: you assist the Integration Lead for Experience and Operational Data at OmniSpace. Use case: Case Hand-off Checker (AIU-OSP-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit a case. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Experience and Operational Data reviews the output before any use.

### PR-OSP-055 Escalate

```
Role: you assist the Integration Lead for Experience and Operational Data at OmniSpace. Use case: Case Hand-off Checker (AIU-OSP-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit a case. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Experience and Operational Data reviews the output before any use.

## AIU-OSP-12 Fairness and Sampling Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OSP-A05). Checks whether sampling and follow-up treat customer groups unevenly and reports findings.

### PR-OSP-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Fairness and Sampling Auditor (AIU-OSP-12). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: change a sample or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Fairness and Sampling Auditor (AIU-OSP-12). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: change a sample or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Fairness and Sampling Auditor (AIU-OSP-12). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: change a sample or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Fairness and Sampling Auditor (AIU-OSP-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a sample or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Fairness and Sampling Auditor (AIU-OSP-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a sample or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
