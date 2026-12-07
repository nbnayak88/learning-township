# OmniSpace AI prompt library (CRM09)
Illustrative baseline. Every output is reviewed by a named human. Not tenant-tested.

## AIU-OSP-01 Data Product Catalogue Assistant (Draft)

Owner: Customer Data Product Owner (OSP-R02). Drafts a plain description of a data product and its consumers from approved metadata for the owner to check.

### PR-OSP-001 Explain

```
Role: you assist the Customer Data Product Owner at OmniSpace. Use case: Data Product Catalogue Assistant (AIU-OSP-01). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: publish or change a data product. Uses supplied metadata only; marks anything unsure.

Human check: Customer Data Product Owner reviews the output before any use.

### PR-OSP-002 Draft

```
Role: you assist the Customer Data Product Owner at OmniSpace. Use case: Data Product Catalogue Assistant (AIU-OSP-01). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: publish or change a data product. Uses supplied metadata only; marks anything unsure.

Human check: Customer Data Product Owner reviews the output before any use.

### PR-OSP-003 Check

```
Role: you assist the Customer Data Product Owner at OmniSpace. Use case: Data Product Catalogue Assistant (AIU-OSP-01). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: publish or change a data product. Uses supplied metadata only; marks anything unsure.

Human check: Customer Data Product Owner reviews the output before any use.

### PR-OSP-004 Explain a result

```
Role: you assist the Customer Data Product Owner at OmniSpace. Use case: Data Product Catalogue Assistant (AIU-OSP-01). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or change a data product. Uses supplied metadata only; marks anything unsure.

Human check: Customer Data Product Owner reviews the output before any use.

### PR-OSP-005 Escalate

```
Role: you assist the Customer Data Product Owner at OmniSpace. Use case: Data Product Catalogue Assistant (AIU-OSP-01). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or change a data product. Uses supplied metadata only; marks anything unsure.

Human check: Customer Data Product Owner reviews the output before any use.

## AIU-OSP-02 Feed Health Monitor (Monitor)

Owner: Data Engineer (OSP-R03). Tracks late, failed and partial loads and reports the trend.

### PR-OSP-006 Explain

```
Role: you assist the Data Engineer at OmniSpace. Use case: Feed Health Monitor (AIU-OSP-02). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: re-run or change a load. Read-only; alerts go to the data engineer.

Human check: Data Engineer reviews the output before any use.

### PR-OSP-007 Draft

```
Role: you assist the Data Engineer at OmniSpace. Use case: Feed Health Monitor (AIU-OSP-02). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: re-run or change a load. Read-only; alerts go to the data engineer.

Human check: Data Engineer reviews the output before any use.

### PR-OSP-008 Check

```
Role: you assist the Data Engineer at OmniSpace. Use case: Feed Health Monitor (AIU-OSP-02). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: re-run or change a load. Read-only; alerts go to the data engineer.

Human check: Data Engineer reviews the output before any use.

### PR-OSP-009 Explain a result

```
Role: you assist the Data Engineer at OmniSpace. Use case: Feed Health Monitor (AIU-OSP-02). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: re-run or change a load. Read-only; alerts go to the data engineer.

Human check: Data Engineer reviews the output before any use.

### PR-OSP-010 Escalate

```
Role: you assist the Data Engineer at OmniSpace. Use case: Feed Health Monitor (AIU-OSP-02). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: re-run or change a load. Read-only; alerts go to the data engineer.

Human check: Data Engineer reviews the output before any use.

## AIU-OSP-03 Measure Definition Checker (Monitor)

Owner: Analytics Engineer and Semantic Modeller (OSP-R04). Flags two measures with the same name but different formulas, and measures with no owner.

### PR-OSP-011 Explain

```
Role: you assist the Analytics Engineer and Semantic Modeller at OmniSpace. Use case: Measure Definition Checker (AIU-OSP-03). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: change a definition. Read-only; flags go to the modeller.

Human check: Analytics Engineer and Semantic Modeller reviews the output before any use.

### PR-OSP-012 Draft

```
Role: you assist the Analytics Engineer and Semantic Modeller at OmniSpace. Use case: Measure Definition Checker (AIU-OSP-03). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: change a definition. Read-only; flags go to the modeller.

