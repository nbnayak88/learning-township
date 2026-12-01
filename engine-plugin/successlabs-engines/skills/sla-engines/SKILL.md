---
name: "sla-engines"
description: "SuccessLabs engine conductor: Case Spec contract, engine registry and site-build picker. Use when building any SuccessLabs site, case page or pack, or when asked which engines to include."
---

# sla-engines: the conductor

Every SuccessLabs site or case pack is built from engines. An engine is one skill that renders one kind of output from a single shared Case Spec. This skill owns the spec, the registry, the picker and the run order. It never builds content itself: it asks what is wanted, then calls the engines.

## Core idea (no repetition)
- One `case.spec.json` per case. Engines read it and write back only their own section.
- Every artifact is generated once. A manifest records a hash per artifact; an engine whose inputs have not changed is skipped.
- Do not rebuild what an existing skill already does. Call it by name (reuse map below).
- Counts (requirements, personas, tests, prompts, skills) are always derived from the spec, never typed in.

## Case Spec (top-level keys)
- `meta`: slug, title, footer line (exact bootcamp line from /sla-ppt catalogue), sector, product, fictional company (Omni* family), `synthetic: true`, `lime12` {sector, domain, stream}.
- `story`, `personas[]`, `requirements[]`, `stories[]`, `tests[]`, `usecases[]`, `prompts[]`, `skills[]`, `talent{}`, `decisions[]`, `manifest{}`.
- ID chain: requirement -> story -> test -> use case -> prompt -> skill. The case code (for example OVE for OmniVerse, OMF for OmniForge) is set once in `meta.case_code`, copied from the case's existing files if any, and never derived again per file. Id patterns are set per case in `meta.id_patterns` (for example `OVE-BR-NNN` for requirements and `AIU-OVE-NN` for use cases); defaults are `REQ-###, US-###, TC-###, UC-##, PR-###, SK-##`. Every child holds its parent's id. An orphan fails validation.
- Each requirement: id, persona_id, stage, title, description, priority (Must/Should/Could), verify (Inspection, Test, Walkthrough, Demonstration or Analysis), source_ref, label (Source or Illustrative).
- Personas carry a group (for example case-study, recruiting, AI-driven) and the source's own ids.

## Registry (21 engines)
Site types: case, launch, course, community, bizos. D = ticked by default, o = optional, - = not offered.

| Engine skill | Requires | case | launch | course | community | bizos |
|---|---|---|---|---|---|---|
| sla-case-story | analysis | D | - | - | - | - |
| sla-case-requirements | analysis | D | - | - | - | - |
| sla-case-stories-tests | requirements | D | - | - | - | - |
| sla-case-usecases | requirements | D | - | - | - | o |
| sla-prompt-codex | usecases (case, bizos) or course outline (course) | D | - | D | - | o |
| sla-skill-foundry | usecases (or ai_integration use cases) | D | - | - | - | o |
| sla-talent-architecture | personas | D | - | o | - | - |
| sla-authority | - | o | D | - | D | - |
| sla-ads | conversion (offer and landing) | - | D | - | - | - |
| sla-webinar | - | - | D | o | o | - |
| sla-conversion | - | - | D | - | o | o |
| sla-revenue | - | - | D | - | D | D |
| sla-community | - | - | - | - | D | - |
| sla-relationship | community | - | - | - | D | - |
| sla-collaboration | - | - | - | - | D | D |
| sla-customer-intel | - | - | - | - | D | D |
| sla-learning | - | - | - | D | o | - |
| sla-finance | - | - | - | - | - | D |
| sla-ai-integration | - | o | - | - | - | D |
| sla-ai-workforce | skill-foundry | - | - | - | - | D |
| sla-leadership | - | - | - | - | D | D |

All 21 engines are built. If a registry row ever points to a skill that is not installed, show it as 'planned' in the picker and skip it.

## Reuse map (never rebuilt)
Case analysis: sl-case-analyzer. Architecture: utility-hldd-solarch, discover-solution-vision, design-solution-document. Fit-Gap: sl-solution-fitgap. Activate plan: sl-activate-implementation. Workbook: xlsx. Deck: sla-ppt (case-deck mode). Doc: docx. Site pages: sla-site. Tests: validate-test-script-pack. Sector: sl-gics-sector-profiles. LIME 12 is a lookup in meta, not a skill. Sales funnel: sales-autopilot skills.

## The picker (ask, do not assume)
When a site or pack is requested, ask at most two questions with AskUserQuestion:
1. Site type: Case, Launch, Course, Community or BizOS. This pre-ticks that column of the registry.
2. Adjust (multi-select): the pre-ticked engines plus the optional ones. Give each a one-line reason, e.g. 'Ads: not ticked, this is a case site; add if you want paid promotion'.
Then: add required engines automatically and say so; list every skipped engine once as 'not applicable here'; build only chosen engines and only their cards. If the user is not there to answer (unattended), use the site type's defaults and state that choice at the top.

