---
name: "sla-embed"
description: "Assemble a case's engine outputs into site pages: case-page sections and cards, resource viewer pages, nav, downloads and the all-cases index. Use when publishing or updating a case site or /sla-embed."
---

# sla-embed: the Embed engine

Turns the engines' outputs into pages inside an existing SuccessLabs site. It writes no content of its own: it reads `case.spec.json`, the manifest and each engine's `card_parts`, and places them. Run it last, after `sla-engines` has fixed which engines apply. For site structure and brand it follows `sla-site` (self-contained pages, relative links, no promo layer, lime and black brand); this skill adds the case-site layout.

## Inputs
- The spec and manifest; the list of engines the user chose in the `sla-engines` picker (and the ones marked not applicable).
- The existing site folder (read it first). Mirror its section ids, nav, footer, fonts and tokens: in the OmniVerse reference site these are `--blk:#0B0B0B`, `--grn:#78B62E`, `--lime:#92D337`, `--deep:#2E5A12`.
- Write access only if the user has granted it. Otherwise produce the files with the same relative paths and hand them over; never publish files you have not read.

## Pages it builds
Case page `index.html`, with sections in this order and these ids (omit a section when its engine is not applicable, and never leave an empty heading): context, story, architecture, fitgap, requirements, lime12, delivery-pack, resources, next, business-case, sources.
- Hero cards at the top, one per applicable engine: tag, title, teaser, link. Story card text comes from the spec's card record; counts come from `card_parts`, never typed.
- delivery-pack: a table of counts (personas, requirements, user stories, Agile user stories and epics, test scripts, AI use cases, templates, deliverables, gates, RAID items) all read from `card_parts`, plus one line on what each is.
- resources: one card per viewer page below, with the same names as the nav.
Resource pages, each a self-contained folder with its own `index.html`:
- `workbook/`: viewer of the delivery workbook (all sheets as tabs with row counts, search, sort, per-sheet CSV, full .xlsx download). The workbook data is embedded as JSON in a script tag and must equal the .xlsx; rebuild it from the recalculated workbook, never by hand. Sheets with a title row above the header (for example a board view) use the first table as the header.
- `deck/`, `doc/`: embedded preview and download of the deck and document produced by `sla-ppt` and the doc engine.
- `ai-codex/`: prompt library viewer (search, category, stage and owner filters, copy button, csv and md downloads).
- `ai-skills/`: skill library viewer (expand to read a SKILL.md, search, download all as zip, download one).
- `talent/`: talent architecture viewer (sheet tabs, search, workbook download).
- Any studio or simulation page the case has.
Every resource page has the same header (logo, eyebrow line with the bootcamp line, title) and the same nav pills: Case page, Excel online, Slides online, Doc online, AI prompt library, AI skill library, Talent architecture, All sectors. Pills for engines that are not applicable are removed, not greyed.
All-cases index (`sectoral-case-studies/` in the reference site): one card per case with name, sector, persona and requirement counts, Open case, Workbook, LIME 12 sector, and one chip per resource. A case is added or its counts updated from its manifest; other cases' cards are not touched.

## Other site types (launch, course, community, bizos)
The case section list above is for case sites only. For other site types build one landing `index.html` and one viewer folder per ticked engine, named after the engine without the `sla-` prefix (for example `community/`, `relationship/`, `webinar/`, `learning/`). The landing holds one hero card per ticked engine (tag, Title Case title, teaser of at most 25 words, link), a count table read from the manifest, and a note listing engines marked not applicable. Nav pills are the landing plus one per ticked engine; pills for unticked engines are removed. Viewers use the same header, paged table (about 20 rows), search and per-table CSV as the case viewers. Column headers are Title Case with spaces, never raw field names such as `post_type`.

## Rules
- Relative links only; internal links open in the same tab; only genuinely different sites get `target="_blank" rel="noopener"`.
- One self-contained HTML file per page with inline CSS and JS; no external fonts or scripts the source does not already use. No fixed promo bars; no membership-tier or promo text. The promo scan looks for tier names used as offers or levels; a credential such as 'MBA Gold Medal' is not promo and stays.
- Counts shown anywhere (hero cards, pack table, viewer tab labels, index cards, README) come from one place, the manifest; run a count check and fix the data, not the label.
- Case facts in text are exactly those in the spec; a claim not in the spec is Illustrative, Practice Tip or Design Check.
- Footer on every page: '<Company> is fictional. Illustrative learning architecture, not a live <product> product. (c) SuccessLabs Academy.' Use the case's own line when the site has one.
- Keep the fiction and not-tenant-tested notices; never describe a proposal as live.
- Do not rewrite a page's scripts that already work (for example a simulation); copy them byte for byte.
- Large viewers: show rows in pages (about 40 at a time) with search and sort; do not render 500 rows at once.
- Accessibility: one h1 per page, labelled search and filter controls, keyboard-operable tabs, text contrast on lime backgrounds uses black.

## Method
1. Read the existing site and list its section ids, nav pills and viewer pattern.
2. Build or update only the pages whose engines changed; diff against the existing files and show the list of files changed.
3. Serve the folder locally and click through: every internal link resolves, every count matches the manifest, no console errors, each viewer loads and searches, mobile width (about 360px) reads cleanly.
4. Render the changed pages in a headless browser and look at them before handing over.

## Quality gates
- Every applicable engine appears once as a hero card, a resource card and a nav pill; every not-applicable engine appears nowhere except as a 'not applicable here' note in the manifest.
- Viewer data equals source files (row counts and a sample of cells); downloads open.
- No broken relative links; no absolute site addresses for internal pages.
- No promo text, no unfilled placeholders, no count that disagrees with the manifest.

## Outputs
1. Updated or new page files under the site's paths, listed with what changed.
2. A short change note: pages touched, counts changed, checks run.
3. If asked to publish: commit only the changed files with a message that says what changed, to the branch the user names; confirm the live page after the site rebuilds.

## Coach and student sets
Build every site twice from the same data, following the split in `sla-engines` (Two sets on every run): `coach/` and `student/`, each with its own nav, footer and zip. The coach home page links to the student set; the student set never links back. Run the student leak scan (answer keys, expected results, coach scripts, prices, Design Checks, draft or Pending flags, source notes) and fail on any hit. Pending items appear to students as a plain Coming soon tile.