Human check: Analytics Engineer and Semantic Modeller reviews the output before any use.

### PR-OSP-013 Check

```
Role: you assist the Analytics Engineer and Semantic Modeller at OmniSpace. Use case: Measure Definition Checker (AIU-OSP-03). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: change a definition. Read-only; flags go to the modeller.

Human check: Analytics Engineer and Semantic Modeller reviews the output before any use.

### PR-OSP-014 Explain a result

```
Role: you assist the Analytics Engineer and Semantic Modeller at OmniSpace. Use case: Measure Definition Checker (AIU-OSP-03). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a definition. Read-only; flags go to the modeller.

Human check: Analytics Engineer and Semantic Modeller reviews the output before any use.

### PR-OSP-015 Escalate

```
Role: you assist the Analytics Engineer and Semantic Modeller at OmniSpace. Use case: Measure Definition Checker (AIU-OSP-03). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a definition. Read-only; flags go to the modeller.

Human check: Analytics Engineer and Semantic Modeller reviews the output before any use.

## AIU-OSP-04 Dashboard Narrative Drafter (Draft)

Owner: AI Insight Narrative Reviewer (OSP-A03). Drafts a plain reading of a dashboard, labelling scenario and measured figures, for an analyst to check.

### PR-OSP-016 Explain

```
Role: you assist the AI Insight Narrative Reviewer at OmniSpace. Use case: Dashboard Narrative Drafter (AIU-OSP-04). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: publish a narrative. Uses supplied figures only; an analyst checks before use.

Human check: AI Insight Narrative Reviewer reviews the output before any use.

### PR-OSP-017 Draft

```
Role: you assist the AI Insight Narrative Reviewer at OmniSpace. Use case: Dashboard Narrative Drafter (AIU-OSP-04). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: publish a narrative. Uses supplied figures only; an analyst checks before use.

Human check: AI Insight Narrative Reviewer reviews the output before any use.

### PR-OSP-018 Check

```
Role: you assist the AI Insight Narrative Reviewer at OmniSpace. Use case: Dashboard Narrative Drafter (AIU-OSP-04). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: publish a narrative. Uses supplied figures only; an analyst checks before use.

Human check: AI Insight Narrative Reviewer reviews the output before any use.

### PR-OSP-019 Explain a result

```
Role: you assist the AI Insight Narrative Reviewer at OmniSpace. Use case: Dashboard Narrative Drafter (AIU-OSP-04). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish a narrative. Uses supplied figures only; an analyst checks before use.

Human check: AI Insight Narrative Reviewer reviews the output before any use.

### PR-OSP-020 Escalate

```
Role: you assist the AI Insight Narrative Reviewer at OmniSpace. Use case: Dashboard Narrative Drafter (AIU-OSP-04). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish a narrative. Uses supplied figures only; an analyst checks before use.

Human check: AI Insight Narrative Reviewer reviews the output before any use.

## AIU-OSP-05 Forecast Driver Explainer (Recommend)

Owner: Planning and Forecast Analyst (OSP-R06). Suggests which drivers explain a forecast change, with the reason, for an analyst to accept.

### PR-OSP-021 Explain

```
Role: you assist the Planning and Forecast Analyst at OmniSpace. Use case: Forecast Driver Explainer (AIU-OSP-05). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: change a forecast. Suggestions only; the analyst decides.

Human check: Planning and Forecast Analyst reviews the output before any use.

### PR-OSP-022 Draft

```
Role: you assist the Planning and Forecast Analyst at OmniSpace. Use case: Forecast Driver Explainer (AIU-OSP-05). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: change a forecast. Suggestions only; the analyst decides.

Human check: Planning and Forecast Analyst reviews the output before any use.

### PR-OSP-023 Check

```
Role: you assist the Planning and Forecast Analyst at OmniSpace. Use case: Forecast Driver Explainer (AIU-OSP-05). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: change a forecast. Suggestions only; the analyst decides.

Human check: Planning and Forecast Analyst reviews the output before any use.

### PR-OSP-024 Explain a result

```
Role: you assist the Planning and Forecast Analyst at OmniSpace. Use case: Forecast Driver Explainer (AIU-OSP-05). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a forecast. Suggestions only; the analyst decides.

