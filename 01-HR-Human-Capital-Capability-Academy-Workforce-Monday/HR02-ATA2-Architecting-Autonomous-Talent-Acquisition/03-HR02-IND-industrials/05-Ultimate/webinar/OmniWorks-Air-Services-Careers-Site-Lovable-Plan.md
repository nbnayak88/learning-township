# OmniWorks Air Services — SmartRecruiters Careers Site

**Plan and Lovable vibecoding prompt** · Extension of GICS03 OmniWorks Industrial Systems Ltd. case study (HR02 · Architecting Autonomous Talent Acquisition) · Industrials → Transportation → Passenger Airlines (GICS 20302010)

> All company facts, people and events are fictional or illustrative. Numbers on the site are placeholders until the airline baseline is defined in the case. Approved By: SuccessLabs Academy Board Members.

---

## 1. Why this exists

The OmniWorks case now includes **OmniWorks Air Services**, a passenger-airline subsidiary (country, legal name and licensing still to be decided in the case). The airline continues the HR02 Autonomous Talent Acquisition story on **SmartRecruiters**. A recruiting platform needs a candidate-facing front door, so this plan defines a public **careers site** that learners can build, demo and then wire to SmartRecruiters in the lab.

Learning outcomes for the bootcamp:

1. See how a branded careers site sits in front of SmartRecruiters (postings, apply, talent community).
2. Design job-family navigation for an airline workforce: pilots, cabin crew, engineering and maintenance, airport and ground operations, corporate, early careers.
3. Practise the architecture decision: **headless careers site + SmartRecruiters Posting API** versus the SmartRecruiters-hosted career site.
4. Practise vibecoding: write a prompt that produces a coherent product, then iterate in small, testable steps.

## 2. Inspiration analysis (what we learn from Etihad Airways careers, without copying)

Observed on https://careers.etihad.com/ (structure and UX only):

| Pattern observed | What it teaches | How OmniWorks Air does it differently |
| --- | --- | --- |
| Single landing page that routes to an external job board | The brand site and the ATS can be separate; the site is a funnel | We build our own job browser inside the site, fed by the SmartRecruiters Posting API, so candidates never feel the hand-off |
| Top nav by audience ("Teams", "Find Jobs", "My Profile") | Airline candidates self-identify by job family first | Same idea, with our own family names and a "Group careers" door to Cargo and Aerospace sister entities |
| Emotional hero with one headline and one primary action | One action per section keeps conversion high | Illustrated flight-path hero (no stock crew photo), search bar inside the hero |
| Team cards, "Journey to 2030" stat cards | Show the future, not only the vacancies | "Our flight plan" cards tied to the OmniWorks case (illustrative figures, labelled) |
| Roadshow events list with Register links | Airlines recruit in person at scale | "Meet us" events with filter by city and job family, and a calendar download |
| Closing banner with Explore Jobs and Talent Community | Two CTAs: apply now or stay in touch | Same pair, plus a job-alert opt-in |

**Do not copy:** Etihad logos, name, the "Go beyond" slogan, their photography, their copy, their gold and beige palette, or any trademarked marks. We keep the *information architecture and interaction patterns*, which are generic to airline recruiting, and create our own identity.

## 3. Brand direction for OmniWorks Air Services

- **Name:** OmniWorks Air Services (fictional). Wordmark is text only, with a simple wing-arc glyph drawn in SVG. No existing airline marks.
- **Promise line:** *Rise above the routine.* Sub-line: *Build a flying career on the connected airline.*
- **Palette:** Ink navy `#0B1B33`, horizon teal `#12A5A0`, sunrise amber `#FF9A3C`, cloud `#F4F7FA`, slate text `#334155`. Amber is only for primary actions.
- **Type:** a confident display serif for headlines (for example Fraunces) with a clean sans for body (Inter). One highlighted word per headline in teal or amber for an editorial feel.
- **Imagery:** abstract illustration (flight arcs, route maps, aircraft silhouettes drawn as SVG), generated gradients, no real people's photos, no copyrighted aircraft liveries.
- **Tone:** aspirational and plain. Short headlines, direct address, safety named as a value, never as fine print.
- **Case hooks:** safety first, crew readiness, on-time operations, group collaboration with OmniWorks Aerospace Services and Air Cargo & Logistics. Group CHRO Dr. Anika Shah appears as a "from our people leader" quote.

