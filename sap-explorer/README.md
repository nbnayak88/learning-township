# SAP Learn → Prove Explorer

Interactive map of 196 SAP learning journeys and 112 SAP certifications to the 72 Learning Township courses (6 enterprise domains × 12 streams).

- Live page: https://nbnayak88.github.io/learning-township/sap-explorer/
- `index.html`: self-contained explorer (data embedded)
- `data/`: CSV, JSON and Markdown versions of the mapping
- `data/sap-learn-prove-explorer.xlsx`: one Excel workbook with streams, SAP courses, learning journeys and certifications (rebuild with `python3 sap-explorer/tools/build-excel.py` after a data refresh)
- `sheets.html`: the same workbook as an online view with search, filters and sorting (rebuild with `python3 sap-explorer/tools/build-sheet-view.py` after `build-excel.py`)

Source: SAP Learning catalog (learning.sap.com), captured 28 Nov 2026. Mappings are keyword-assisted and should be reviewed; see `data/LEARN-PROVE-MAP.md`.