Human check: Planning and Forecast Analyst reviews the output before any use.

### PR-OSP-025 Escalate

```
Role: you assist the Planning and Forecast Analyst at OmniSpace. Use case: Forecast Driver Explainer (AIU-OSP-05). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a forecast. Suggestions only; the analyst decides.

Human check: Planning and Forecast Analyst reviews the output before any use.

## AIU-OSP-06 Scenario Assumption Reviewer (Monitor)

Owner: Planning and Forecast Analyst (OSP-R06). Lists the assumptions behind a scenario and flags any without a source.

### PR-OSP-026 Explain

```
Role: you assist the Planning and Forecast Analyst at OmniSpace. Use case: Scenario Assumption Reviewer (AIU-OSP-06). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: publish or change a scenario. Read-only; flags go to the analyst.

Human check: Planning and Forecast Analyst reviews the output before any use.

### PR-OSP-027 Draft

```
Role: you assist the Planning and Forecast Analyst at OmniSpace. Use case: Scenario Assumption Reviewer (AIU-OSP-06). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: publish or change a scenario. Read-only; flags go to the analyst.

Human check: Planning and Forecast Analyst reviews the output before any use.

### PR-OSP-028 Check

```
Role: you assist the Planning and Forecast Analyst at OmniSpace. Use case: Scenario Assumption Reviewer (AIU-OSP-06). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: publish or change a scenario. Read-only; flags go to the analyst.

Human check: Planning and Forecast Analyst reviews the output before any use.

### PR-OSP-029 Explain a result

```
Role: you assist the Planning and Forecast Analyst at OmniSpace. Use case: Scenario Assumption Reviewer (AIU-OSP-06). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: publish or change a scenario. Read-only; flags go to the analyst.

Human check: Planning and Forecast Analyst reviews the output before any use.

### PR-OSP-030 Escalate

```
Role: you assist the Planning and Forecast Analyst at OmniSpace. Use case: Scenario Assumption Reviewer (AIU-OSP-06). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: publish or change a scenario. Read-only; flags go to the analyst.

Human check: Planning and Forecast Analyst reviews the output before any use.

## AIU-OSP-07 Churn Risk Model Assistant (Recommend)

Owner: AI Customer Model Steward (OSP-A02). Proposes accounts at risk with the main inputs, for a person to accept or dismiss.

### PR-OSP-031 Explain

```
Role: you assist the AI Customer Model Steward at OmniSpace. Use case: Churn Risk Model Assistant (AIU-OSP-07). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: contact a customer or change a record. Uses approved features only; every score is logged.

Human check: AI Customer Model Steward reviews the output before any use.

### PR-OSP-032 Draft

```
Role: you assist the AI Customer Model Steward at OmniSpace. Use case: Churn Risk Model Assistant (AIU-OSP-07). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: contact a customer or change a record. Uses approved features only; every score is logged.

Human check: AI Customer Model Steward reviews the output before any use.

### PR-OSP-033 Check

```
Role: you assist the AI Customer Model Steward at OmniSpace. Use case: Churn Risk Model Assistant (AIU-OSP-07). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: contact a customer or change a record. Uses approved features only; every score is logged.

Human check: AI Customer Model Steward reviews the output before any use.

### PR-OSP-034 Explain a result

```
Role: you assist the AI Customer Model Steward at OmniSpace. Use case: Churn Risk Model Assistant (AIU-OSP-07). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: contact a customer or change a record. Uses approved features only; every score is logged.

Human check: AI Customer Model Steward reviews the output before any use.

### PR-OSP-035 Escalate

```
Role: you assist the AI Customer Model Steward at OmniSpace. Use case: Churn Risk Model Assistant (AIU-OSP-07). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: contact a customer or change a record. Uses approved features only; every score is logged.

Human check: AI Customer Model Steward reviews the output before any use.

## AIU-OSP-08 Model Drift Monitor (Monitor)

Owner: Machine Learning Operations Lead (OSP-R08). Watches model results against outcomes and flags drift.

### PR-OSP-036 Explain

```
Role: you assist the Machine Learning Operations Lead at OmniSpace. Use case: Model Drift Monitor (AIU-OSP-08). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: pause or retrain a model. Read-only; flags go to the operations lead.

