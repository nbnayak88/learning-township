# -*- coding: utf-8 -*-
"""Build the course library website from each course's course.json.

Writes two copies of the same single-page site:
  ../site/    for GitHub Pages (Success AI script added, file links relative to the repo)
  ../claude/  for the claude.ai artifact (file links point to GitHub Pages)
Each has index.html, data/index.json, data/<slug>.json and assets/sla-logo-160.png.
"""
import os, json, glob, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
DOMAINS = [("hr", "HR", "Workforce Monday"), ("cx", "CX / CRM", "Revenue Tuesday"), ("fi", "Finance", "Finance Wednesday"),
           ("proc", "Procurement", "Procurement Thursday"), ("scm", "Supply Chain", "Supply Chain Friday"),
           ("btm", "Business Transformation", "Transformation Saturday"), ("lit", "Leadership and Identity", "Source Sunday")]
PAGES = "https://nbnayak88.github.io/learning-township/"
SUCCESS_AI = '<script src="https://nbnayak88.github.io/learning-township/assets/success-ai.js" defer></script>'

found = {}
for cj in glob.glob(os.path.join(ROOT, "0*", "*-3-Day-Course", "course.json")):
    c = json.load(open(cj)); folder = os.path.dirname(cj); rel = os.path.relpath(folder, ROOT)
    dom = c['code'].split('-')[0].lower(); slug = f"{dom}-{c['flavour'].lower()}"
    c['slug'] = slug
    for u in c['units']:
        k = u['key']; u['md'] = open(os.path.join(folder, k, f"{k}.md")).read()
        u['files'] = [(f"{k} Word document", f"{rel}/{k}/{k}.docx", "file"), (f"{k} coach PowerPoint", f"{rel}/{k}/{k}.pptx", "file"), (f"{k} student PowerPoint", f"{rel}/{k}/{k}_Student.pptx", "file"),
                      ("Student timings (.md)", f"{rel}/{k}/{k}_Student.md", "file"),
                      (f"{k} Excel tracker", f"{rel}/{k}/{k}_Tracker.xlsx", "file"), (f"{k} Markdown", f"{rel}/{k}/{k}.md", "file"),
                      ("Mind map (SVG)", f"{rel}/{k}/{k}_MindMap.svg", "file"), ("Mind map (PNG)", f"{rel}/{k}/{k}_MindMap.png", "file"),
                      ("Quiz (.md)", f"{rel}/{k}/{k}_Quiz.md", "file"), ("Social teaser (.md)", f"{rel}/{k}/{k}_Social_Teaser.md", "file"),
                      ("Video scripts folder", f"{rel}/{k}/Scripts", "folder"), ("Artifacts folder", f"{rel}/{k}/Artifacts", "folder")]
    c['files'] = [("Full course Word document", f"{rel}/Course/Course_Full.docx", "file"), ("Full course PowerPoint", f"{rel}/Course/Course_Full.pptx", "file"),
                  ("Course tracker (Excel)", f"{rel}/Course/Course_Tracker.xlsx", "file"), ("Full course Markdown", f"{rel}/Course/Course_Full.md", "file"),
                  ("Course trailer (.md)", f"{rel}/Course/Course_Trailer.md", "file"), ("Course mind map (SVG)", f"{rel}/Course/Course_MindMap.svg", "file"),
                  ("Course README", f"{rel}/README.md", "file"), ("Whole course folder", rel, "folder")]
    found[slug] = c

idx = dict(domains=[])
for code, name, day in DOMAINS:
    cs = [found[f"{code}-{f}"] for f in ("consulting", "architect") if f"{code}-{f}" in found]
    idx['domains'].append(dict(name=name, day=day, courses=[dict(slug=c['slug'], short=c['short'], title=c['title'], tagline=c['tagline'], accent=c['accent']) for c in cs]))

tpl = open(os.path.join(HERE, "site_template.html")).read()
for target, out, files, extra in [("pages", "site", "../../", SUCCESS_AI), ("claude", "claude", PAGES, "")]:
    o = os.path.join(HERE, "..", out); shutil.rmtree(o, ignore_errors=True); os.makedirs(o + "/data"); os.makedirs(o + "/assets")
    shutil.copy(os.path.join(HERE, "sla-logo-160.png"), o + "/assets/sla-logo-160.png")
    shutil.copytree(os.path.join(HERE, "icons"), o + "/assets/icons", ignore=shutil.ignore_patterns("LICENSE*"))
    json.dump(idx, open(o + "/data/index.json", "w"), ensure_ascii=False)
    for slug, c in found.items(): json.dump(c, open(f"{o}/data/{slug}.json", "w"), ensure_ascii=False)
    open(o + "/index.html", "w").write(tpl.replace("%%TARGET%%", target).replace("%%FILES%%", files).replace("%%SUCCESSAI%%", extra))
print("courses:", sorted(found))