## Run order
1. Settle source material and site type (picker).
2. Create or load `case.spec.json`; run the spec check below.
3. Run engines in dependency order. After each, update the manifest and re-run the check.
4. Hand the spec and artifacts to `sla-embed` (viewers and cards), then to `sla-site` for page styling. Composite cards (for example Delivery Pack: stories, tests, use cases, Activate plan, workbook) are assembled by `sla-embed` from each engine's `card_parts` in the manifest; engines never write a composite card themselves.
5. Split every page into the Coach and Student sets (table above), run the student leak scan, then zip each set.
6. Finish with one summary: built, skipped, not applicable, what the user must decide.

## Two sets on every run (Coach and Student)
Every build produces two sets from the same spec. Never ask whether to; always produce both, in two folders: `coach/` (for the coach) and `student/` (for learners). Shared data stays in `data/`. Both sets are generated, never hand-edited, so they cannot drift apart.

| Engine | Coach set | Student set |
|---|---|---|
| sla-case-story | Story with evidence reveal, counterexample, facilitation notes and discussion prompts | Story up to the choose-first decision; reveal and counterexample as a click-to-open step after answering |
| sla-case-requirements, sla-case-stories-tests | All columns, expected results, test status, draft flags and the review shortlist | Requirements and stories to read and filter; tests shown as exercises without expected results |
| sla-case-usecases, sla-skill-foundry, sla-prompt-codex | Full text, human checks, evaluation notes and guardrail rationale | Library to browse, copy and try; no coach-only notes |
| sla-talent-architecture | Full workbook and persona mapping | Career paths, grades and skills pages |
| sla-learning | Coach scripts (coach point of view), answer keys, rubrics, minutes, pending concepts | Learning path, quiz without answers (answers on submit), assignments and worksheets |
| sla-community, sla-relationship, sla-collaboration | Calendar with intent, thresholds and moderation notes | Daily posts, polls and prompts members see |
| Business engines (authority, conversion, ads, webinar, revenue, finance, customer-intel, leadership, ai-integration, ai-workforce) | Everything, including prices, models, figures and open decisions | Not included and not mentioned. These are for the owner only |

Rules:
- The student set carries no answer keys, correct-answer flags, expected results, coach scripts, prices or models not meant for learners, Design Checks, draft or Pending flags, source notes or open-decision lists. Scan it for those words before delivery and fail on a hit.
- The coach set is a superset of the student set. Its home page links to the student set; the student set never links to coach pages.
- Each set has its own nav, footer and zip: `<slug>-coach.zip` and `<slug>-student.zip`.
- A gap that is open for the coach (a Pending concept, a missing figure) shows to students as a plain 'Coming soon' tile with no detail.
- State at the top of the build summary which pages went to which set.

## Output folder
`cases/<slug>/` with `case.spec.json`, `manifest.json`, `data/` (JSON and CSV for viewers), and the two sets `coach/` and `student/`, each with its own `index.html` and `downloads/` (.xlsx, .pptx, .docx, .md, .zip). Internal links stay relative.

## Spec check (run after every engine)
Fail on: a scan for another case's name or sector vocabulary (match whole words only, so names such as Ingrid do not trigger it), a child whose parent id is missing, duplicate ids, a persona with no requirement, a stage with no requirement, a requirement with no story when stories exist, a story with no test when tests exist, a test whose requirement id is missing unless it is marked Cross-cutting (these have no story and are counted and listed separately), a count shown on any card that differs from the spec. Minimal script:
```python
import json,sys,collections
s=json.load(open(sys.argv[1]))
ids=lambda k,f:[x[f] for x in s.get(k,[])]
for k,f in [('requirements','id'),('stories','id'),('tests','id')]:
    d=[i for i,c in collections.Counter(ids(k,f)).items() if c>1]
    assert not d,(k,'duplicate',d)
req=set(ids('requirements','id')); us=set(ids('stories','id'))
assert all(x['req_id'] in req for x in s.get('stories',[])),'orphan story'
assert all(x['us_id'] in us for x in s.get('tests',[]) if x.get('us_id')),'orphan test'  # cross-cutting scenario tests have req_id 'Cross-cutting' and no story
per={p['id'] for p in s.get('personas',[])}-{x['persona_id'] for x in s.get('requirements',[])}
assert not per,('personas without requirements',per)
print('spec ok')
```

## Standing rules for every engine
- Source only the user's own material; add no outside content. Label anything not from the source Illustrative, Practice Tip or Design Check.
- All company data is synthetic (Omni* family) and says so.
- Title Case on every heading and card title. Body text stays sentence case.
- Where the source contradicts itself, show both as a Design Check and tell the user.
- No vendor logos; product names as text only. No Diamond, Gold or Silver promo on any page.
- Prefix is `sla-`. Skills are built and tested one at a time on a real case before the next.