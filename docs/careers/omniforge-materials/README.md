# OmniForge Materials Careers (Fictional Case Study)

A static careers site for a fictional cement, aggregates and mining company, integrated with SmartRecruiters (company code `SFCPART002968`). Built for SuccessLabs Academy. All company data is synthetic; photos are from Unsplash (credits on the Accessibility page).

## How Jobs Load (Hybrid)
1. `data/jobs.json`: snapshot written by the scheduled workflow (fast, SEO-friendly static job pages).
2. Live SmartRecruiters Postings API (cached 10 minutes in the browser).
3. `data/sample-jobs.json`: illustrative roles, clearly labelled.
4. Last resort: the original SmartRecruiters Job Widget.

## Build
- `node _src/build.mjs` regenerates pages, `sitemap.xml`, `robots.txt` and `assets/i18n/en.json`. Add `--missing` to list untranslated strings.
- `node _src/snapshot.mjs` fetches postings and rebuilds. Use `JOBS_FIXTURE=file.json` to test offline.
- Edit copy in `_src/pages.mjs`, brand and images in `assets/config.js`. Languages: English, Spanish, Hindi, Arabic (RTL) in `assets/i18n/`.

## Notes
- The page head carries `<meta name="sla-cta" content="off">`, which `tools/cta/inject.py` honours, so no membership promos are injected.
- The apply form is hosted by SmartRecruiters; the site deep-links to it.
- Job matching runs in the browser only; nothing is uploaded.