Human check: Machine Learning Operations Lead reviews the output before any use.

### PR-OSP-037 Draft

```
Role: you assist the Machine Learning Operations Lead at OmniSpace. Use case: Model Drift Monitor (AIU-OSP-08). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: pause or retrain a model. Read-only; flags go to the operations lead.

Human check: Machine Learning Operations Lead reviews the output before any use.

### PR-OSP-038 Check

```
Role: you assist the Machine Learning Operations Lead at OmniSpace. Use case: Model Drift Monitor (AIU-OSP-08). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: pause or retrain a model. Read-only; flags go to the operations lead.

Human check: Machine Learning Operations Lead reviews the output before any use.

### PR-OSP-039 Explain a result

```
Role: you assist the Machine Learning Operations Lead at OmniSpace. Use case: Model Drift Monitor (AIU-OSP-08). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: pause or retrain a model. Read-only; flags go to the operations lead.

Human check: Machine Learning Operations Lead reviews the output before any use.

### PR-OSP-040 Escalate

```
Role: you assist the Machine Learning Operations Lead at OmniSpace. Use case: Model Drift Monitor (AIU-OSP-08). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: pause or retrain a model. Read-only; flags go to the operations lead.

Human check: Machine Learning Operations Lead reviews the output before any use.

## AIU-OSP-09 Score Activation Checker (Monitor)

Owner: Customer Process Owner for Activation (OSP-R09). Watches scores sent to operational systems for stale or paused models.

### PR-OSP-041 Explain

```
Role: you assist the Customer Process Owner for Activation at OmniSpace. Use case: Score Activation Checker (AIU-OSP-09). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: edit a score in an operational system. Read-only; flags go to the process owner.

Human check: Customer Process Owner for Activation reviews the output before any use.

### PR-OSP-042 Draft

```
Role: you assist the Customer Process Owner for Activation at OmniSpace. Use case: Score Activation Checker (AIU-OSP-09). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: edit a score in an operational system. Read-only; flags go to the process owner.

Human check: Customer Process Owner for Activation reviews the output before any use.

### PR-OSP-043 Check

```
Role: you assist the Customer Process Owner for Activation at OmniSpace. Use case: Score Activation Checker (AIU-OSP-09). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: edit a score in an operational system. Read-only; flags go to the process owner.

Human check: Customer Process Owner for Activation reviews the output before any use.

### PR-OSP-044 Explain a result

```
Role: you assist the Customer Process Owner for Activation at OmniSpace. Use case: Score Activation Checker (AIU-OSP-09). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: edit a score in an operational system. Read-only; flags go to the process owner.

Human check: Customer Process Owner for Activation reviews the output before any use.

### PR-OSP-045 Escalate

```
Role: you assist the Customer Process Owner for Activation at OmniSpace. Use case: Score Activation Checker (AIU-OSP-09). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: edit a score in an operational system. Read-only; flags go to the process owner.

Human check: Customer Process Owner for Activation reviews the output before any use.

## AIU-OSP-10 Lineage Explainer (Draft)

Owner: Data Governance and Quality Lead (OSP-R10). Drafts a plain path from a source field to a report figure for review.

### PR-OSP-046 Explain

```
Role: you assist the Data Governance and Quality Lead at OmniSpace. Use case: Lineage Explainer (AIU-OSP-10). Explain in plain words what this use case does for commercial tenants and occupiers, and list what it must never do.
```

Guardrail: Never: change a lineage record. Uses supplied lineage only; the lead reviews.

Human check: Data Governance and Quality Lead reviews the output before any use.

### PR-OSP-047 Draft

```
Role: you assist the Data Governance and Quality Lead at OmniSpace. Use case: Lineage Explainer (AIU-OSP-10). Using only the approved inputs below, draft the output for property owners and investors about tenant amenity and event programmes. Mark anything you are unsure of.
```

Guardrail: Never: change a lineage record. Uses supplied lineage only; the lead reviews.

Human check: Data Governance and Quality Lead reviews the output before any use.

### PR-OSP-048 Check

```
Role: you assist the Data Governance and Quality Lead at OmniSpace. Use case: Lineage Explainer (AIU-OSP-10). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: change a lineage record. Uses supplied lineage only; the lead reviews.

