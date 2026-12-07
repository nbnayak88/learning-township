# OmniVibe AI prompt library (CRM09)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OVC-01 Data Product Catalogue Assistant (Draft)

Owner: Customer Data Product Owner (OVC-R02). Drafts a plain description of a data product and its consumers from approved metadata for the owner to check.

### PR-OVC-001 Explain

```
Role: you assist the Customer Data Product Owner at OmniVibe. Use case: Data Product Catalogue Assistant (AIU-OVC-01). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: publish or change a data product. Uses supplied metadata only; marks anything unsure.

Human check: Customer Data Product Owner reviews the output before any use.

### PR-OVC-002 Draft

```
Role: you assist the Customer Data Product Owner at OmniVibe. Use case: Data Product Catalogue Assistant (AIU-OVC-01). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: publish or change a data product. Uses supplied metadata only; marks anything unsure.

Human check: Customer Data Product Owner reviews the output before any use.

### PR-OVC-003 Check

```
Role: you assist the Customer Data Product Owner at OmniVibe. Use case: Data Product Catalogue Assistant (AIU-OVC-01). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: publish or change a data product. Uses supplied metadata only; marks anything unsure.

Human check: Customer Data Product Owner reviews the output before any use.

### PR-OVC-004 Explain a result

```
Role: you assist the Customer Data Product Owner at OmniVibe. Use case: Data Product Catalogue Assistant (AIU-OVC-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or change a data product. Uses supplied metadata only; marks anything unsure.

Human check: Customer Data Product Owner reviews the output before any use.

### PR-OVC-005 Escalate

```
Role: you assist the Customer Data Product Owner at OmniVibe. Use case: Data Product Catalogue Assistant (AIU-OVC-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or change a data product. Uses supplied metadata only; marks anything unsure.

Human check: Customer Data Product Owner reviews the output before any use.

## AIU-OVC-02 Feed Health Monitor (Monitor)

Owner: Data Engineer (OVC-R03). Tracks late, failed and partial loads and reports the trend.

### PR-OVC-006 Explain

```
Role: you assist the Data Engineer at OmniVibe. Use case: Feed Health Monitor (AIU-OVC-02). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: re-run or change a load. Read-only; alerts go to the data engineer.

Human check: Data Engineer reviews the output before any use.

### PR-OVC-007 Draft

```
Role: you assist the Data Engineer at OmniVibe. Use case: Feed Health Monitor (AIU-OVC-02). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: re-run or change a load. Read-only; alerts go to the data engineer.

Human check: Data Engineer reviews the output before any use.

### PR-OVC-008 Check

```
Role: you assist the Data Engineer at OmniVibe. Use case: Feed Health Monitor (AIU-OVC-02). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: re-run or change a load. Read-only; alerts go to the data engineer.

Human check: Data Engineer reviews the output before any use.

### PR-OVC-009 Explain a result

```
Role: you assist the Data Engineer at OmniVibe. Use case: Feed Health Monitor (AIU-OVC-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: re-run or change a load. Read-only; alerts go to the data engineer.

Human check: Data Engineer reviews the output before any use.

### PR-OVC-010 Escalate

```
Role: you assist the Data Engineer at OmniVibe. Use case: Feed Health Monitor (AIU-OVC-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: re-run or change a load. Read-only; alerts go to the data engineer.

Human check: Data Engineer reviews the output before any use.

## AIU-OVC-03 Measure Definition Checker (Monitor)

Owner: Analytics Engineer and Semantic Modeller (OVC-R04). Flags two measures with the same name but different formulas, and measures with no owner.

### PR-OVC-011 Explain

```
Role: you assist the Analytics Engineer and Semantic Modeller at OmniVibe. Use case: Measure Definition Checker (AIU-OVC-03). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: change a definition. Read-only; flags go to the modeller.

Human check: Analytics Engineer and Semantic Modeller reviews the output before any use.

### PR-OVC-012 Draft

```
Role: you assist the Analytics Engineer and Semantic Modeller at OmniVibe. Use case: Measure Definition Checker (AIU-OVC-03). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: change a definition. Read-only; flags go to the modeller.

Human check: Analytics Engineer and Semantic Modeller reviews the output before any use.

### PR-OVC-013 Check

```
Role: you assist the Analytics Engineer and Semantic Modeller at OmniVibe. Use case: Measure Definition Checker (AIU-OVC-03). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: change a definition. Read-only; flags go to the modeller.

Human check: Analytics Engineer and Semantic Modeller reviews the output before any use.

### PR-OVC-014 Explain a result

```
Role: you assist the Analytics Engineer and Semantic Modeller at OmniVibe. Use case: Measure Definition Checker (AIU-OVC-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a definition. Read-only; flags go to the modeller.

Human check: Analytics Engineer and Semantic Modeller reviews the output before any use.

### PR-OVC-015 Escalate

```
Role: you assist the Analytics Engineer and Semantic Modeller at OmniVibe. Use case: Measure Definition Checker (AIU-OVC-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a definition. Read-only; flags go to the modeller.

Human check: Analytics Engineer and Semantic Modeller reviews the output before any use.

## AIU-OVC-04 Dashboard Narrative Drafter (Draft)

Owner: AI Insight Narrative Reviewer (OVC-A03). Drafts a plain reading of a dashboard, labelling scenario and measured figures, for an analyst to check.

### PR-OVC-016 Explain

```
Role: you assist the AI Insight Narrative Reviewer at OmniVibe. Use case: Dashboard Narrative Drafter (AIU-OVC-04). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: publish a narrative. Uses supplied figures only; an analyst checks before use.

Human check: AI Insight Narrative Reviewer reviews the output before any use.

### PR-OVC-017 Draft

```
Role: you assist the AI Insight Narrative Reviewer at OmniVibe. Use case: Dashboard Narrative Drafter (AIU-OVC-04). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: publish a narrative. Uses supplied figures only; an analyst checks before use.

Human check: AI Insight Narrative Reviewer reviews the output before any use.

### PR-OVC-018 Check

```
Role: you assist the AI Insight Narrative Reviewer at OmniVibe. Use case: Dashboard Narrative Drafter (AIU-OVC-04). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: publish a narrative. Uses supplied figures only; an analyst checks before use.

Human check: AI Insight Narrative Reviewer reviews the output before any use.

### PR-OVC-019 Explain a result

```
Role: you assist the AI Insight Narrative Reviewer at OmniVibe. Use case: Dashboard Narrative Drafter (AIU-OVC-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish a narrative. Uses supplied figures only; an analyst checks before use.

Human check: AI Insight Narrative Reviewer reviews the output before any use.

### PR-OVC-020 Escalate

```
Role: you assist the AI Insight Narrative Reviewer at OmniVibe. Use case: Dashboard Narrative Drafter (AIU-OVC-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish a narrative. Uses supplied figures only; an analyst checks before use.

Human check: AI Insight Narrative Reviewer reviews the output before any use.

## AIU-OVC-05 Forecast Driver Explainer (Recommend)

Owner: Planning and Forecast Analyst (OVC-R06). Suggests which drivers explain a forecast change, with the reason, for an analyst to accept.

### PR-OVC-021 Explain

```
Role: you assist the Planning and Forecast Analyst at OmniVibe. Use case: Forecast Driver Explainer (AIU-OVC-05). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: change a forecast. Suggestions only; the analyst decides.

Human check: Planning and Forecast Analyst reviews the output before any use.

### PR-OVC-022 Draft

```
Role: you assist the Planning and Forecast Analyst at OmniVibe. Use case: Forecast Driver Explainer (AIU-OVC-05). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: change a forecast. Suggestions only; the analyst decides.

Human check: Planning and Forecast Analyst reviews the output before any use.

### PR-OVC-023 Check

```
Role: you assist the Planning and Forecast Analyst at OmniVibe. Use case: Forecast Driver Explainer (AIU-OVC-05). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: change a forecast. Suggestions only; the analyst decides.

Human check: Planning and Forecast Analyst reviews the output before any use.

### PR-OVC-024 Explain a result

```
Role: you assist the Planning and Forecast Analyst at OmniVibe. Use case: Forecast Driver Explainer (AIU-OVC-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a forecast. Suggestions only; the analyst decides.

Human check: Planning and Forecast Analyst reviews the output before any use.

### PR-OVC-025 Escalate

```
Role: you assist the Planning and Forecast Analyst at OmniVibe. Use case: Forecast Driver Explainer (AIU-OVC-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a forecast. Suggestions only; the analyst decides.

Human check: Planning and Forecast Analyst reviews the output before any use.

## AIU-OVC-06 Scenario Assumption Reviewer (Monitor)

Owner: Planning and Forecast Analyst (OVC-R06). Lists the assumptions behind a scenario and flags any without a source.

### PR-OVC-026 Explain

```
Role: you assist the Planning and Forecast Analyst at OmniVibe. Use case: Scenario Assumption Reviewer (AIU-OVC-06). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: publish or change a scenario. Read-only; flags go to the analyst.

Human check: Planning and Forecast Analyst reviews the output before any use.

### PR-OVC-027 Draft

```
Role: you assist the Planning and Forecast Analyst at OmniVibe. Use case: Scenario Assumption Reviewer (AIU-OVC-06). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: publish or change a scenario. Read-only; flags go to the analyst.

Human check: Planning and Forecast Analyst reviews the output before any use.

### PR-OVC-028 Check

```
Role: you assist the Planning and Forecast Analyst at OmniVibe. Use case: Scenario Assumption Reviewer (AIU-OVC-06). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: publish or change a scenario. Read-only; flags go to the analyst.

Human check: Planning and Forecast Analyst reviews the output before any use.

### PR-OVC-029 Explain a result

```
Role: you assist the Planning and Forecast Analyst at OmniVibe. Use case: Scenario Assumption Reviewer (AIU-OVC-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or change a scenario. Read-only; flags go to the analyst.

Human check: Planning and Forecast Analyst reviews the output before any use.

### PR-OVC-030 Escalate

```
Role: you assist the Planning and Forecast Analyst at OmniVibe. Use case: Scenario Assumption Reviewer (AIU-OVC-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or change a scenario. Read-only; flags go to the analyst.

Human check: Planning and Forecast Analyst reviews the output before any use.

## AIU-OVC-07 Churn Risk Model Assistant (Recommend)

Owner: AI Customer Model Steward (OVC-A02). Proposes accounts at risk with the main inputs, for a person to accept or dismiss.

### PR-OVC-031 Explain

```
Role: you assist the AI Customer Model Steward at OmniVibe. Use case: Churn Risk Model Assistant (AIU-OVC-07). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: contact a customer or change a record. Uses approved features only; every score is logged.

Human check: AI Customer Model Steward reviews the output before any use.

### PR-OVC-032 Draft

```
Role: you assist the AI Customer Model Steward at OmniVibe. Use case: Churn Risk Model Assistant (AIU-OVC-07). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: contact a customer or change a record. Uses approved features only; every score is logged.

Human check: AI Customer Model Steward reviews the output before any use.

### PR-OVC-033 Check

```
Role: you assist the AI Customer Model Steward at OmniVibe. Use case: Churn Risk Model Assistant (AIU-OVC-07). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: contact a customer or change a record. Uses approved features only; every score is logged.

Human check: AI Customer Model Steward reviews the output before any use.

### PR-OVC-034 Explain a result

```
Role: you assist the AI Customer Model Steward at OmniVibe. Use case: Churn Risk Model Assistant (AIU-OVC-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: contact a customer or change a record. Uses approved features only; every score is logged.

Human check: AI Customer Model Steward reviews the output before any use.

### PR-OVC-035 Escalate

```
Role: you assist the AI Customer Model Steward at OmniVibe. Use case: Churn Risk Model Assistant (AIU-OVC-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact a customer or change a record. Uses approved features only; every score is logged.

Human check: AI Customer Model Steward reviews the output before any use.

## AIU-OVC-08 Model Drift Monitor (Monitor)

Owner: Machine Learning Operations Lead (OVC-R08). Watches model results against outcomes and flags drift.

### PR-OVC-036 Explain

```
Role: you assist the Machine Learning Operations Lead at OmniVibe. Use case: Model Drift Monitor (AIU-OVC-08). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: pause or retrain a model. Read-only; flags go to the operations lead.

Human check: Machine Learning Operations Lead reviews the output before any use.

### PR-OVC-037 Draft

```
Role: you assist the Machine Learning Operations Lead at OmniVibe. Use case: Model Drift Monitor (AIU-OVC-08). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: pause or retrain a model. Read-only; flags go to the operations lead.

Human check: Machine Learning Operations Lead reviews the output before any use.

### PR-OVC-038 Check

```
Role: you assist the Machine Learning Operations Lead at OmniVibe. Use case: Model Drift Monitor (AIU-OVC-08). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: pause or retrain a model. Read-only; flags go to the operations lead.

Human check: Machine Learning Operations Lead reviews the output before any use.

### PR-OVC-039 Explain a result

```
Role: you assist the Machine Learning Operations Lead at OmniVibe. Use case: Model Drift Monitor (AIU-OVC-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: pause or retrain a model. Read-only; flags go to the operations lead.

Human check: Machine Learning Operations Lead reviews the output before any use.

### PR-OVC-040 Escalate

```
Role: you assist the Machine Learning Operations Lead at OmniVibe. Use case: Model Drift Monitor (AIU-OVC-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: pause or retrain a model. Read-only; flags go to the operations lead.

Human check: Machine Learning Operations Lead reviews the output before any use.

## AIU-OVC-09 Score Activation Checker (Monitor)

Owner: Customer Process Owner for Activation (OVC-R09). Watches scores sent to operational systems for stale or paused models.

### PR-OVC-041 Explain

```
Role: you assist the Customer Process Owner for Activation at OmniVibe. Use case: Score Activation Checker (AIU-OVC-09). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: edit a score in an operational system. Read-only; flags go to the process owner.

Human check: Customer Process Owner for Activation reviews the output before any use.

### PR-OVC-042 Draft

```
Role: you assist the Customer Process Owner for Activation at OmniVibe. Use case: Score Activation Checker (AIU-OVC-09). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: edit a score in an operational system. Read-only; flags go to the process owner.

Human check: Customer Process Owner for Activation reviews the output before any use.

### PR-OVC-043 Check

```
Role: you assist the Customer Process Owner for Activation at OmniVibe. Use case: Score Activation Checker (AIU-OVC-09). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: edit a score in an operational system. Read-only; flags go to the process owner.

Human check: Customer Process Owner for Activation reviews the output before any use.

### PR-OVC-044 Explain a result

```
Role: you assist the Customer Process Owner for Activation at OmniVibe. Use case: Score Activation Checker (AIU-OVC-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit a score in an operational system. Read-only; flags go to the process owner.

Human check: Customer Process Owner for Activation reviews the output before any use.

### PR-OVC-045 Escalate

```
Role: you assist the Customer Process Owner for Activation at OmniVibe. Use case: Score Activation Checker (AIU-OVC-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit a score in an operational system. Read-only; flags go to the process owner.

Human check: Customer Process Owner for Activation reviews the output before any use.

## AIU-OVC-10 Lineage Explainer (Draft)

Owner: Data Governance and Quality Lead (OVC-R10). Drafts a plain path from a source field to a report figure for review.

### PR-OVC-046 Explain

```
Role: you assist the Data Governance and Quality Lead at OmniVibe. Use case: Lineage Explainer (AIU-OVC-10). Explain in plain words what this use case does for first-time online shoppers, and list what it must never do.
```

Guardrail: Never: change a lineage record. Uses supplied lineage only; the lead reviews.

Human check: Data Governance and Quality Lead reviews the output before any use.

### PR-OVC-047 Draft

```
Role: you assist the Data Governance and Quality Lead at OmniVibe. Use case: Lineage Explainer (AIU-OVC-10). Using only the approved inputs below, draft the output for marketplace sellers and gift buyers about abandoned-basket reminders. Mark anything you are unsure of.
```

Guardrail: Never: change a lineage record. Uses supplied lineage only; the lead reviews.

Human check: Data Governance and Quality Lead reviews the output before any use.

### PR-OVC-048 Check

```
Role: you assist the Data Governance and Quality Lead at OmniVibe. Use case: Lineage Explainer (AIU-OVC-10). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: change a lineage record. Uses supplied lineage only; the lead reviews.

Human check: Data Governance and Quality Lead reviews the output before any use.

### PR-OVC-049 Explain a result

```
Role: you assist the Data Governance and Quality Lead at OmniVibe. Use case: Lineage Explainer (AIU-OVC-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a lineage record. Uses supplied lineage only; the lead reviews.

Human check: Data Governance and Quality Lead reviews the output before any use.

### PR-OVC-050 Escalate

```
Role: you assist the Data Governance and Quality Lead at OmniVibe. Use case: Lineage Explainer (AIU-OVC-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a lineage record. Uses supplied lineage only; the lead reviews.

Human check: Data Governance and Quality Lead reviews the output before any use.

## AIU-OVC-11 Data Quality Triage Assistant (Recommend)

Owner: AI Data Quality Steward (OVC-A04). Suggests an owner and a fix for each failed quality rule, with the reason, for a person to accept.

### PR-OVC-051 Explain

```
Role: you assist the AI Data Quality Steward at OmniVibe. Use case: Data Quality Triage Assistant (AIU-OVC-11). Explain in plain words what this use case does for loyalty members across fashion, beauty and home, and list what it must never do.
```

Guardrail: Never: delete or edit data. Reads quality results with a recorded purpose; the owner decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OVC-052 Draft

```
Role: you assist the AI Data Quality Steward at OmniVibe. Use case: Data Quality Triage Assistant (AIU-OVC-11). Using only the approved inputs below, draft the output for first-time online shoppers about membership tier benefits. Mark anything you are unsure of.
```

Guardrail: Never: delete or edit data. Reads quality results with a recorded purpose; the owner decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OVC-053 Check

```
Role: you assist the AI Data Quality Steward at OmniVibe. Use case: Data Quality Triage Assistant (AIU-OVC-11). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: delete or edit data. Reads quality results with a recorded purpose; the owner decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OVC-054 Explain a result

```
Role: you assist the AI Data Quality Steward at OmniVibe. Use case: Data Quality Triage Assistant (AIU-OVC-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: delete or edit data. Reads quality results with a recorded purpose; the owner decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OVC-055 Escalate

```
Role: you assist the AI Data Quality Steward at OmniVibe. Use case: Data Quality Triage Assistant (AIU-OVC-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: delete or edit data. Reads quality results with a recorded purpose; the owner decides.

Human check: AI Data Quality Steward reviews the output before any use.

## AIU-OVC-12 Fairness and Feature Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OVC-A05). Checks whether model features and scores treat customer groups unevenly and reports findings.

### PR-OVC-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Feature Auditor (AIU-OVC-12). Explain in plain words what this use case does for marketplace sellers and gift buyers, and list what it must never do.
```

Guardrail: Never: change a feature or rule. Reports to the owner; never edits models.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Feature Auditor (AIU-OVC-12). Using only the approved inputs below, draft the output for loyalty members across fashion, beauty and home about seasonal collection previews. Mark anything you are unsure of.
```

Guardrail: Never: change a feature or rule. Reports to the owner; never edits models.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Feature Auditor (AIU-OVC-12). Check the draft below against the rules in SMS and email consent rules by country, and the limits on message frequency. List each problem with the line it affects.
```

Guardrail: Never: change a feature or rule. Reports to the owner; never edits models.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Feature Auditor (AIU-OVC-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a feature or rule. Reports to the owner; never edits models.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OVC-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniVibe. Use case: Fairness and Feature Auditor (AIU-OVC-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a feature or rule. Reports to the owner; never edits models.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