## 4. Information architecture

```
/                         Home
/jobs                     Job search (keyword, family, country, city, contract type)
/jobs/:id                 Job detail with Apply (SmartRecruiters apply link)
/teams/pilots             Pilots (cadets and experienced)
/teams/cabin-crew         Cabin crew
/teams/engineering        Engineering and maintenance (licensed engineers, technicians)
/teams/airport-ground     Airport and ground operations
/teams/corporate          Corporate (finance, HR, digital, safety, commercial)
/teams/group              Group careers: Air Cargo and Logistics, Aerospace Services, Industrial Systems
/early-careers            Cadet pilots, graduates, apprentices
/events                   Meet us: roadshows and open days
/talent-community         Join the Talent Community (consent first)
/life                     Life and benefits, wellbeing, learning
/privacy                  Recruitment privacy notice and cookie settings
```

Home sections in order: hero with search → "Choose your runway" family cards → "Why OmniWorks Air" (3 value pillars) → "Our flight plan" stat cards (illustrative) → featured jobs (6) → "Meet us" events with expand/collapse → life at the airline strip → closing CTA banner → footer.

## 5. SmartRecruiters integration design

Two valid options, both taught in the lab:

| Option | Description | When to choose |
| --- | --- | --- |
| A. SmartRecruiters-hosted career site | Configure the SmartRecruiters career site and link from the brand pages | Fast go-live, least build |
| **B. Headless careers site (this plan)** | Lovable site renders jobs from the SmartRecruiters public Posting API; Apply opens the posting's apply URL | Brand control, SEO, own job-family navigation |

Posting API shape used by option B (verify against current SmartRecruiters developer docs when wiring live):

- List: `GET https://api.smartrecruiters.com/v1/companies/{companyIdentifier}/postings` with `q`, `limit`, `offset`, `country`, `department` filters.
- Detail: `GET /v1/companies/{companyIdentifier}/postings/{postingId}`.
- Candidate-facing, no secret key needed for public postings. Keep `companyIdentifier` in an environment variable. Call through a small server function so the browser does not depend on API CORS behaviour and you can cache results.
- Map SmartRecruiters fields to site fields: `department` → job family, `location.city/country`, `typeOfEmployment`, `experienceLevel`, `jobAd.sections`.
- Talent Community: link out to the SmartRecruiters talent-community or apply form first; the Lovable form stores consent and email only if Lovable Cloud is enabled.

Build the site with a **data adapter** so it runs on mock jobs first and flips to live data by changing one setting.

## 6. The Lovable master prompt

Copy everything inside the block into Lovable as the first message.

````text
Build "OmniWorks Air Services Careers", a premium, responsive recruitment website for a fictional passenger airline subsidiary of the fictional OmniWorks Industrial Systems group. It is inspired by the structure of modern airline careers sites (audience-based navigation, emotional hero, job-family cards, journey/stat cards, events list, talent community) but must have its OWN identity. Do not use any real airline's name, logo, slogan, photos, copy or colours.

## Brand
- Wordmark: text "OmniWorks Air" with a small wing-arc glyph drawn as inline SVG. Footer line: "OmniWorks Air Services is a fictional airline created for learning."
- Headline voice: short, confident, direct address. Hero headline: "Rise above the routine." Sub-line: "Build a flying career on the connected airline."
- Palette (define as CSS variables / Tailwind tokens): ink navy #0B1B33, horizon teal #12A5A0, sunrise amber #FF9A3C (primary buttons only), cloud #F4F7FA, slate text #334155, white.
- Fonts: Fraunces (headlines, one emphasized word per headline in teal), Inter (body).
- Imagery: NO stock photos of people. Use abstract SVG/gradient illustration: curved flight paths over a dotted globe, aircraft silhouettes, runway lines. Generous whitespace, alternating full-width bands and centred text blocks, card grids, soft shadows, 16px rounded corners, subtle scroll-reveal animation that respects prefers-reduced-motion.

