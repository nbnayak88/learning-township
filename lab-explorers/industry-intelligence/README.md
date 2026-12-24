# Industry Intelligence Explorer

SuperLabs 19 · Industry Intelligence Lab (GIL) · Intent: Scan. Built in the same style as the SAP Learn → Prove Explorer.

The 11 GICS sectors in one page: lab activities, 2027 events, thought leadership, and alignment with AI, SAP and other ERP platforms.

- Live page: https://nbnayak88.github.io/learning-township/lab-explorers/industry-intelligence/
- `index.html`: self-contained explorer (data embedded). Views: overview, each sector, 2027 calendar, all events, lab activities, thought leadership, AI alignment, SAP & ERP alignment, cross-sector themes. Region pills, date-status, quarter and AI-maturity filters, Colours picker (ColorsLab-108), light/dark.
- `sheets.html`: the workbook online, with search, filters and sorting.
- `data/industry-intelligence-2027.xlsx`: one Excel workbook (About, Sectors, Events 2027, Lab activities, AI alignment, ERP alignment, Thought leadership, Cross-sector themes).
- `data/events-2027.ics`: every dated 2027 event, to add to a calendar.
- `data/*.csv` and `data/industry-intelligence.json`: the same data as CSV and JSON.
- `data/research/*.jsonl`: the event research, one line per event, with what was checked.

Rebuild after editing `tools/sectors.py` or the research files:

    python3 lab-explorers/industry-intelligence/tools/build.py

## How the data was made

- **Events:** each event's own website or organiser release was read in December 2026. Status is *Dates confirmed*, *Announced, dates pending* or *Expected, not yet dated*. Events move: check the official site before booking.
- **Sector profiles:** starting hypotheses for learning and discussion, in our own words. Not facts about any company.
- **Platforms:** families with examples, not endorsements. SAP is one lens beside other ERP families.
- **Thought leadership:** links go to the publisher's home page; check the latest edition there.

*SuccessLabs Academy · Architecting Experiences for a Better World*
