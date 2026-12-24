# Research & Innovation Explorer

SuperLabs 20 · Research & Innovation Lab (RIL) · Intent: Innovate. Built in the same style as the Industry Intelligence and SAP Learn → Prove explorers.

Research and innovation in action, not a paper factory: innovations people use today, across 11 GICS sector labs and 7 enterprise domain labs (HCM, CX and Revenue, Finance, Procurement, Supply Chain, Business Transformation, Leadership).

- Live page: https://nbnayak88.github.io/learning-township/lab-explorers/research-innovation/
- `index.html`: self-contained explorer (data embedded). Views: overview, each of the 18 labs, innovations in use, scorecard, research radar, 2027 calendar, all events, lab activities (one at a time like slides, with a showcase mode: 1-minute thinking timer and generated thinking music), founder's pen, how we check. Lab-kind pills, origin, evidence, date-status and quarter filters, Colours picker (ColorsLab-108), light/dark.
- `sheets.html`: the workbook online, with search, filters and sorting.
- `data/research-innovation-2027.xlsx`: one Excel workbook (About, Labs, Innovations in use, Scorecard, Events 2027, Lab activities, Research radar, Founder's pen).
- `data/events-2027.ics`: every dated 2027 event, to add to a calendar.
- `data/*.csv` and `data/research-innovation.json`: the same data as CSV and JSON.
- `data/research/*.jsonl`: the research, one line per innovation or event, with what was checked.

Rebuild after editing `tools/labs.py` or the research files:

    python3 lab-explorers/research-innovation/tools/build.py

## How the data was made

- **Innovations in use:** each one must be in use today. A source page was read for every item in December 2026, and only figures that page states are kept. *Verified on source* or *Partly verified* is shown on each card.
- **Scores:** novelty, proof of use, societal uplift, architecture readiness and transferability, 1 to 5. Our judgement for learning, not a ranking of companies.
- **Events:** dates read on each organiser's own site. Status is *Dates confirmed*, *Announced, dates pending* or *Expected, not yet dated*. Check the official site before booking.
- **Platforms:** SAP and other platform names are lenses with examples, not endorsements or claims of partnership.
- **Founder's pen:** short notes from Dr. Niladri Bihari Nayak, marked as drafts until approved (`PEN_DRAFT` in `tools/build.py`).

*SuccessLabs Academy · Architecting Experiences for a Better World*
