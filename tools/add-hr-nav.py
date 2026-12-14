#!/usr/bin/env python3
"""Add "<- HR Hub" (and, on inner pages, "All sectors") buttons to the HR01-HR12 stream pages.
Idempotent: re-run after adding or regenerating pages.
Usage: python3 tools/add-hr-nav.py [--check]"""
import os, re, sys, glob

HR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                  "01-HR-Human-Capital-Capability-Academy-Workforce-Monday")
HR = os.path.normpath(HR)
BEGIN, END = "<!-- sla-hrnav:begin -->", "<!-- sla-hrnav:end -->"
OLD = re.compile(re.escape(BEGIN) + ".*?" + re.escape(END), re.S)
STYLE = ("<style>@import url('https://fonts.googleapis.com/css2?family=Comfortaa:wght@700&display=swap');"
 ".sla-hrnav{all:initial;display:flex;flex-wrap:wrap;gap:8px;box-sizing:border-box;width:100%;padding:8px 12px;"
 "position:relative;z-index:2147483000}"
 ".sla-hrnav a{all:initial;box-sizing:border-box;display:inline-flex;align-items:center;min-height:36px;padding:6px 16px;"
 "border-radius:999px;border:2px solid #2E5A12;background:#fff;color:#2E5A12;cursor:pointer;"
 "font:700 14px/1.2 Comfortaa,system-ui,sans-serif}"
 ".sla-hrnav a:hover{background:#2E5A12;color:#fff}.sla-hrnav a:focus-visible{outline:3px solid #78B62E;outline-offset:2px}"
 "@media print{.sla-hrnav{display:none}}</style>")
REDIRECT = re.compile(r"http-equiv\s*=\s*[\"']?refresh", re.I)
BODY = re.compile(r"<body\b[^>]*>", re.I)
# Leading head content, for the few pages written without a <body> tag.
HEADISH = re.compile(r"\s*(?:<!doctype[^>]*>|<!--.*?-->|<html\b[^>]*>|</?head\b[^>]*>|<meta\b[^>]*>|<link\b[^>]*>|"
                     r"<title\b.*?</title>|<style\b.*?</style>|<script\b.*?</script>)", re.I | re.S)


def landing_pages():
    hub = open(os.path.join(HR, "index.html"), encoding="utf-8").read()
    links = re.findall(r'href="(HR\d\d-[^"]+/)"', hub)
    assert len(links) == 12, f"expected 12 stream links on the HR hub, found {len(links)}"
    return {l.split("/")[0]: os.path.normpath(os.path.join(HR, l, "index.html")) for l in links}


def block(path, landing):
    rel = lambda t: os.path.relpath(t, os.path.dirname(path)).replace(os.sep, "/")
    links = '<a href="https://nbnayak88.github.io/learning-township/" class="sla-wheel">◎ Capability Wheel</a>'
    links += f'<a href="{rel(os.path.join(HR, "index.html"))}">← HR Hub</a>'
    if path != landing:
        links += f'<a href="{rel(landing)}">All sectors</a>'
    return f'{BEGIN}{STYLE}<nav class="sla-hrnav" aria-label="HR navigation">{links}</nav>{END}'


def apply(src, nav):
    if OLD.search(src):
        return OLD.sub(lambda m: nav, src, count=1)
    m = BODY.search(src)
    if m:
        at = m.end()
    else:
        at = 0
        while (h := HEADISH.match(src, at)):
            at = h.end()
    return src[:at] + nav + src[at:]


def main():
    check, changed, skipped, total = "--check" in sys.argv, 0, 0, 0
    for stream, landing in sorted(landing_pages().items()):
        for path in sorted(glob.glob(os.path.join(HR, stream, "**", "*.html"), recursive=True)):
            with open(path, encoding="utf-8", newline="") as f:
                src = f.read()
            if REDIRECT.search(src):  # visitors never see these
                skipped += 1
                continue
            total += 1
            out = apply(src, block(path, landing))
            if out != src:
                changed += 1
                if not check:
                    with open(path, "w", encoding="utf-8", newline="") as f:
                        f.write(out)
    print(f"pages: {total}, {'needing update' if check else 'updated'}: {changed}, redirects skipped: {skipped}")
    sys.exit(1 if check and changed else 0)


if __name__ == "__main__":
    main()
