"""Build the SuccessLabs Capability Wheel (root index.html): one academy per weekday."""
import re, sys, pathlib
root = pathlib.Path(__file__).resolve().parents[1]
logo_src = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "01-HR-Human-Capital-Capability-Academy-Workforce-Monday/index.html"
m = re.search(r'<img src="(data:image/png;base64,[^"]+)"', logo_src.read_text()) or re.search(r'<img src="(data:image/png;base64,[^"]+)"', (root / "index.html").read_text())
html = (root / "scripts/central_hub_template.html").read_text().replace("{{LOGO}}", m.group(1))
for out in ("index.html", "docs/index.html"):
    (root / out).write_text(html)
    print(out, len(html))
