# Experts Connect Explorer

SuperLabs 18 · Experts Connect (ECL) · Intent: Engage. Built in the same style as the Research & Innovation, Industry Intelligence and SAP Learn → Prove explorers. Companion to https://engage.successlabsacademy.com.

Ask. Listen. Apply. Real expert communities, mentoring programmes and user groups where learners meet practitioners, across 11 GICS sector labs and 7 enterprise domain labs (HCM, CX and Revenue, Finance, Procurement, Supply Chain, Business Transformation, Leadership).

- `index.html`: self-contained explorer (data embedded). Views: overview, rule book, each of the 18 labs, expert communities, scorecard, expert voices, session playbooks, 2027 calendar, all events, lab activities (one at a time like slides, with a showcase mode: 1 to 5 minute thinking timer and thinking music made in the page), founder's pen, how we check. Filters for lab kind, community kind, SAP side or vendor-neutral, evidence, date status and quarter. Colours picker (ColorsLab-108, Rose & Magenta by default), light/dark.
- `sheets.html`: the workbook online, with search, filters and sorting.
- `data/experts-connect-2027.xlsx`: one Excel workbook (About, Labs, Expert communities, Scorecard, Events 2027, Session playbooks, Lab activities, Expert voices, Rule book, Founder's pen).
- `data/events-2027.ics`: every dated 2027 event, to add to a calendar.
- `data/*.csv` and `data/experts-connect.json`: the same data as CSV and JSON.
- `data/research/*.jsonl`: the research, one line per community, voice or event, with what was checked.

Rebuild after editing `tools/labs.py` or the research files:

    python3 lab-explorers/experts-connect/tools/build.py

## How the data was made

- **Communities:** each must be open to learners today, run by a named organisation and active. Its own page was read in December 2026 and only what that page states is kept. *Verified on source* or *Partly verified* is shown on each card. Prices appear only where the page states them.
- **People:** organisations are named, never private individuals.
- **Scores:** openness, depth of expertise, activity, reach and learner value, 1 to 5. Our judgement for learning, not a ranking.
- **Events:** dates read on each organiser's own site. A few sector events reuse dates already checked for the Research & Innovation explorer. Check the official site before booking.
- **Platforms:** SAP and other platform names are lenses with examples, not endorsements or claims of partnership.
- **Founder's pen:** short notes from Dr. Niladri Bihari Nayak, marked as drafts until approved (`PEN_DRAFT` in `tools/build.py`).

*SuccessLabs Academy · Architecting Experiences for a Better World*
