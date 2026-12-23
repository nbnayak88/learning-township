"""Build sap-explorer/data/sap-learn-prove-explorer.xlsx from the data embedded in sap-explorer/index.html.

Run from the repository root after any refresh of the explorer data:
    python3 sap-explorer/tools/build-excel.py
"""
import json, re, sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.drawing.image import Image as XLImage
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "index.html"
OUT = ROOT / "data" / "sap-learn-prove-explorer.xlsx"
LOGO = ROOT / "tools" / "sla-logo-160.png"

s = PAGE.read_text(encoding="utf-8")
i = s.index('<script id="d"'); j = s.index(">", i) + 1; k = s.index("</script>", j)
D = json.loads(s[j:k])
m = re.search(r"const checked=new Set\(\[(.*?)\]\)", s)
CHECKED = set(re.findall(r"'([^']+)'", m.group(1))) if m else set()
asof = re.search(r"(\d{1,2} \w{3} \d{4}) · Checked pages", s)
ASOF = asof.group(1) if asof else ""

LV = {"B": "Beginner", "I": "Intermediate", "A": "Advanced"}
CAT = D["cat"]
SER = D["series"]

FONT = "Comfortaa"
HEAD_FILL = PatternFill("solid", fgColor="2E5A12")
BAND_FILL = PatternFill("solid", fgColor="F3F9E6")
TITLE_FILL = PatternFill("solid", fgColor="0B0B0B")
head_font = Font(name=FONT, bold=True, color="FFFFFF", size=10)
body_font = Font(name=FONT, size=10)
link_font = Font(name=FONT, size=10, color="2E5A12", underline="single")

wb = Workbook()

def sheet(title, headers, rows, widths, link_cols=()):
    ws = wb.create_sheet(title)
    ws.append(headers)
    for c in ws[1]:
        c.font = head_font; c.fill = HEAD_FILL
        c.alignment = Alignment(vertical="center", wrap_text=True)
    ws.row_dimensions[1].height = 30
    for r in rows:
        ws.append(r)
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.font = body_font
            c.alignment = Alignment(vertical="top", wrap_text=True)
        if row[0].row % 2 == 0:
            for c in row:
                c.fill = BAND_FILL
    for col in link_cols:
        for (cell,) in ws.iter_rows(min_row=2, min_col=col, max_col=col):
            if cell.value:
                cell.hyperlink = cell.value; cell.font = link_font
    for n, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(n)].width = w
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = ws.dimensions
    return ws

def streams_for(test):
    return ", ".join(x["code"] for x in SER if test(x))

# SAP courses
courses = []
for cid, title, slug, code, time, access, area in D["courses"]:
    courses.append([cid, title, code or "", area or "", time or "", access or "",
                    "Page checked" if cid in CHECKED else "Pending review",
                    "Yes" if re.match(r"^Stay Certified", title, re.I) else "No",
                    "https://learning.sap.com/courses/" + slug])
courses.sort(key=lambda r: (r[2] == "", r[2], r[1]))

journeys = []
for jn in D["journeys"]:
    journeys.append([jn["id"], jn["t"], LV.get(jn["lv"], jn["lv"]), jn["h"],
                     " · ".join(CAT[c] for c in jn["c"]) or "Cross-product",
                     streams_for(lambda x: jn["id"] in x["jp"]),
                     streams_for(lambda x: jn["id"] in x["js"]), jn["u"]])

certs = []
for c in D["certs"]:
    certs.append([c.get("version") or c["id"], c["title"], c["level"],
                  streams_for(lambda x: c["id"] in x["direct"]),
                  streams_for(lambda x: c["id"] in x["related"]),
                  streams_for(lambda x: c["id"] in x["adjacent"]), c["url"]])

jh = {jn["id"]: jn["h"] for jn in D["journeys"]}
streams = []
for x in SER:
    streams.append([x["code"], x["domain"], D["domains"][x["domain"]], x["title"],
                    ", ".join(x["direct"]) or "No direct SAP exam", ", ".join(x["related"]), ", ".join(x["adjacent"]),
                    len(x["jp"]), len(x["js"]), round(sum(jh[i] for i in x["jp"] + x["js"]), 1),
                    sum(1 for r in courses if r[2] == x["code"])])

# About sheet
ws = wb.active; ws.title = "About"
ws.column_dimensions["A"].width = 16; ws.column_dimensions["B"].width = 100
if LOGO.exists():
    img = XLImage(str(LOGO)); img.width = img.height = 96; ws.add_image(img, "A1")
for r in range(1, 6):
    ws.row_dimensions[r].height = 20
ws["B2"] = "SAP Learn → Prove Explorer · SuccessLabs Academy"; ws["B2"].font = Font(name=FONT, bold=True, size=16, color="2E5A12")
ws["B3"] = "Architecting Experiences for a Better World"; ws["B3"].font = Font(name=FONT, italic=True, size=11, color="4A5560")
info = [
    ("Catalog date", ASOF or "See the explorer page"),
    ("Streams", f"{len(streams)} streams across {len(D['domains'])} enterprise domains"),
    ("SAP courses", f"{len(courses)} courses: {sum(r[5]=='Free' for r in courses)} Free, {sum(r[5]=='Gated' for r in courses)} Gated; {sum(r[6]=='Page checked' for r in courses)} pages checked"),
    ("Learning journeys", f"{len(journeys)} journeys"),
    ("Certifications", f"{len(certs)} certifications"),
    ("Page checked", "The course page was opened on SAP Learning and confirmed."),
    ("Pending review", "Catalog entry not yet opened on SAP Learning; availability and version still to confirm."),
    ("Free / Gated", "Access label from the SAP Learning catalog: Gated courses are not listed as free."),
    ("Stream column", "Stream suggestions are based on course titles. Review before publishing a learning path."),
    ("Before booking", "Confirm the current exam version with SAP before booking an exam."),
]
r = 7
for kname, val in info:
    ws.cell(r, 1, kname).font = Font(name=FONT, bold=True, size=10, color="2E5A12")
    ws.cell(r, 2, val).font = body_font
    ws.cell(r, 2).alignment = Alignment(wrap_text=True, vertical="top")
    r += 1
ws.sheet_view.showGridLines = False

sheet("Streams", ["Stream", "Domain", "Domain name", "Course title", "Direct certifications", "Related certifications",
                  "Nearest certifications", "Primary journeys", "Supporting journeys", "Journey hours", "SAP courses suggested"],
      streams, [9, 8, 30, 46, 30, 26, 26, 10, 11, 10, 12])
sheet("SAP Courses", ["Course ID", "Course title", "Stream (suggested)", "Product area", "Duration", "Access", "Review status",
                      "Stay certified", "SAP Learning link"], courses, [16, 60, 12, 26, 11, 9, 15, 10, 60], link_cols=(9,))
sheet("Learning Journeys", ["Journey ID", "Learning journey", "Level", "Hours", "Product areas", "Primary for streams",
                            "Supporting for streams", "SAP Learning link"], journeys, [12, 60, 13, 8, 34, 24, 30, 60], link_cols=(8,))
sheet("Certifications", ["Exam code", "Certification", "Level", "Direct for streams", "Related for streams",
                         "Nearest for streams", "SAP Learning link"], certs, [17, 60, 20, 24, 24, 24, 60], link_cols=(7,))

OUT.parent.mkdir(parents=True, exist_ok=True)
wb.save(OUT)
print(OUT, len(streams), len(courses), len(journeys), len(certs), "checked", len(CHECKED))
