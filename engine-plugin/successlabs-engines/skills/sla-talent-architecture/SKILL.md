---
name: "sla-talent-architecture"
description: "Build a case's talent architecture: job families, grades, jobs, skills, proficiency, competencies, career paths and persona mapping. Use for the Talent architecture page and workbook or /sla-talent-architecture."
---

# sla-talent-architecture: the Talent Architecture engine

Writes `talent{}` in `case.spec.json` and the 12-sheet workbook `<case>-talent-architecture.xlsx`. It reads the spec's sector, populations, personas and (when present) use cases; it adds nothing from outside. If the user already has a talent workbook, copy its sheets, column names and id patterns first and record it in `meta.format_source`. Everything is a proposed starting taxonomy for validation workshops on a fictional enterprise, not tenant-tested.

## Sheets, in order
1. README: title, the proposed-and-fictional line, and one row per sheet with a live row-count formula.
2. Classification Framework: attribute, definition, values, owner, proposed Employee Central mapping, proposed recruiting-system use. Rows: job family, job function, job, grade and band, skill, proficiency, competency, evidence gate, hiring route.
3. Grades: 12 grades G1 to G12 in four bands (A Frontline and operational G1-G3, B Skilled and professional G4-G7, C Management G8-G10, D Executive G11-G12), with level name, scope, decision authority, indicative experience, requisition approval path. Reuse the grade ladder across cases; change wording only for sector terms.
4. Job Families (id `JF-<CASE>-NN`): about 14 = 7 sector families built from the case's populations, 5 corporate common families, 2 recruiting and AI families. Columns: id, family, origin (Sector, Corporate (common), Recruiting and AI (common)), job functions, jobs, lowest and highest grade, count of safety or regulation critical jobs. Counts are formulas or derived from Jobs, never typed.
5. Jobs (id `JC-<CASE>-NNN`): about 60 to 70 jobs, each with title, family, function, grade, band, level name, ISCO-08 group and name, safety or regulation critical (Yes or No), evidence gate, hiring route (Early careers or entry hiring, Experienced hiring, Leadership hiring with executive sponsor), requisition approval path, origin. Jobs come from the case's populations and personas first, then fill each family so every function has a job.
6. Skill Taxonomy (id `SK-<CASE>-NNN`): about 65 skills in three levels (family, domain, skill). Four families: sector technical, recruiting and talent acquisition, AI and data, core professional. Skill types: Functional, Technical, Digital, Behavioural, Regulatory or credential. Each has a description and assessment evidence.
7. Proficiency Scale: 5 levels (1 Awareness, 2 Working, 3 Proficient, 4 Advanced, 5 Expert) with description and typical evidence.
8. Competency Model (id `CP-<CASE>-NN`): about 16 competencies in clusters (leadership and business, and others), origin Common or sector, definition and a 5-level behavioural ladder.
9. Band Expectations: required level per competency for bands A to D.
10. Role Skill Matrix: for each recruiting-role and AI-driven-role persona, 3 to 5 skills with required level.
11. Job Skill Profiles: for each job, 3 to 4 skills with required level.
12. Career Paths: family, from job and grade, to job and grade, move type (Vertical (same family), Lateral with the destination named), condition ('Proposed; subject to selection, evidence gates and approval').
13. Persona Mapping: every persona id mapped to a family, job or role and grade with the mapping basis. Case-study personas that do not match a job stay unmatched with the basis 'designation to be matched to a job code in Employee Central', never forced.

## Rules
- Sector content comes from the case's populations and the sector profile (`sl-gics-sector-profiles`). Do not import another sector's jobs.
- Safety or regulation critical = Yes only where the case or sector profile gives a regulatory or safety basis. Evidence gate text is 'Yes: evidence gate owner to confirm (<gate>)' or 'No'; it names a gate, never a person.
- ISCO-08 groups are the one-digit major groups; do not invent unit codes.
- No pay, band salary, headcount or incumbent names. Grades and bands describe scope, not money.
- Every job has at least 3 skills; every skill used appears in the taxonomy; every career path endpoint is an existing job; job grade is within its family's lowest and highest.
- Never infer protected characteristics. Use no gendered or age-coded wording in titles or descriptions.
- Contradictions with the source become a Design Check beside the row.

## Method
Build by table in code so counts, links and ids are consistent: families first, then jobs, skills, profiles, paths, mapping. Show the family list and the job count per family when the user is present; unattended, proceed and state the counts. Use the `xlsx` skill for the workbook and recalculate formulas.

## Quality gates
- README counts equal row counts in every sheet.
- Every id referenced exists; no duplicate ids or job titles within a family.
- Family job counts equal the Jobs sheet; critical counts equal Yes rows.
- Every persona in the spec appears once in Persona Mapping.
- No orphan skills (a skill used by no job or role is allowed only if marked Reserve).

## Outputs
1. `talent{}` in the spec; `data/talent/*.csv`.
2. `<case>-talent-architecture.xlsx` (12 sheets plus README).
3. Viewer data and a one-paragraph summary for `sla-embed`.
4. `card_parts`: `{families: f, jobs: j, skills: s, competencies: c, paths: p}`. Do not write the card.

## Check
Run the spec check from `sla-engines`. `card_parts` counts equal the sheet row counts. Prompts for job descriptions in `sla-prompt-codex` use job codes from this section.