"""Builds the CX data feed served from GitHub Pages so Lovable (or any app) can render the same
hub and case components from one source. Run: python3 scripts/crm/build_crm_feed.py
Output: <CRM root>/data/{index.json,theme.css,logo.txt,<CODE>/hub.json,<CODE>/<NN-sector>.json}"""
import glob, json, os, re, sys
from urllib.parse import urljoin
from bs4 import BeautifulSoup
sys.path.insert(0, os.path.dirname(__file__))
from crm_content import STREAMS

ROOT = glob.glob("02-CRM-*")[0]
BASE = "https://nbnayak88.github.io/learning-township/" + ROOT + "/"
OUT = os.path.join(ROOT, "data"); os.makedirs(OUT, exist_ok=True)

def absolutize(tag, page_url):
    for a in tag.find_all(True):
        for attr in ("href", "src"):
            v = a.get(attr)
            if v and not re.match(r"^(https?:|data:|#|mailto:)", v):
                a[attr] = urljoin(page_url, v)

def page_blocks(path, page_url, drop_ids=()):
    soup = BeautifulSoup(open(path, encoding="utf-8").read(), "html.parser")
    main = soup.find("main")
    for s in main.find_all("script"): s.decompose()
    absolutize(main, page_url)
    blocks = []
    for ch in main.find_all(recursive=False):
        t = ch.find(["h1", "h2", "summary"])
        b = {"tag": ch.name, "class": ch.get("class", []), "id": ch.get("id"),
             "title": t.get_text(" ", strip=True) if t else ""}
        if ch.get("id") in drop_ids:
            b["native"] = ch.get("id"); b["html"] = ""
        else:
            b["html"] = str(ch)
        blocks.append(b)
    foot = soup.find("footer")
    if foot:
        for s in foot.find_all("script"): s.decompose()
    head_ev = soup.select_one("header .ev")
    return {"title": soup.title.get_text(), "eyebrow": head_ev.get_text(" ", strip=True) if head_ev else "",
            "blocks": blocks, "footer": str(foot) if foot else ""}, soup

index = {"base": BASE, "dataBase": BASE + "data/", "streams": []}
theme, logo = "", ""
for code, folder, pfx, title, product, _ in STREAMS:
    sdir = os.path.join(ROOT, folder)
    hub_path = os.path.join(sdir, "sectoral-case-studies", "index.html")
    entry = {"code": code, "prefix": pfx, "folder": folder, "title": title, "product": product,
             "status": "live" if os.path.exists(hub_path) else "planned", "sectors": []}
    if entry["status"] == "live":
        os.makedirs(os.path.join(OUT, code), exist_ok=True)
        hub_url = BASE + folder + "/sectoral-case-studies/"
        hub, soup = page_blocks(hub_path, hub_url)
        if not theme:
            theme = "\n".join(s.get_text() for s in soup.find_all("style"))
            m = re.search(r'<img src="(data:[^"]+)"', open(hub_path, encoding="utf-8").read()); logo = m.group(1) if m else ""
        json.dump(hub, open(os.path.join(OUT, code, "hub.json"), "w"), ensure_ascii=False)
        entry["hub"] = hub_url
        for sec in sorted(d for d in os.listdir(sdir) if re.match(r"\d\d-" + code + "-", d)):
            cases = glob.glob(os.path.join(sdir, sec, "05-Ultimate", "bootcamp", "*", "index.html"))
            if not cases: continue
            cdir = os.path.dirname(cases[0]); rel = os.path.relpath(cdir, ROOT).replace(os.sep, "/")
            curl = BASE + rel + "/"
            case, _ = page_blocks(cases[0], curl, drop_ids=("requirements",))
            case["pageUrl"] = curl
            case["specUrl"] = curl + "case.spec.json"
            case["downloads"] = {f: curl + f for f in os.listdir(cdir) if f.endswith((".xlsx", ".csv", ".zip"))}
            for sub in ("ai-codex", "ai-skills"):
                if os.path.isdir(os.path.join(cdir, sub)): case["downloads"][sub] = curl + sub + "/"
            json.dump(case, open(os.path.join(OUT, code, sec + ".json"), "w"), ensure_ascii=False)
            entry["sectors"].append({"slug": sec, "page": curl, "data": f"{code}/{sec}.json"})
    index["streams"].append(entry)
json.dump(index, open(os.path.join(OUT, "index.json"), "w"), indent=1, ensure_ascii=False)
open(os.path.join(OUT, "theme.css"), "w").write(theme)
open(os.path.join(OUT, "logo.txt"), "w").write(logo)
n = sum(len(s["sectors"]) for s in index["streams"])
print("streams", len(index["streams"]), "cases", n)
