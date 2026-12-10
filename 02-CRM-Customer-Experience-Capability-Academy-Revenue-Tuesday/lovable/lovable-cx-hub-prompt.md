# Lovable prompt: CX hub, same as the GitHub Pages site

The GitHub Pages site is the single source of truth. A generated data feed (`scripts/crm/build_crm_feed.py`) publishes every hub and case page as JSON, so Lovable renders the same content with the same components and nothing is retyped. Paste the block below into Lovable as one message.

---

Build a React + TypeScript + Tailwind app, **Customer Experience Capability Academy · Revenue Tuesday** (SuccessLabs Academy), that renders the existing GitHub Pages site as an app. Do not write any case content yourself; fetch it.

## Data (all public JSON, CORS-enabled)
- `DATA = https://nbnayak88.github.io/learning-township/02-CRM-Customer-Experience-Capability-Academy-Revenue-Tuesday/data/`
- `DATA + "index.json"`: `{ base, dataBase, streams: [{ code, prefix, folder, title, product, status: "live"|"planned", hub, sectors: [{ slug, page, data }] }] }`. 12 streams (CRM01 to CRM12), 11 sectors each.
- `DATA + code + "/hub.json"`: `{ title, eyebrow, blocks: [{ tag, class[], id, title, html }], footer, css? }`. The hub blocks are, in order: hero, "Six levels" fold, sector card grid, then resource folds.
- `DATA + sectorEntry.data` (for example `CRM12/01-CRM12-ENE-energy.json`): same shape for a case page, plus `pageUrl`, `specUrl`, `downloads { fileName: url }`. Case blocks include hero, story cards, levels, context, story, architecture, fit-gap, lime12, delivery pack, resources, next steps, business case, strip and sources. The block with `native: "requirements"` has empty html: render it natively (below).
- `DATA + "theme.css"` provides the shared inline stylesheet. A hub or case payload may provide its own complete inline stylesheet in `css`. While that route is active, load `payload.css ?? sharedTheme` in one route-owned style element and replace it on navigation. Load the app fonts separately. Render the block HTML in a `wrap` container.
- `DATA + "logo.txt"`: the logo as a data URI for the header.
- `spec.json` per case = `case.spec.json` at `sectorEntry.page + "case.spec.json"`: `{ meta, personas[34], requirements[500], usecases[12], prompts[60], counts }`.

## Routes and components
1. `/` **CX Hub Home**: header (logo, "SuccessLabs Academy · Architecting Experiences for a Better World", lime chip with the eyebrow), hero "Customer Experience / Capability Streams CRM01 to CRM12", 12 `StreamCard`s from index.json (code chip, title, product, "Open the 11 case studies →"; planned streams show "Coming soon" and are not links), plus a Grid/Table toggle with search.
2. `/stream/:code` **StreamHub**: fetch hub.json. Render each block through `BlockRenderer` (`dangerouslySetInnerHTML` of `block.html`, sanitised with DOMPurify, allowing `details`, `summary`, `table`, `section`). Keep `<details>` folds working natively.
3. `/stream/:code/:sector` **CaseView**: fetch the case json and render the blocks in order. Replace the `requirements` block with a native `RequirementsExplorer` inside a wrapper with `id="requirements"`: fetch the spec and show the 500 requirements in a sticky-header table (ID, persona, stage, requirement text, priority Must/Should/Could, verify) with filters for stage, persona, priority and a text search, and a live count "n of 500". Add native tabs below it for Personas (34), AI Use Cases (12) and Prompts (60) from the same spec, with copy-to-clipboard on each prompt. Show `downloads` as buttons (workbook .xlsx, requirements .csv) and links for ai-codex and ai-skills.
4. **Link handling**: keep fragment-only links such as `#story` on the current route. For a GitHub Pages URL, match its origin and normalized pathname against the hub and case URLs in the index, ignoring the fragment during lookup. Navigate to the matching in-app route with the fragment preserved, then scroll to the target after its block mounts, including on direct loads and back/forward navigation. Open external web pages and file links in a new tab with `rel="noopener"`, preserving download behavior and leaving mail links to the browser. Include a small "Open on GitHub Pages" link on each route.
5. Header on every route: breadcrumb (Hub › CRMnn › Sector), a stream switcher dropdown for all 12 streams, and a sector switcher for the 11 sectors.

## Look
Comfortaa everywhere (Google Fonts 400 and 700). Page background gradient #0B0B0B → #17300a → #3f7d1a → #78B62E → #C6EE74. Cards white, rounded 16px, green top border; lime #92D337 chips on black. Keyboard focus rings, skip link, responsive down to 340px. Respect `prefers-reduced-motion`.

## Rules
- Content is fetched, never copied. Cache fetches in memory; show skeletons while loading and a friendly error with a retry button.
- All enterprises are fictional and all content is Illustrative, not tenant-tested; keep that note in the footer (the feed's `footer` html already has it).
- Title Case on headings from the feed is already correct; do not change text.
- No vendor logos; product names as text.

---

## Keeping Lovable and GitHub in sync
1. Connect Lovable to a **small new GitHub repo** for the app (recommended), not to `learning-township`, so the two never overwrite each other.
2. When any case content changes in `learning-township`, regenerate the feed: `python3 scripts/crm/build_crm_feed.py`, commit and push. The Lovable app picks it up on next load; no Lovable edit needed.
3. Add a stream or rename one in `scripts/crm/crm_content.py` and rebuild the feed; the app lists it automatically.
