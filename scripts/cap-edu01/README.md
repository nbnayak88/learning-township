# CAP-EDU01 generator (Pathshala Reborn)

Rebuilds `citizen-architecture-program/cap-edu01-pathshala-reborn/` from the content here.

```
cd scripts/cap-edu01/tools
python3 build_edu.py            # writes into the repo folder
EDU_SITE=/tmp/out python3 build_edu.py   # writes somewhere else
```

- `tools/edu_content.py`: case content (personas, stages, story, fit-gap, use cases, plan, RAID, sources).
- `data/req-parts/*.jsonl`: the 1,052 draft requirements by stakeholder group.
- `research/odisha-context.md`: cited background for the context section.
- Needs Python 3 and `openpyxl` for the workbooks.

The enterprise (OmniVidya Government School Cluster) is fictional; everything generated is Illustrative.
