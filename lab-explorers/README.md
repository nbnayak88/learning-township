# SuperLabs Lab Explorers

Super20: one explorer per SuperLab, all 20 in this folder (`lab-explorers/<slug>/`), with a hub page and one links table (`links.html`, `LINKS.md`).

- Hub: https://nbnayak88.github.io/learning-township/lab-explorers/
- Each lab: `lab-explorers/<slug>/index.html` (rule book and do's and don'ts from the lab's Notion page, eight signature plays, ten activities shown one at a time with Showcase mode, a 1 to 5 minute thinking timer and generated music, 11 sector and 7 domain labs, self-check, reference shelf, assets already in the SuperLabs repo, glossary, founder's pen), `sheets.html` and `data/` (CSV, JSON, Excel).
- Labs 01 to 17 are built from `content/<slug>.json` by `tools/build.py`. Labs 18 to 20 (`experts-connect/`, `industry-intelligence/`, `research-innovation/`) are built by their own `tools/build.py`; their old addresses forward here.
- Labs: Product Discovery, Process Excellence, Strategy & Architecture, Operations Optimization, Implementation Intelligence, Migration Modernization, Integration Intelligence, Quality Assurance, Application Management Services, Certification Command, School of Career Acceleration Lab for Excellence, Presales Precision, Project Performance, Product Prototyping, Emerging Technologies, Media & Content, Knowledge Keystone, Experts Connect, Industry Intelligence, Research & Innovation.

## No overlap
Each lab owns a territory (`REGISTER.md`). `tools/overlap.py` compares plays, activities, artifacts, challenges, glossary terms, self-check lenses, founder's-pen sentences and source links across all 20 labs plus the SAP Learn → Prove explorer, and writes `register.json` and `overlap-report.md`.

## Rebuild
Edit `content/<slug>.json` (schema in `SCHEMA.md`), then:

    python3 lab-explorers/tools/overlap.py
    python3 lab-explorers/tools/build.py
    python3 lab-explorers/tools/build_links.py   # all 20 lab links: links.html and LINKS.md

Sources on each shelf were found by search and read in December 2026. Founder's-pen notes are drafts until approved (`PEN_DRAFT` in `tools/build.py`). SAP and other product names are lenses with examples, not endorsements or claims of partnership.

*SuccessLabs Academy · Architecting Experiences for a Better World*