## Pages and routes (React + TypeScript + Tailwind + shadcn/ui + React Router)
/ Home | /jobs | /jobs/:id | /teams/:slug (pilots, cabin-crew, engineering, airport-ground, corporate, group) | /early-careers | /events | /talent-community | /life | /privacy

## Home page sections, in order
1. Sticky header: wordmark; menus "Teams" (Pilots, Cabin crew, Engineering & maintenance, Airport & ground, Corporate, Group careers), "Early careers", "Events", "Find jobs" (All jobs + each family), and an amber "Explore opportunities" button. Mobile: slide-in drawer.
2. Hero: dark navy illustrated flight-path background, headline, sub-line, and a search bar (keyword + job family select + location select + Search button) that routes to /jobs with query params. Below it, 3 quick chips: "Cabin crew", "Pilots", "Engineering".
3. "Choose your runway": 6 large cards (Pilots, Cabin crew, Engineering & maintenance, Airport & ground, Corporate, Group careers), each with an SVG illustration, one-line promise, open-role count (from data) and "Learn more".
4. "Why OmniWorks Air": three pillars: Safety is the first job; Crew who are ready, not rushed; One group, many careers (mention sister entities OmniWorks Aerospace Services and OmniWorks Air Cargo & Logistics).
5. "Our flight plan": three stat cards (Passengers served, Destinations, Aircraft in the fleet) with count-up animation, each labelled in small text "Illustrative figures for the case study" and a "See more" link.
6. "Featured roles": 6 job cards from the data layer.
7. "Meet us": events list (date, city, weekday, event type, Register button) with a "See less / See more" toggle and an "Add to calendar" link.
8. "A word from our people leader": short quote card from fictional Group CHRO Dr. Anika Shah about change that improves frontline work.
9. Closing banner: "Ready to take off?" with two buttons: "Explore jobs" and "Join the Talent Community".
10. Footer: job-family links, social icons (placeholders), "Recruitment privacy notice", "Cookie settings" (opens a simple consent dialog), copyright.

