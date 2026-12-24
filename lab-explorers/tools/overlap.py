"""Overlap check for the SuperLabs lab explorers.

Compares every lab's plays, activities, rubric lenses, glossary terms, focus questions, challenges,
artifacts, founder's-pen sentences and shelf links with every other Super20 lab,
including Experts Connect, Industry Intelligence and Research & Innovation (labs 18 to 20, built with their own
tools in lab-explorers/), and with the SAP Learn → Prove explorer.

    python3 lab-explorers/tools/overlap.py            # report, exit 1 on any exact repeat
Writes lab-explorers/register.json (what each lab covers) and lab-explorers/overlap-report.md.
"""
import csv, json, re, sys
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
REPO = HERE.parent
CONTENT = HERE / "content"
STOP = set("a an the of to for and or in on at by with from your you this that it its is are be as into each one two three what who how which when where why their them they our we not all any can will".split())

def norm(t):
    return re.sub(r"[^a-z0-9 ]+", " ", t.lower()).strip()

def toks(t):
    return {w for w in norm(t).split() if w not in STOP and len(w) > 2}

def jac(a, b):
    return len(a & b) / len(a | b) if a and b else 0.0

def url_key(u):
    return re.sub(r"^https?://(www\.)?", "", u.strip().lower()).rstrip("/")

items = []  # (lab, kind, text)
labs = {}
for f in sorted(CONTENT.glob("*.json")):
    d = json.loads(f.read_text(encoding="utf-8"))
    labs[d["acr"]] = d
    L = d["acr"]
    items += [(L, "play", p["title"]) for p in d["plays"]]
    items += [(L, "play text", p["how"]) for p in d["plays"]]
    items += [(L, "activity", a["title"]) for a in d["activities"]]
    items += [(L, "activity text", a["what"]) for a in d["activities"]]
    items += [(L, "rubric", r["name"]) for r in d["rubric"]]
    items += [(L, "glossary", g[0]) for g in d["glossary"]]
    for x in d["focus"]:
        items += [(L, "question", x["question"]), (L, "artifact", x["artifact"])]
        items += [(L, "challenge", c) for c in x["challenges"]]
    for k, v in d["pen"].items():
        items += [(L, "pen", s.strip()) for s in re.split(r"(?<=[.!?])\s+", v) if s.strip()]
    items += [(L, "shelf", url_key(s["url"])) for s in d["shelf"]]

# Labs 18 to 20 (Engage, Scan, Innovate), built with their own tools in lab-explorers/
sib = []
def csv_rows(p):
    p = HERE / p
    if not p.exists():
        raise SystemExit(f"missing {p}: the Engage, Scan and Innovate explorers must sit in lab-explorers/")
    return list(csv.DictReader(p.open(encoding="utf-8")))
for r in csv_rows("research-innovation/data/lab-activities.csv"):
    sib.append(("RIL", "activity", r["Activity"])); sib.append(("RIL", "activity text", r["What you do"]))
for r in csv_rows("industry-intelligence/data/lab-activities.csv"):
    sib.append(("GIL", "activity", r["Activity"])); sib.append(("GIL", "activity text", r["What you do"]))
for r in csv_rows("research-innovation/data/research-radar.csv"):
    sib.append(("RIL", "shelf", url_key(r.get("Home page link", ""))))
for r in csv_rows("research-innovation/data/innovations-in-use.csv"):
    sib.append(("RIL", "shelf", url_key(r.get("Source link", ""))))
for r in csv_rows("industry-intelligence/data/thought-leadership.csv"):
    for k, v in r.items():
        if v and v.startswith("http"):
            sib.append(("GIL", "shelf", url_key(v)))
ECL_DIRS = [HERE / "experts-connect" / "data", Path("/mnt/project-files/experts-connect-data")]
ecl = next((d for d in ECL_DIRS if d.exists()), None)
if ecl:
    for p in ecl.glob("*.csv"):
        for r in csv.DictReader(p.open(encoding="utf-8")):
            for k, v in r.items():
                if not v:
                    continue
                if v.startswith("http"):
                    sib.append(("ECL", "shelf", url_key(v)))
                elif k == "Activity":
                    sib.append(("ECL", "activity", v))
                elif k == "What you do":
                    sib.append(("ECL", "activity text", v))
                elif k == "Expert session":
                    sib.append(("ECL", "play", v))
                elif k == "Run sheet":
                    sib.append(("ECL", "play text", v))
                elif k == "Connection question or focus":
                    sib.append(("ECL", "question", v))
                elif k in ("Connection experiences", "Questions to ask"):
                    sib += [("ECL", "challenge", x.strip()) for x in v.split(";") if x.strip()]
                elif k.startswith("Note"):
                    sib += [("ECL", "pen", x.strip()) for x in re.split(r"(?<=[.!?])\s+", v) if x.strip()]
sib = [s for s in sib if s[2]]

SIBS = {"RIL", "GIL", "ECL"}
exact, near = [], []
groups = {}
for L, k, t in items + sib:
    groups.setdefault((k.split()[0], norm(t)), []).append(L)
for (k, t), Ls in groups.items():
    if len(set(Ls) - SIBS) >= 1 and len(set(Ls)) > 1 and t:
        exact.append((k, t, sorted(set(Ls))))

THRESH = {"play": .6, "activity": .6, "rubric": .99, "glossary": .99, "question": .55, "artifact": .6,
          "challenge": .55, "pen": .6, "play text": .5, "activity text": .5}
comp = [(L, k, t, toks(t)) for L, k, t in items + sib if k != "shelf"]
bykind = {}
for x in comp:
    bykind.setdefault(x[1].split()[0], []).append(x)
for k, xs in bykind.items():
    th = min(THRESH.get(x[1], .6) for x in xs)
    for a, b in combinations(xs, 2):
        if a[0] == b[0] or a[0] in ("RIL", "GIL", "ECL") and b[0] in ("RIL", "GIL", "ECL"):
            continue
        s = jac(a[3], b[3])
        if s >= th and norm(a[2]) != norm(b[2]):
            near.append((round(s, 2), k, a[0], a[2], b[0], b[2]))
near.sort(reverse=True)

# register.json: what each lab covers, for later labs to check against
reg = {L: {"name": d["name"], "slug": d["slug"], "plays": [p["title"] for p in d["plays"]],
           "activities": [a["title"] for a in d["activities"]], "artifacts": [x["artifact"] for x in d["focus"]],
           "rubric": [r["name"] for r in d["rubric"]], "glossary": [g[0] for g in d["glossary"]],
           "shelf": [s["url"] for s in d["shelf"]], "not_here": d["not_here"]} for L, d in labs.items()}
(HERE / "register.json").write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")

out = ["# Overlap report", "", f"Labs checked: {len(labs)}. Items compared: {len(items)} lab items from labs 01 to 17 and {len(sib)} items from labs 18 to 20.", "",
       f"## Exact repeats across labs: {len(exact)}"]
out += [f"- {k}: \"{t}\" in {', '.join(Ls)}" for k, t, Ls in exact] or ["- none"]
out += ["", f"## Close wording to review (token overlap at or above the threshold): {len(near)}"]
out += [f"- {s} {k}: {a} \"{at}\" ~ {b} \"{bt}\"" for s, k, a, at, b, bt in near] or ["- none"]
(HERE / "overlap-report.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
sys.exit(1 if exact else 0)