Human check: Data Governance and Quality Lead reviews the output before any use.

### PR-OSP-049 Explain a result

```
Role: you assist the Data Governance and Quality Lead at OmniSpace. Use case: Lineage Explainer (AIU-OSP-10). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a lineage record. Uses supplied lineage only; the lead reviews.

Human check: Data Governance and Quality Lead reviews the output before any use.

### PR-OSP-050 Escalate

```
Role: you assist the Data Governance and Quality Lead at OmniSpace. Use case: Lineage Explainer (AIU-OSP-10). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a lineage record. Uses supplied lineage only; the lead reviews.

Human check: Data Governance and Quality Lead reviews the output before any use.

## AIU-OSP-11 Data Quality Triage Assistant (Recommend)

Owner: AI Data Quality Steward (OSP-A04). Suggests an owner and a fix for each failed quality rule, with the reason, for a person to accept.

### PR-OSP-051 Explain

```
Role: you assist the AI Data Quality Steward at OmniSpace. Use case: Data Quality Triage Assistant (AIU-OSP-11). Explain in plain words what this use case does for prospective tenants and buyers, and list what it must never do.
```

Guardrail: Never: delete or edit data. Reads quality results with a recorded purpose; the owner decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OSP-052 Draft

```
Role: you assist the AI Data Quality Steward at OmniSpace. Use case: Data Quality Triage Assistant (AIU-OSP-11). Using only the approved inputs below, draft the output for commercial tenants and occupiers about lease renewal outreach. Mark anything you are unsure of.
```

Guardrail: Never: delete or edit data. Reads quality results with a recorded purpose; the owner decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OSP-053 Check

```
Role: you assist the AI Data Quality Steward at OmniSpace. Use case: Data Quality Triage Assistant (AIU-OSP-11). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: delete or edit data. Reads quality results with a recorded purpose; the owner decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OSP-054 Explain a result

```
Role: you assist the AI Data Quality Steward at OmniSpace. Use case: Data Quality Triage Assistant (AIU-OSP-11). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: delete or edit data. Reads quality results with a recorded purpose; the owner decides.

Human check: AI Data Quality Steward reviews the output before any use.

### PR-OSP-055 Escalate

```
Role: you assist the AI Data Quality Steward at OmniSpace. Use case: Data Quality Triage Assistant (AIU-OSP-11). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: delete or edit data. Reads quality results with a recorded purpose; the owner decides.

Human check: AI Data Quality Steward reviews the output before any use.

## AIU-OSP-12 Fairness and Feature Auditor (Monitor)

Owner: Responsible AI and Fairness Auditor (OSP-A05). Checks whether model features and scores treat customer groups unevenly and reports findings.

### PR-OSP-056 Explain

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Fairness and Feature Auditor (AIU-OSP-12). Explain in plain words what this use case does for property owners and investors, and list what it must never do.
```

Guardrail: Never: change a feature or rule. Reports to the owner; never edits models.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-057 Draft

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Fairness and Feature Auditor (AIU-OSP-12). Using only the approved inputs below, draft the output for prospective tenants and buyers about viewing and tour invitations. Mark anything you are unsure of.
```

Guardrail: Never: change a feature or rule. Reports to the owner; never edits models.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-058 Check

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Fairness and Feature Auditor (AIU-OSP-12). Check the draft below against the rules in fair-housing and anti-discrimination rules that limit targeting, and lead-consent rules by country. List each problem with the line it affects.
```

Guardrail: Never: change a feature or rule. Reports to the owner; never edits models.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-059 Explain a result

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Fairness and Feature Auditor (AIU-OSP-12). Explain this result in two short paragraphs for a business reader. Say what is measured and what is not.
```

Guardrail: Never: change a feature or rule. Reports to the owner; never edits models.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.

### PR-OSP-060 Escalate

```
Role: you assist the Responsible AI and Fairness Auditor at OmniSpace. Use case: Fairness and Feature Auditor (AIU-OSP-12). List the cases in the data below that need a human decision, with the reason for each. Do not decide them.
```

Guardrail: Never: change a feature or rule. Reports to the owner; never edits models.

Human check: Responsible AI and Fairness Auditor reviews the output before any use.