## Jobs experience
- /jobs: left filter panel (job family, country, city, employment type, experience level) with applied-filter chips and a Clear all; keyword search; sort (Newest, Closing soon); result count; paginated list of job cards (title, family badge, location, type, posted-ago, "Apply" and "View"). Filters sync to the URL.
- /jobs/:id: title, key facts sidebar, sections (Overview, Responsibilities, Qualifications, Benefits), a safety/regulatory note where relevant (e.g. licences and medical requirements "to be confirmed with the accountable authority"), amber Apply button (opens the posting's applyUrl in a new tab), "Save job" (local storage), "Share", and "Similar roles".
- "Job alert" mini-form on the list page (email + family + consent checkbox).

## DATA LAYER (important)
Create /src/lib/jobs/ with:
- types.ts: Job { id, title, family, department, city, country, employmentType, experienceLevel, postedAt, closesAt?, summary, sections: {title, html}[], applyUrl }.
- mockJobs.ts: 24 realistic fictional jobs across the six families, e.g. First Officer (narrow-body), Captain (wide-body), Cadet Pilot Programme, Cabin Crew (Senior), Purser, Licensed Aircraft Engineer, Avionics Technician, Maintenance Planner, Airport Customer Service Agent, Ramp Agent, Load Controller, Crew Scheduler, Operations Control Duty Manager, Safety Management Analyst, Revenue Management Analyst, HR Business Partner (Flight Operations), Talent Acquisition Partner, Data Engineer (Flight Ops), Cargo Operations Coordinator (Group), Aerospace Component Planner (Group). Use a mix of cities and two or three countries. Do not claim any real country is the airline's home.
- smartRecruitersAdapter.ts: functions listJobs(filters) and getJob(id) that call the SmartRecruiters public Posting API (GET https://api.smartrecruiters.com/v1/companies/{companyIdentifier}/postings and /postings/{id}) and map fields to Job. Read companyIdentifier and a USE_LIVE flag from environment variables. Default to the mock data when USE_LIVE is false. Put the live call behind a server function so the browser does not call the API directly, and add simple caching.
- jobsService.ts: the only module the UI imports. It chooses mock or live.

## Talent Community
/talent-community: short form (name, email, job family interest, country, consent checkbox with plain-language privacy text). On submit show a friendly confirmation. Store submissions only if Lovable Cloud is enabled; otherwise log to console and show the confirmation.

## Other pages
- /teams/:slug: hero, "A day in the life" (3 short story cards), requirements overview, open roles for that family, FAQ accordion, CTA. Write real, specific copy for each family; for pilots and engineers say regulatory licensing is validated with the relevant authority.
- /early-careers: Cadet pilots, Graduates, Apprentices with simple programme timelines and an "Apply interest" button.
- /events: full list with filters (city, family).
- /life: benefits, wellbeing, learning academy, travel perks, inclusion, each as cards (no unrealistic promises).
- /privacy: placeholder recruitment privacy notice.

## Quality bar
- Mobile-first, fully responsive, WCAG 2.1 AA: visible focus states, 4.5:1 contrast, labelled form fields, semantic landmarks, alt text, keyboard-friendly menus.
- Fast: lazy-load routes and images, no layout shift.
- SEO: per-page title and meta description, JobPosting structured data (JSON-LD) on job detail pages, Open Graph tags.
- Clean component structure (components/, pages/, lib/, data/), no placeholder lorem ipsum, no broken links, no console errors.

Start by building the design system tokens, header/footer, Home page and the data layer with mock jobs. Then confirm what you built and wait for my next instruction.
````

## 7. Follow-up prompts (send one at a time)

1. **Jobs experience:** "Build /jobs and /jobs/:id with the filters, URL-synced query params, pagination, JSON-LD JobPosting data and the Apply button, using jobsService only."
2. **Team pages:** "Build the six /teams/:slug pages and /early-careers from a single typed content file so copy can be edited in one place."
3. **Events and Talent Community:** "Build /events, the Home events strip with See more/See less, the Add to calendar (.ics) link, and the Talent Community form with consent."
4. **Go live on SmartRecruiters:** "Enable USE_LIVE with my companyIdentifier from the environment, call the Posting API through a server function with 5-minute caching, map department to job family using a lookup table, and fall back to mock data if the API fails."
5. **Polish:** "Audit accessibility and performance, fix contrast and focus issues, add reduced-motion handling, compress illustrations, and add a visible 'Fictional airline for learning' notice in the footer."

## 8. Acceptance checklist

- [ ] No real airline name, logo, slogan, photo or copy is present.
- [ ] Site runs entirely on mock jobs with zero configuration.
- [ ] Flipping `USE_LIVE` changes only the data source, not the UI.
- [ ] Job family navigation matches Section 4.
- [ ] Every stat card is labelled illustrative.
- [ ] Talent Community form requires consent and states what is stored.
- [ ] Keyboard-only walkthrough of Home → Jobs → Job detail → Apply works.
- [ ] Lighthouse accessibility score of 90 or higher.

## 9. How it fits the case

| Case element | Careers site expression |
| --- | --- |
| Airline subsidiary confirmed; country and licence TBD | Neutral geography in mock data; regulatory notes say "to be confirmed" |
| Crew readiness, qualification currency | Job detail shows licence/medical prerequisites; Early Careers shows readiness stages |
| Shared group capabilities | "Group careers" family bridges Air, Cargo and Aerospace; one Talent Community |
| Employing entity vs operational assignment | Each job shows "Employing entity" separately from location |
| Autonomous Talent Acquisition (ATA2) | Talent Community, job alerts and the adapter are the candidate-facing touchpoints for later agentic sourcing and screening labs |

## 10. Decisions to confirm

1. Home country and region for the airline (affects currency, languages, nationalisation programmes).
2. Whether Cargo and Aerospace sit in this site's "Group careers" or get their own sites.
3. Whether the lab uses mock data only or a SmartRecruiters sandbox company identifier.
4. Languages (English only, or add a second language with RTL support).

## 11. Companion preview

A static design preview of the Home page (hero, runway cards, flight plan, featured roles, events, CTA) was built as a Claude design artifact to show the target look before running the Lovable prompt: https://claude.ai/artifact/NS4GHfvfdgMqs8Xa9vGK5C (private to the author until shared).
