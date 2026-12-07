# OmniVerse AI prompt library (CRM06)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVE-01 Journey Moment Briefer (Draft)

Owner: Journey Owner (OVE-R03). Drafts a short brief of a journey moment from approved scores and records for the owner to check.

### PR-OVE-001 Explain

```
Role: you assist the Journey Owner at OmniVerse. Use case: Journey Moment Briefer (AIU-OVE-01). Explain in plain words what this use case does for commercial fuel-card fleet accounts, and list what it must never do.
```

Guardrail: Never: change a measure or owner. Uses supplied records only; marks anything unsure.

Human check: Journey Owner reviews the output before any use.

### PR-OVE-002 Draft

```
Role: you assist the Journey Owner at OmniVerse. Use case: Journey Moment Briefer (AIU-OVE-01). Using only the approved inputs below, draft the output for industrial power and gas customers about fuel-card loyalty rewards. Mark anything you are unsure of.
```

Guardrail: Never: change a measure or owner. Uses supplied records only; marks anything unsure.

Human check: Journey Owner reviews the output before any use.

### PR-OVE-003 Check

```
Role: you assist the Journey Owner at OmniVerse. Use case: Journey Moment Briefer (AIU-OVE-01). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: change a measure or owner. Uses supplied records only; marks anything unsure.

Human check: Journey Owner reviews the output before any use.

### PR-OVE-004 Explain a result

```
Role: you assist the Journey Owner at OmniVerse. Use case: Journey Moment Briefer (AIU-OVE-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a measure or owner. Uses supplied records only; marks anything unsure.

Human check: Journey Owner reviews the output before any use.

### PR-OVE-005 Escalate

```
Role: you assist the Journey Owner at OmniVerse. Use case: Journey Moment Briefer (AIU-OVE-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a measure or owner. Uses supplied records only; marks anything unsure.

Human check: Journey Owner reviews the output before any use.

## AIU-OVE-02 Response Link Monitor (Monitor)

Owner: Experience Data Steward (OVE-R05). Tracks responses that cannot be linked to a customer record and reports the trend.

### PR-OVE-006 Explain

```
Role: you assist the Experience Data Steward at OmniVerse. Use case: Response Link Monitor (AIU-OVE-02). Explain in plain words what this use case does for retail energy households, and list what it must never do.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Experience Data Steward reviews the output before any use.

### PR-OVE-007 Draft

```
Role: you assist the Experience Data Steward at OmniVerse. Use case: Response Link Monitor (AIU-OVE-02). Using only the approved inputs below, draft the output for commercial fuel-card fleet accounts about EV charging subscriptions. Mark anything you are unsure of.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Experience Data Steward reviews the output before any use.

### PR-OVE-008 Check

```
Role: you assist the Experience Data Steward at OmniVerse. Use case: Response Link Monitor (AIU-OVE-02). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Experience Data Steward reviews the output before any use.

### PR-OVE-009 Explain a result

```
Role: you assist the Experience Data Steward at OmniVerse. Use case: Response Link Monitor (AIU-OVE-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Experience Data Steward reviews the output before any use.

### PR-OVE-010 Escalate

```
Role: you assist the Experience Data Steward at OmniVerse. Use case: Response Link Monitor (AIU-OVE-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: merge or delete records. Read-only; alerts go to a steward queue.

Human check: Experience Data Steward reviews the output before any use.

## AIU-OVE-03 Survey Wording Reviewer (Recommend)

Owner: Survey and Research Designer (OVE-R04). Flags long, leading or unclear questions with the reason, for a person to accept or change.

### PR-OVE-011 Explain

```
Role: you assist the Survey and Research Designer at OmniVerse. Use case: Survey Wording Reviewer (AIU-OVE-03). Explain in plain words what this use case does for industrial power and gas customers, and list what it must never do.
```

Guardrail: Never: publish or change a survey. Suggestions only; the designer decides.

Human check: Survey and Research Designer reviews the output before any use.

### PR-OVE-012 Draft

```
Role: you assist the Survey and Research Designer at OmniVerse. Use case: Survey Wording Reviewer (AIU-OVE-03). Using only the approved inputs below, draft the output for retail energy households about dual-fuel plan upgrades. Mark anything you are unsure of.
```

Guardrail: Never: publish or change a survey. Suggestions only; the designer decides.

Human check: Survey and Research Designer reviews the output before any use.

### PR-OVE-013 Check

```
Role: you assist the Survey and Research Designer at OmniVerse. Use case: Survey Wording Reviewer (AIU-OVE-03). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: publish or change a survey. Suggestions only; the designer decides.

Human check: Survey and Research Designer reviews the output before any use.

### PR-OVE-014 Explain a result

```
Role: you assist the Survey and Research Designer at OmniVerse. Use case: Survey Wording Reviewer (AIU-OVE-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or change a survey. Suggestions only; the designer decides.

Human check: Survey and Research Designer reviews the output before any use.

### PR-OVE-015 Escalate

```
Role: you assist the Survey and Research Designer at OmniVerse. Use case: Survey Wording Reviewer (AIU-OVE-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or change a survey. Suggestions only; the designer decides.

Human check: Survey and Research Designer reviews the output before any use.

## AIU-OVE-04 Survey Fatigue Monitor (Monitor)

Owner: Experience Programme Lead (OVE-R02). Flags customers surveyed more often than the rule allows across programmes.

### PR-OVE-016 Explain

```
Role: you assist the Experience Programme Lead at OmniVerse. Use case: Survey Fatigue Monitor (AIU-OVE-04). Explain in plain words what this use case does for commercial fuel-card fleet accounts, and list what it must never do.
```

Guardrail: Never: suppress or send an invitation. Read-only; flags go to the programme lead.

Human check: Experience Programme Lead reviews the output before any use.

### PR-OVE-017 Draft

```
Role: you assist the Experience Programme Lead at OmniVerse. Use case: Survey Fatigue Monitor (AIU-OVE-04). Using only the approved inputs below, draft the output for industrial power and gas customers about fuel-card loyalty rewards. Mark anything you are unsure of.
```

Guardrail: Never: suppress or send an invitation. Read-only; flags go to the programme lead.

Human check: Experience Programme Lead reviews the output before any use.

### PR-OVE-018 Check

```
Role: you assist the Experience Programme Lead at OmniVerse. Use case: Survey Fatigue Monitor (AIU-OVE-04). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: suppress or send an invitation. Read-only; flags go to the programme lead.

Human check: Experience Programme Lead reviews the output before any use.

### PR-OVE-019 Explain a result

```
Role: you assist the Experience Programme Lead at OmniVerse. Use case: Survey Fatigue Monitor (AIU-OVE-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: suppress or send an invitation. Read-only; flags go to the programme lead.

Human check: Experience Programme Lead reviews the output before any use.

### PR-OVE-020 Escalate

```
Role: you assist the Experience Programme Lead at OmniVerse. Use case: Survey Fatigue Monitor (AIU-OVE-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: suppress or send an invitation. Read-only; flags go to the programme lead.

Human check: Experience Programme Lead reviews the output before any use.

## AIU-OVE-05 Consent Gap Checker (Monitor)

Owner: Data Protection and Compliance Officer (OVE-R12). Watches invitations that went to contacts without a recorded permission.

### PR-OVE-021 Explain

```
Role: you assist the Data Protection and Compliance Officer at OmniVerse. Use case: Consent Gap Checker (AIU-OVE-05). Explain in plain words what this use case does for retail energy households, and list what it must never do.
```

Guardrail: Never: change a permission. Read-only; exceptions go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OVE-022 Draft

```
Role: you assist the Data Protection and Compliance Officer at OmniVerse. Use case: Consent Gap Checker (AIU-OVE-05). Using only the approved inputs below, draft the output for commercial fuel-card fleet accounts about EV charging subscriptions. Mark anything you are unsure of.
```

Guardrail: Never: change a permission. Read-only; exceptions go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OVE-023 Check

```
Role: you assist the Data Protection and Compliance Officer at OmniVerse. Use case: Consent Gap Checker (AIU-OVE-05). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: change a permission. Read-only; exceptions go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OVE-024 Explain a result

```
Role: you assist the Data Protection and Compliance Officer at OmniVerse. Use case: Consent Gap Checker (AIU-OVE-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a permission. Read-only; exceptions go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

### PR-OVE-025 Escalate

```
Role: you assist the Data Protection and Compliance Officer at OmniVerse. Use case: Consent Gap Checker (AIU-OVE-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a permission. Read-only; exceptions go to the compliance officer.

Human check: Data Protection and Compliance Officer reviews the output before any use.

## AIU-OVE-06 Follow-up Ticket Triage Assistant (Recommend)

Owner: Closed-Loop Operations Lead (OVE-R07). Suggests an owner and priority for each follow-up ticket, with the reason, for a person to accept.

### PR-OVE-026 Explain

```
Role: you assist the Closed-Loop Operations Lead at OmniVerse. Use case: Follow-up Ticket Triage Assistant (AIU-OVE-06). Explain in plain words what this use case does for industrial power and gas customers, and list what it must never do.
```

Guardrail: Never: close or reassign a ticket. Reads ticket and score fields with a recorded purpose; the lead decides.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-OVE-027 Draft

```
Role: you assist the Closed-Loop Operations Lead at OmniVerse. Use case: Follow-up Ticket Triage Assistant (AIU-OVE-06). Using only the approved inputs below, draft the output for retail energy households about dual-fuel plan upgrades. Mark anything you are unsure of.
```

Guardrail: Never: close or reassign a ticket. Reads ticket and score fields with a recorded purpose; the lead decides.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-OVE-028 Check

```
Role: you assist the Closed-Loop Operations Lead at OmniVerse. Use case: Follow-up Ticket Triage Assistant (AIU-OVE-06). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: close or reassign a ticket. Reads ticket and score fields with a recorded purpose; the lead decides.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-OVE-029 Explain a result

```
Role: you assist the Closed-Loop Operations Lead at OmniVerse. Use case: Follow-up Ticket Triage Assistant (AIU-OVE-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: close or reassign a ticket. Reads ticket and score fields with a recorded purpose; the lead decides.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-OVE-030 Escalate

```
Role: you assist the Closed-Loop Operations Lead at OmniVerse. Use case: Follow-up Ticket Triage Assistant (AIU-OVE-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: close or reassign a ticket. Reads ticket and score fields with a recorded purpose; the lead decides.

Human check: Closed-Loop Operations Lead reviews the output before any use.

## AIU-OVE-07 Late Loop Monitor (Monitor)

Owner: Closed-Loop Operations Lead (OVE-R07). Flags follow-ups that are near or past their limit.

### PR-OVE-031 Explain

```
Role: you assist the Closed-Loop Operations Lead at OmniVerse. Use case: Late Loop Monitor (AIU-OVE-07). Explain in plain words what this use case does for commercial fuel-card fleet accounts, and list what it must never do.
```

Guardrail: Never: change a limit or close a ticket. Read-only; flags go to the lead.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-OVE-032 Draft

```
Role: you assist the Closed-Loop Operations Lead at OmniVerse. Use case: Late Loop Monitor (AIU-OVE-07). Using only the approved inputs below, draft the output for industrial power and gas customers about fuel-card loyalty rewards. Mark anything you are unsure of.
```

Guardrail: Never: change a limit or close a ticket. Read-only; flags go to the lead.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-OVE-033 Check

```
Role: you assist the Closed-Loop Operations Lead at OmniVerse. Use case: Late Loop Monitor (AIU-OVE-07). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: change a limit or close a ticket. Read-only; flags go to the lead.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-OVE-034 Explain a result

```
Role: you assist the Closed-Loop Operations Lead at OmniVerse. Use case: Late Loop Monitor (AIU-OVE-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a limit or close a ticket. Read-only; flags go to the lead.

Human check: Closed-Loop Operations Lead reviews the output before any use.

### PR-OVE-035 Escalate

```
Role: you assist the Closed-Loop Operations Lead at OmniVerse. Use case: Late Loop Monitor (AIU-OVE-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a limit or close a ticket. Read-only; flags go to the lead.

Human check: Closed-Loop Operations Lead reviews the output before any use.

## AIU-OVE-08 Theme Summary Drafter (Draft)

Owner: AI Text and Theme Analysis Steward (OVE-A02). Drafts a summary of comment themes with examples and counts for an analyst to check.

### PR-OVE-036 Explain

```
Role: you assist the AI Text and Theme Analysis Steward at OmniVerse. Use case: Theme Summary Drafter (AIU-OVE-08). Explain in plain words what this use case does for retail energy households, and list what it must never do.
```

Guardrail: Never: publish a result. Uses supplied comments only; an analyst checks before use.

Human check: AI Text and Theme Analysis Steward reviews the output before any use.

### PR-OVE-037 Draft

```
Role: you assist the AI Text and Theme Analysis Steward at OmniVerse. Use case: Theme Summary Drafter (AIU-OVE-08). Using only the approved inputs below, draft the output for commercial fuel-card fleet accounts about EV charging subscriptions. Mark anything you are unsure of.
```

Guardrail: Never: publish a result. Uses supplied comments only; an analyst checks before use.

Human check: AI Text and Theme Analysis Steward reviews the output before any use.

### PR-OVE-038 Check

```
Role: you assist the AI Text and Theme Analysis Steward at OmniVerse. Use case: Theme Summary Drafter (AIU-OVE-08). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: publish a result. Uses supplied comments only; an analyst checks before use.

Human check: AI Text and Theme Analysis Steward reviews the output before any use.

### PR-OVE-039 Explain a result

```
Role: you assist the AI Text and Theme Analysis Steward at OmniVerse. Use case: Theme Summary Drafter (AIU-OVE-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish a result. Uses supplied comments only; an analyst checks before use.

Human check: AI Text and Theme Analysis Steward reviews the output before any use.

### PR-OVE-040 Escalate

```
Role: you assist the AI Text and Theme Analysis Steward at OmniVerse. Use case: Theme Summary Drafter (AIU-OVE-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish a result. Uses supplied comments only; an analyst checks before use.

Human check: AI Text and Theme Analysis Steward reviews the output before any use.

## AIU-OVE-09 Driver Insight Narrator (Draft)

Owner: Insight and Analytics Lead (OVE-R06). Drafts a plain reading of score drivers, labelling scenario and measured figures.

### PR-OVE-041 Explain

```
Role: you assist the Insight and Analytics Lead at OmniVerse. Use case: Driver Insight Narrator (AIU-OVE-09). Explain in plain words what this use case does for industrial power and gas customers, and list what it must never do.
```

Guardrail: Never: publish or change a result. Uses supplied figures only; an analyst checks before use.

Human check: Insight and Analytics Lead reviews the output before any use.

### PR-OVE-042 Draft

```
Role: you assist the Insight and Analytics Lead at OmniVerse. Use case: Driver Insight Narrator (AIU-OVE-09). Using only the approved inputs below, draft the output for retail energy households about dual-fuel plan upgrades. Mark anything you are unsure of.
```

Guardrail: Never: publish or change a result. Uses supplied figures only; an analyst checks before use.

Human check: Insight and Analytics Lead reviews the output before any use.

### PR-OVE-043 Check

```
Role: you assist the Insight and Analytics Lead at OmniVerse. Use case: Driver Insight Narrator (AIU-OVE-09). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: publish or change a result. Uses supplied figures only; an analyst checks before use.

Human check: Insight and Analytics Lead reviews the output before any use.

### PR-OVE-044 Explain a result

```
Role: you assist the Insight and Analytics Lead at OmniVerse. Use case: Driver Insight Narrator (AIU-OVE-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or change a result. Uses supplied figures only; an analyst checks before use.

Human check: Insight and Analytics Lead reviews the output before any use.

### PR-OVE-045 Escalate

```
Role: you assist the Insight and Analytics Lead at OmniVerse. Use case: Driver Insight Narrator (AIU-OVE-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or change a result. Uses supplied figures only; an analyst checks before use.

Human check: Insight and Analytics Lead reviews the output before any use.

## AIU-OVE-10 Frontline Action Coach (Recommend)

Owner: Frontline Team Leader (OVE-R08). Proposes an action for a team from its results, with the reason, for the leader to accept or dismiss.

### PR-OVE-046 Explain

```
Role: you assist the Frontline Team Leader at OmniVerse. Use case: Frontline Action Coach (AIU-OVE-10). Explain in plain words what this use case does for commercial fuel-card fleet accounts, and list what it must never do.
```

Guardrail: Never: assign work to a person. Suggestions only; the leader decides.

Human check: Frontline Team Leader reviews the output before any use.

### PR-OVE-047 Draft

```
Role: you assist the Frontline Team Leader at OmniVerse. Use case: Frontline Action Coach (AIU-OVE-10). Using only the approved inputs below, draft the output for industrial power and gas customers about fuel-card loyalty rewards. Mark anything you are unsure of.
```

Guardrail: Never: assign work to a person. Suggestions only; the leader decides.

Human check: Frontline Team Leader reviews the output before any use.

### PR-OVE-048 Check

```
Role: you assist the Frontline Team Leader at OmniVerse. Use case: Frontline Action Coach (AIU-OVE-10). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: assign work to a person. Suggestions only; the leader decides.

Human check: Frontline Team Leader reviews the output before any use.

### PR-OVE-049 Explain a result

```
Role: you assist the Frontline Team Leader at OmniVerse. Use case: Frontline Action Coach (AIU-OVE-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: assign work to a person. Suggestions only; the leader decides.

Human check: Frontline Team Leader reviews the output before any use.

### PR-OVE-050 Escalate

```
Role: you assist the Frontline Team Leader at OmniVerse. Use case: Frontline Action Coach (AIU-OVE-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: assign work to a person. Suggestions only; the leader decides.

Human check: Frontline Team Leader reviews the output before any use.

## AIU-OVE-11 Case Hand-off Checker (Monitor)

Owner: Integration Lead for Experience and Operational Data (OVE-R11). Watches response-to-case hand-offs for missing context or duplicates.

### PR-OVE-051 Explain

```
Role: you assist the Integration Lead for Experience and Operational Data at OmniVerse. Use case: Case Hand-off Checker (AIU-OVE-11). Explain in plain words what this use case does for retail energy households, and list what it must never do.
```

Guardrail: Never: edit a case. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Experience and Operational Data reviews the output before any use.

### PR-OVE-052 Draft

```
Role: you assist the Integration Lead for Experience and Operational Data at OmniVerse. Use case: Case Hand-off Checker (AIU-OVE-11). Using only the approved inputs below, draft the output for commercial fuel-card fleet accounts about EV charging subscriptions. Mark anything you are unsure of.
```

Guardrail: Never: edit a case. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Experience and Operational Data reviews the output before any use.

### PR-OVE-053 Check

```
Role: you assist the Integration Lead for Experience and Operational Data at OmniVerse. Use case: Case Hand-off Checker (AIU-OVE-11). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: edit a case. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Experience and Operational Data reviews the output before any use.

### PR-OVE-054 Explain a result

```
Role: you assist the Integration Lead for Experience and Operational Data at OmniVerse. Use case: Case Hand-off Checker (AIU-OVE-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit a case. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Experience and Operational Data reviews the output before any use.

### PR-OVE-055 Escalate

```
Role: you assist the Integration Lead for Experience and Operational Data at OmniVerse. Use case: Case Hand-off Checker (AIU-OVE-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit a case. Read-only; exceptions go to the integration lead.

Human check: Integration Lead for Experience and Operational Data reviews the output before any use.

## AIU-OVE-12 Fairness and Sampling Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OVE-A05). Checks whether sampling and follow-up treat customer groups unevenly and reports findings.

### PR-OVE-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Fairness and Sampling Auditor (AIU-OVE-12). Explain in plain words what this use case does for industrial power and gas customers, and list what it must never do.
```

Guardrail: Never: change a sample or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Fairness and Sampling Auditor (AIU-OVE-12). Using only the approved inputs below, draft the output for retail energy households about dual-fuel plan upgrades. Mark anything you are unsure of.
```

Guardrail: Never: change a sample or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Fairness and Sampling Auditor (AIU-OVE-12). Check the draft below against the rules in affordability and vulnerable-customer protection rules, and consent for smart-meter data use. List each problem with the line it affects.
```

Guardrail: Never: change a sample or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Fairness and Sampling Auditor (AIU-OVE-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a sample or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVE-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVerse. Use case: Fairness and Sampling Auditor (AIU-OVE-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a sample or rule. Reports to the owner; never edits rules.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
