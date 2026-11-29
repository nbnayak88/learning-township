"""Populate the Pages Index from the assembled GitHub Pages artifact."""

import json
import re
import sys
from pathlib import Path


root = Path(sys.argv[1])
index = root / "pages-index" / "index.html"
paths = sorted(
    path.relative_to(root).as_posix()
    for path in root.rglob("*.html")
    if path.is_file()
    and not any(part.startswith(".") or part == "assets" for part in path.relative_to(root).parts)
)
snapshot = json.dumps(paths, ensure_ascii=True, separators=(",", ":")).replace("<", r"\u003c")
html, count = re.subn(
    r"^const SNAPSHOT=\[.*\];$",
    lambda _: f"const SNAPSHOT={snapshot};",
    index.read_text(encoding="utf-8"),
    flags=re.MULTILINE,
)
if count != 1 or "pages-index/index.html" not in paths:
    raise SystemExit("Expected one Pages Index snapshot declaration and a published index.")
index.write_text(html, encoding="utf-8")
print(f"Indexed {len(paths)} published Township HTML paths.")
