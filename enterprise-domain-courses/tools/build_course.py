# -*- coding: utf-8 -*-
"""Build the full ILH deliverable pack for one course.

Usage: python3 build_course.py <spec module name> <output folder>
Spec modules live in ../specs. Output: Course/, Day1-3/, Bonus1-3/ with
.md, .docx, .pptx, .xlsx, mind map (.svg/.png/.md), quiz, social teaser,
per-video scripts and artifacts, plus a README with the ILH compliance check.
"""
import sys, os, re, html, importlib, random, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "specs"))
import ilh
import student
import visual

S = importlib.import_module(sys.argv[1]).SPEC
OUT = sys.argv[2]
LOGO = os.path.join(HERE, "sla-logo-512.png"); LOGO_S = os.path.join(HERE, "sla-logo-160.png")
FONT = "Comfortaa"; INK = "1F2A44"; ACC = S['accent']; SOFT = S['accent_soft']
units = ilh.compose(S)
JSON_ONLY = os.environ.get("ILH_JSON_ONLY") == "1"
EXPORT = dict(code=S['code'], title=S['title'], short=S['short'], flavour=S['flavour'], tagline=S['tagline'], summary=S['summary'],
              audience=S['audience'], flavour_line=S['flavour_line'], accent=S['accent'], accent_soft=S['accent_soft'], units=[], course={})
COMPLIANCE = ilh.check(S, units)
TITLE = S['title']
os.makedirs(OUT, exist_ok=True)


def slug(s):
    return re.sub(r'[^A-Za-z0-9]+', '_', s).strip('_')


def plain(s):
    return s.replace("**", "")


# ---------------------------------------------------------------- artifacts
def artifacts_for(u):
    k = u['key']; A = []
    if k == "Day1":
        A.append(dict(title="Self-Discovery Worksheet", intro=f"Complete this during Day 1 Video 3. It's your starting point for {S['short']}.",
                      fields=S['self_discovery']))
        A.append(dict(title="Goal Card", intro="Write it, sign it, keep it where you'll see it every day (Day 1 Video 4).",
                      fields=[f"My 90-day goal: {S['goal_sentence']}", "Why this matters to me", "My first small action this week",
                              "The date I'll review this card", "My accountability partner", "Signature and date"]))
        A.append(dict(title="Code of Honour and Community Guidelines", intro="Read it, agree to it, and post \"I'm in\" in the Telegram thread (Day 1 Video 5).",
                      bullets=["We honour time, truth and each other.", "We share what we learn and credit our sources.", S['honour_line'],
                               "Do: share notes after every video, ask real questions, help one person every day.",
                               "Don't: spam, pitch, post employer or client secrets, or go silent on your partner."]))
        A.append(dict(title="Accountability Partner Agreement", intro="Agree this with your partner before Day 2.",
                      fields=["Partner name and channel", "When we send notes (after every video / end of day)",
                              "What we do if one of us falls behind", "Our shared finish date for all 24 videos"]))
    elif k == "Day2":
        A.append(dict(title="Top 10 Skills Scorecard", intro="Rate yourself 1 to 5 now (Day 2 Video 1) and again after Day 3.",
                      table=[["#", "Skill", "Today (1-5)", "After Day 3 (1-5)", "Evidence"]] + [[str(i+1), a, "", "", ""] for i, (a, b) in enumerate(S['skills'])]))
        for c in S['concepts'][:3]: A.append(c['artifact'])
        A.append(dict(title="Acceleration Plan", intro="Pick the two principles you'll apply this week (Day 2 Video 5).",
                      table=[["Principle", "What I'll do", "By when"]] + [[p, "", ""] for p, d in S['acceleration']['principles']]))
    elif k == "Day3":
        for c in S['concepts'][3:]: A.append(c['artifact'])
        A.append(dict(title="Stage Tracker", intro="Mark where you are today and the date you aim to reach each stage (Day 3 Video 4).",
                      table=[["Stage", "Time", "Skills", "Traits", "You're there when", "Target date"]] +
                            [[f"{s['label']} ({s['name']})", s['time'], s['skills'], s['traits'], s['outcome'], ""] for s in S['stages']]))
        A.append(dict(title="Commitment Pledge", intro="Sign it and post it in the comments (Day 3 Video 4).",
                      bullets=["I commit to focus, effort and dedication, and I'll follow the system even when I think I know better.",
                               "The stage I'm aiming for: ______ by ______ (date).", "The one habit I'll keep every day: ______",
                               "Signed: ______   Date: ______"]))
        A.append(dict(title="Certification Waitlist Page", intro="Copy for the L3 certification and coaching waitlist page (Day 3 Video 5).",
                      bullets=[f"Headline: {S['waitlist']['headline']}", f"Who it's for: {S['waitlist']['who']}",
                               f"What you get: {S['waitlist']['what']}", f"Waitlist / Zoom showcase link: [{S['links']['waitlist']}]",
                               "Button text: Join the waitlist"]))
    else:
        b = S['bonuses'][int(k[-1]) - 1]
        A.append(dict(title=f"Worksheet: {b['worksheet']['title']}", intro=b['worksheet']['intro'],
                      table=b['worksheet'].get('table'), fields=b['worksheet'].get('fields')))
        A.append(dict(title="Assignment", intro=b['assignment'],
                      bullets=[f"Rubric: {r}" for r in b['rubric']] + ["Submit: post it in the comments or the Telegram thread and tag your partner."]))
        A.append(dict(title=f"Codex: {b['tool']}", intro=b['codex']['intro'], bullets=b['codex']['items']))
    return A


def art_md(a):
    L = [f"# {a['title']}", "", f"*{TITLE}*", "", a['intro'], ""]
    if a.get('table'):
        t = a['table']; L += ["| " + " | ".join(t[0]) + " |", "|" + "---|" * len(t[0])] + ["| " + " | ".join(r) + " |" for r in t[1:]] + [""]
    for f in a.get('fields') or []: L.append(f"- {f}: ________")
    for b in a.get('bullets') or []: L.append(f"- {b}")
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------- quizzes
def quiz_for(u):
    k = u['key']
    if k == "Day1": Q = S['quiz']['Day1']
    elif k == "Day2":
        Q = [S['quiz']['skills']] + [q for c in S['concepts'][:3] for q in c['quiz']] + [S['quiz']['acceleration']]
    elif k == "Day3":
        Q = [q for c in S['concepts'][3:] for q in c['quiz']] + [S['quiz']['stages'], S['quiz']['connect']]
    else: Q = S['bonuses'][int(k[-1]) - 1]['quiz']
    rnd = random.Random(k + S['code']); out = []
    for q, opts in Q:  # first option is the correct one
        order = list(range(len(opts))); rnd.shuffle(order)
        out.append((q, [opts[i] for i in order], order.index(0)))
    return out


def quiz_md(u, Q):
    L = [f"# {u['label']}: Quiz", "", f"*{TITLE}*", ""]
    for i, (q, o, a) in enumerate(Q):
        L += [f"**Q{i+1}. {q}**"] + [f"- {'ABCD'[j]}. {x}" for j, x in enumerate(o)] + [""]
    L += ["**Answer key:** " + ", ".join(f"Q{i+1} {'ABCD'[a]}" for i, (q, o, a) in enumerate(Q))]
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------- teaser
def teaser_md(u):
    t = S['teaser'][u['key']]
    L = [f"# {u['label']}: Social media teaser", "", f"*{TITLE}*", "", f"**Hook:** {t['hook']}", "", "**Caption**", "", t['caption'], "",
         "**20-second reel**", ""]
    L += [f"- 0-3s: {t['hook']}", f"- 3-12s: {t['middle']}", f"- 12-17s: {t['turn']}", "- 17-20s: Link in bio. Join the Inner Circle.", "",
          f"**Hashtags:** {S['hashtags']}", "", "Draft only. Nothing has been posted."]
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------- markdown
def video_md(v, level="###"):
    L = [f"{level} {v['id']}: {v['title']}", f"*Duration: {v['dur']} · Purpose: {v['purpose']}*", "", "**Beats**", ""] + ilh._bullets(v['beats'])
    L += ["", "**Coach's script**", ""] + [p + "\n" for p in v['script']]
    L += [f"**On-screen / slide cues:** {'; '.join(v['cues'])}", f"**Closing CTA:** {v['cta']}", "", "---", ""]
    return L


def unit_md(u, A, Q):
    L = [f"# {u['label']}", f"*{TITLE}: {S['tagline']}*", "", "## Outline", "",
         "| Video | Title | Duration | Purpose | CTA |", "|---|---|---|---|---|"]
    L += [f"| {v['id']} | {v['title']} | {v['dur']} | {v['purpose']} | {v['cta']} |" for v in u['videos']]
    L += ["", "## Coach scripts", ""]
    for v in u['videos']: L += video_md(v)
    L += ["## Artifacts", ""] + [f"- [{a['title']}](Artifacts/{slug(a['title'])}.md)" for a in A]
    L += ["", f"## Quiz", "", f"See [{u['key']}_Quiz.md]({u['key']}_Quiz.md) ({len(Q)} questions)."]
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------- mind map
def mindmap(path_base, title, center, branches):
    n = len(branches); W, H = 1700, 1050; cx, cy = W / 2, H / 2 + 20
    pos_sets = {3: [(330, 330), (1370, 330), (850, 880)], 5: [(330, 290), (850, 190), (1370, 290), (1370, 790), (330, 790)],
                6: [(330, 280), (850, 200), (1370, 280), (1370, 800), (850, 900), (330, 800)]}
    pos = pos_sets[n]
    cols = [f"#{c}" for c in S['palette']]
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Comfortaa, DejaVu Sans, Arial, sans-serif">',
           f'<rect width="{W}" height="{H}" fill="#{SOFT}"/>',
           f'<text x="{cx}" y="54" text-anchor="middle" font-size="28" font-weight="bold" fill="#{INK}">{html.escape(title)}</text>']
    for (x, y), c in zip(pos, cols):
        svg.append(f'<path d="M{cx},{cy} Q{(cx + x) / 2},{cy} {x},{y}" stroke="{c}" stroke-width="5" fill="none"/>')
    svg.append(f'<ellipse cx="{cx}" cy="{cy}" rx="170" ry="78" fill="#{ACC}"/>')
    svg.append(f'<text x="{cx}" y="{cy - 8}" text-anchor="middle" font-size="25" font-weight="bold" fill="white">{html.escape(center[0])}</text>')
    svg.append(f'<text x="{cx}" y="{cy + 24}" text-anchor="middle" font-size="18" fill="white">{html.escape(center[1])}</text>')
    def cut(t, n):
        return t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + "…"
    for (x, y), (bt, items), c in zip(pos, branches, cols):
        items = [cut(i, 50) for i in items]
        head = bt.split(" ", 1); l1 = head[0]; l2 = cut(head[1], 44) if len(head) > 1 else ""
        bw = 440; hh = 58; bh = hh + 10 + 25 * len(items); bx = x - bw / 2; by = y - 40 if y < cy else y - bh + 40
        svg.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="16" fill="white" stroke="{c}" stroke-width="3"/>')
        svg.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{hh}" rx="16" fill="{c}"/>')
        svg.append(f'<text x="{x}" y="{by + 24}" text-anchor="middle" font-size="16" font-weight="bold" fill="white">{html.escape(l1)}</text>')
        svg.append(f'<text x="{x}" y="{by + 46}" text-anchor="middle" font-size="15" fill="white">{html.escape(l2)}</text>')
        for i, b in enumerate(items):
            svg.append(f'<text x="{bx + 14}" y="{by + hh + 24 + 25 * i}" font-size="14.5" fill="#{INK}">• {html.escape(b)}</text>')
    svg.append(f'<text x="{cx}" y="{H - 22}" text-anchor="middle" font-size="15" fill="#{INK}">SuccessLabs Academy · Architecting Experiences for a Better World</text></svg>')
    open(path_base + ".svg", "w").write("\n".join(svg))
    if not JSON_ONLY: subprocess.run(["soffice", "--headless", "--convert-to", "png", "--outdir", os.path.dirname(path_base), path_base + ".svg"],
                   check=False, capture_output=True, timeout=180)
    md = [f"# {title}: mind map", "", f"- **{center[0]}** ({center[1]})"]
    for bt, items in branches: md += [f"  - **{bt}**"] + [f"    - {i}" for i in items]
    open(path_base + ".md", "w").write("\n".join(md) + "\n")


# ---------------------------------------------------------------- docx
from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


def new_doc(title, sub):
    d = Document()
    for sn in ["Normal", "Heading 1", "Heading 2", "Heading 3", "Title"]:
        s = d.styles[sn]; s.font.name = FONT
        rpr = s.element.get_or_add_rPr(); rf = rpr.find(qn('w:rFonts'))
        if rf is None: rf = OxmlElement('w:rFonts'); rpr.append(rf)
        for a in ['w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia']: rf.set(qn(a), FONT)
        if sn != "Normal": s.font.color.rgb = RGBColor.from_string(ACC)
    d.styles["Normal"].font.size = Pt(10.5)
    sec = d.sections[0]; sec.different_first_page_header_footer = True
    hp = sec.header.paragraphs[0]; hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT; hp.add_run().add_picture(LOGO_S, width=Cm(1.3))
    fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fr = fp.add_run(f"{TITLE} · SuccessLabs Academy"); fr.font.size = Pt(8)
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.add_run().add_picture(LOGO, width=Inches(2.6))
    t = d.add_paragraph(); t.alignment = WD_ALIGN_PARAGRAPH.CENTER; r = t.add_run(title); r.bold = True; r.font.size = Pt(24); r.font.color.rgb = RGBColor.from_string(ACC)
    s2 = d.add_paragraph(); s2.alignment = WD_ALIGN_PARAGRAPH.CENTER; r = s2.add_run(sub); r.font.size = Pt(13)
    s3 = d.add_paragraph(); s3.alignment = WD_ALIGN_PARAGRAPH.CENTER; r = s3.add_run(S['tagline']); r.italic = True; r.font.size = Pt(12)
    d.add_page_break(); return d


def rich(d, text, style=None):
    p = d.add_paragraph(style=style)
    for i, part in enumerate(re.split(r'\*\*', text)):
        if part: r = p.add_run(part); r.bold = (i % 2 == 1)
    return p


def table(d, rows):
    t = d.add_table(rows=0, cols=len(rows[0])); t.style = "Light Grid Accent 1"
    for ri, r in enumerate(rows):
        cells = t.add_row().cells
        for ci, v in enumerate(r):
            cells[ci].text = str(v)
            if ri == 0:
                for run in cells[ci].paragraphs[0].runs: run.bold = True
    d.add_paragraph()


def doc_video(d, v):
    d.add_heading(f"{v['id']}: {v['title']}", 2)
    rich(d, f"**Duration:** {v['dur']}   **Purpose:** {v['purpose']}")
    d.add_heading("Beats", 3)
    for b in v['beats']: d.add_paragraph(b, style="List Bullet")
    d.add_heading("Coach's script", 3)
    for p in v['script']:
        if p.startswith("- "): rich(d, p[2:], "List Bullet")
        else: rich(d, p)
    rich(d, f"**On-screen / slide cues:** {'; '.join(v['cues'])}")
    rich(d, f"**Closing CTA:** {v['cta']}")


def doc_art(d, a):
    d.add_heading(a['title'], 2); d.add_paragraph(a['intro'])
    if a.get('table'): table(d, a['table'])
    for f in a.get('fields') or []: d.add_paragraph(f"{f}: ____________________", style="List Bullet")
    for b in a.get('bullets') or []: d.add_paragraph(b, style="List Bullet")


def doc_quiz(d, Q):
    for i, (q, o, a) in enumerate(Q):
        rich(d, f"**Q{i+1}. {q}**")
        for j, x in enumerate(o): d.add_paragraph(f"{'ABCD'[j]}. {x}", style="List Bullet")
    rich(d, "**Answer key:** " + ", ".join(f"Q{i+1} {'ABCD'[a]}" for i, (q, o, a) in enumerate(Q)))


# ---------------------------------------------------------------- pptx
from pptx import Presentation
from pptx.util import Inches as PI, Pt as PP
from pptx.dml.color import RGBColor as PR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR


BG_C = os.path.join(HERE, "bg_content.jpg"); BG_B = os.path.join(HERE, "bg_bright.jpg")
PFONT = "Comfortaa"; BLACK = "0B0B0B"; LIME = "A8E05A"; WHITE = "FFFFFF"
FOOT = f"SuccessLabs Academy | ILH Course | {TITLE}"


def tc(t):
    """Title Case for headings: every word starts with a capital, the rest is kept as written."""
    return re.sub(r"(^|[\s(/\-:·])([a-z])(?=\S)", lambda m: m.group(1) + m.group(2).upper(), plain(t))


class Deck:
    """sla-ppt style: green gradient background, black chip with lime text, white title,
    white rounded card for the body, logo top right, footer and slide number on every slide."""
    def __init__(s, chip=""):
        s.rec = []; s.chip = chip; s.n = 0
        s.p = Presentation(); s.p.slide_width = PI(13.333); s.p.slide_height = PI(7.5); s.blank = s.p.slide_layouts[6]

    def tx(s, sl, x, y, w, h, text, size=20, bold=False, color=BLACK, align=PP_ALIGN.LEFT, anchor=None):
        tb = sl.shapes.add_textbox(PI(x), PI(y), PI(w), PI(h)); tf = tb.text_frame; tf.word_wrap = True
        if anchor is not None: tf.vertical_anchor = anchor
        lines = text if isinstance(text, list) else [text]
        for i, line in enumerate(lines):
            para = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); para.alignment = align
            r = para.add_run(); r.text = plain(line); r.font.size = PP(size); r.font.bold = bold; r.font.name = PFONT
            r.font.color.rgb = PR.from_string(color); para.space_after = PP(6)
        return tb

    def pill(s, sl, x, y, w, h, text, size=13, fill=BLACK, color=LIME, bold=True):
        sh = sl.shapes.add_shape(5, PI(x), PI(y), PI(w), PI(h)); sh.adjustments[0] = 0.5
        sh.fill.solid(); sh.fill.fore_color.rgb = PR.from_string(fill); sh.line.fill.background(); sh.shadow.inherit = False
        tf = sh.text_frame; tf.word_wrap = True; tf.margin_left = tf.margin_right = PI(0.15); tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE; para = tf.paragraphs[0]; para.alignment = PP_ALIGN.CENTER
        r = para.add_run(); r.text = plain(text); r.font.size = PP(size); r.font.bold = bold; r.font.name = PFONT; r.font.color.rgb = PR.from_string(color)
        return sh

    def base(s, bright=False, logo=True):
        sl = s.p.slides.add_slide(s.blank); s.n += 1
        sl.shapes.add_picture(BG_B if bright else BG_C, 0, 0, s.p.slide_width, s.p.slide_height)
        if logo: sl.shapes.add_picture(LOGO_S, PI(12.0), PI(0.3), height=PI(1.0))
        s.tx(sl, 0.67, 6.98, 10.4, 0.4, FOOT, 11, True, WHITE)
        s.pill(sl, 12.2, 6.98, 0.75, 0.34, str(s.n), 11)
        return sl

    def card(s, sl, lines, x=0.67, y=1.95, w=12.0, h=4.85, size=None):
        c = sl.shapes.add_shape(5, PI(x), PI(y), PI(w), PI(h)); c.adjustments[0] = 0.06
        c.fill.solid(); c.fill.fore_color.rgb = PR.from_string(WHITE); c.line.fill.background(); c.shadow.inherit = False
        n = sum(len(l) for l in lines) + 40 * len(lines)
        size = size or (22 if n < 380 else 20 if n < 520 else 18 if n < 680 else 16 if n < 860 else 14)
        body = [(plain(l) if re.match(r"^(\d+\.|Q\d+\.|•)", plain(l)) else "• " + plain(l)) for l in lines]
        s.tx(sl, x + 0.3, y + 0.25, w - 0.6, h - 0.45, body, size, False, BLACK)

    def cover(s, title, sub, big=True):
        subs = [plain(x) for x in (sub if isinstance(sub, list) else [sub])]
        s.rec.append(dict(kind="cover", title=tc(title), lines=subs, foot=FOOT))
        sl = s.base(bright=True, logo=False)
        sl.shapes.add_picture(LOGO, PI(5.42), PI(0.45), height=PI(2.5))
        s.tx(sl, 0.8, 3.1, 11.7, 1.3, tc(title), 38, True, WHITE, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
        y = 4.5
        for line in subs[:3]:
            w = min(11.5, 0.6 + 0.115 * len(line)); s.pill(sl, (13.333 - w) / 2, y, w, 0.5, line, 16, BLACK, WHITE, False); y += 0.65
        return sl

    def header(s, sl, chip, title, size=28):
        s.pill(sl, 0.67, 0.42, min(6.5, 0.6 + 0.12 * len(chip)), 0.4, chip, 12)
        s.tx(sl, 0.67, 0.9, 11.0, 1.0, tc(title), size if len(title) < 60 else size - 4, True, WHITE)

    def content(s, title, lines, notes=None, size=None, chip=None):
        lines = [plain(x) for x in lines[:10]]
        kind, items = visual.plan(lines)
        s.rec.append(dict(kind="content", chip=chip or s.chip, title=tc(title), lines=lines, layout=kind, items=items, notes=notes or "", foot=FOOT))
        sl = s.base(); s.header(sl, chip or s.chip, title)
        visual.draw(sl, kind, items)
        if notes: sl.notes_slide.notes_text_frame.text = notes
        return sl

    def timeline(s, title, segs, chip=None, notes=None):
        s.rec.append(dict(kind="content", chip=chip or s.chip, title=tc(title), lines=[f"{x['label']} {x['title']}" for x in segs], layout="timeline", items=segs, notes=notes or "", foot=FOOT))
        sl = s.base(); s.header(sl, chip or s.chip, title)
        visual.draw_timeline(sl, segs)
        return sl

    def segment(s, stamp, video, title, lines, notes=None):
        lines = [plain(x) for x in lines]
        kind, items = visual.plan(lines)
        s.rec.append(dict(kind="segment", stamp=stamp, video=video, title=tc(title), lines=lines, layout=kind, items=items, foot=FOOT))
        sl = s.base()
        s.pill(sl, 0.67, 0.42, 2.4, 0.44, stamp, 15)
        s.tx(sl, 3.25, 0.45, 8.4, 0.42, video, 14, True, WHITE)
        s.tx(sl, 0.67, 0.95, 11.0, 1.0, tc(title), 28 if len(title) < 60 else 24, True, WHITE)
        visual.draw(sl, kind, items)
        if notes: sl.notes_slide.notes_text_frame.text = notes
        return sl

    def divider(s, top, title, sub, segs):
        s.rec.append(dict(kind="divider", chip=top, title=tc(title), sub=sub, lines=[f"{x['label']}  {x['title']}" for x in segs], layout="timeline", items=segs, foot=FOOT))
        sl = s.base(bright=True)
        s.pill(sl, 0.67, 0.42, min(6.5, 0.6 + 0.13 * len(top)), 0.44, top, 14)
        s.tx(sl, 0.67, 0.95, 8.2, 1.0, tc(title), 32 if len(title) <= 26 else 26 if len(title) <= 38 else 20 if len(title) <= 58 else 17, True, WHITE)
        s.pill(sl, 9.0, 1.08, 2.85, 0.5, sub, 14, BLACK, WHITE, False)
        visual.draw_timeline(sl, segs, (0.67, 2.0, 12.0, 4.8))
        return sl

    def save(s, path):
        if not JSON_ONLY: s.p.save(path)


def short(t, n=110):
    t = plain(t); return t if len(t) <= n else t[:n - 1].rsplit(" ", 1)[0] + "…"


def clean(t):
    return re.sub(r"\s*\[(pause|show slide[^\]]*|on screen[^\]]*|pause and share|screen share)\]", "", plain(t)).strip()


def sents(t):
    return [x.strip() for x in re.split(r"(?<=[.!?])\s+(?=[A-Z\"])", clean(t)) if x.strip()]


def video_slides(D, v, u):
    sc = "\n\n".join(clean(p) for p in v['script'])
    D.content(f"{v['id']} · {v['title']}", [f"Duration: {v['dur']}", f"Purpose: {v['purpose']}"] + v['beats'], sc, 20)
    vid = v['id']; cmap = {"D2V2": 0, "D2V3": 1, "D2V4": 2, "D3V1": 3, "D3V2": 4, "D3V3": 5}
    if vid in cmap:
        c = S['concepts'][cmap[vid]]
        D.content("What is it?", sents(c['what']), sc, 20)
        D.content("Why is it important?", sents(c['why']), sc, 20)
        D.content("A pattern you'll meet", sents(c['story']), sc, 19)
        D.content("Benefits of doing it right", c['benefits'], sc, 22)
        D.content(f"Your template: {c['artifact']['title']}", [c['artifact']['use']] + (["Columns: " + ", ".join(c['artifact']['table'][0])] if c['artifact'].get('table') else []) + sents(c['lens']), sc, 17)
    elif vid == "D2V1":
        D.content("Top 10 skills", [f"{i+1}. {a}" for i, (a, b) in enumerate(S['skills'])][:10], sc, 18)
        D.content("Your skills scorecard", ["Rate yourself 1-5 on each of the ten skills", "Circle your lowest two: those are your focus for the next 90 days"], sc, 20)
    elif vid == "D2V5":
        D.content("Six acceleration principles", [f"{i+1}. {p}: {d}" for i, (p, d) in enumerate(S['acceleration']['principles'])], sc, 18)
        D.content("Before Day 3", ["Leave a 5.0-star review on Trustpilot"] + sents(S['teasers']['into_day3']), sc, 19)
    elif vid == "D1V2":
        for i, p in enumerate(S['model']['paras']):
            D.content(S['model']['name'] + (f" ({i+1}/{len(S['model']['paras'])})"), sents(p), sc, 18)
    elif vid == "D3V4":
        D.content("Your three stages", [f"{s['label']} · {s['name']} · {s['time']}" for s in S['stages']] + ["Commit: focus, effort, dedication, surrender to the system"], sc, 20)
    elif vid == "D3V5":
        D.content("Connect the dots", [f"{i+1}. {c['title']}" for i, c in enumerate(S['concepts'])] + ["Next: Bonus 1"], sc, 19)
    elif vid.startswith("B") and vid.endswith("V2"):
        b = S['bonuses'][int(vid[1]) - 1]
        D.content("What is it, and why does it matter?", sents(b['what']) + sents(b['why']), sc, 18)
        D.content("Benefits of doing it right", b['benefits'], sc, 22)
        D.content("How to do it", [f"{i+1}. {x}" for i, x in enumerate(b['steps'])], sc, 17)
        D.content(f"Tool and assignment", [f"Tool: {b['tool']}", f"Assignment: {b['assignment']}"], sc, 20)
    else:
        lines = [short(x, 170) for p in v['script'][1:] if "Did you share" not in p for x in sents(p)][:7]
        D.content(f"{v['title']}: key points", lines, sc, 18)


# ---------------------------------------------------------------- xlsx
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.drawing.image import Image as XI
from openpyxl.worksheet.datavalidation import DataValidation


def tracker(path, title, rows_units):
    wb = Workbook(); ws = wb.active; ws.title = "Tracker"
    img = XI(LOGO_S); img.width = img.height = 96; ws.add_image(img, "A1")
    ws.row_dimensions[1].height = 40; ws.row_dimensions[2].height = 40
    ws["C1"] = title; ws["C1"].font = Font(name=FONT, size=16, bold=True, color=ACC)
    ws["C2"] = S['tagline']; ws["C2"].font = Font(name=FONT, size=11, italic=True, color=INK)
    hdr = ["Unit", "Video", "Title", "Purpose", "Key beats", "CTA", "Resources", "Notes shared?", "Status"]
    r0 = 5; thin = Side(style="thin", color="BBBBBB")
    for i, h in enumerate(hdr):
        c = ws.cell(row=r0, column=i + 1, value=h); c.font = Font(name=FONT, bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=ACC); c.alignment = Alignment(wrap_text=True, vertical="center")
    r = r0 + 1
    for u in rows_units:
        for v in u['videos']:
            vals = [u['label'].split(":")[0], v['id'], v['title'], v['purpose'], "; ".join(v['beats']), v['cta'], v['resources'] or "-", "No", "Not started"]
            for i, val in enumerate(vals):
                c = ws.cell(row=r, column=i + 1, value=val); c.font = Font(name=FONT, size=10)
                c.alignment = Alignment(wrap_text=True, vertical="top"); c.border = Border(top=thin, bottom=thin, left=thin, right=thin)
            r += 1
    for col, w in zip("ABCDEFGHI", [12, 8, 34, 34, 60, 34, 28, 13, 14]): ws.column_dimensions[col].width = w
    dv1 = DataValidation(type="list", formula1='"Yes,No"'); dv2 = DataValidation(type="list", formula1='"Not started,Scripted,Recorded,Edited,Published"')
    ws.add_data_validation(dv1); ws.add_data_validation(dv2)
    dv1.add(f"H{r0+1}:H{r-1}"); dv2.add(f"I{r0+1}:I{r-1}"); ws.freeze_panes = f"A{r0+1}"
    wb.save(path)


# ---------------------------------------------------------------- student deck
def student_deck(u, path):
    """Learner-facing deck: a divider per video, then one slide per segment stamped mm:ss-mm:ss."""
    plan, total = student.unit_plan(S, u)
    D = Deck(f"{S['short']} · {u['label'].split(':')[0]} · Student"); rec = []
    D.cover(u['label'], [TITLE, f"Student slides · total running time about {total}"])
    D.timeline("What's in this " + ("day" if u['key'].startswith("Day") else "bonus"),
               [dict(label=p['unit_start'], title=f"Video {p['n']} · {p['title']} ({p['length']})", secs=visual.mmss_to_secs(p['length'])) for p in plan])
    for p in plan:
        D.divider(f"Video {p['n']} of {len(plan)} · {p['id']}", p['title'], f"Running time {p['length']}",
                  [dict(label=x['stamp'], title=x['title'], secs=visual.secs_of(x['stamp'])) for x in p['segments']][:12])
        for x in p['segments']:
            chunks = [x['lines'][i:i + 6] for i in range(0, len(x['lines']), 6)] or [[]]
            for ci, ch in enumerate(chunks):
                D.segment(x['stamp'], f"Video {p['n']} · {p['title']}", x['title'] + (" (cont.)" if ci else ""), ch)
    D.cover("Share your notes below", ["See you in the next video", "SuccessLabs Academy · Learn · Architect · Transform · Lead"])
    D.save(path)
    md = [f"# {u['label']}: student slides and timings", "", f"*{TITLE}*", "", f"Total running time: about {total}. Times are suggested, from each video's planned length.", ""]
    for p in plan:
        md += [f"## Video {p['n']} · {p['id']} {p['title']} ({p['length']}, starts at {p['unit_start']} in this {'day' if u['key'].startswith('Day') else 'bonus'})", "",
               "| Time | Segment | On the slide |", "|---|---|---|"]
        md += [f"| {x['stamp']} | {x['title']} | {' / '.join(plain(l) for l in x['lines'])} |" for x in p['segments']] + [""]
    open(path.replace(".pptx", ".md"), "w").write("\n".join(md) + "\n")
    return D.rec, plan, total


# ---------------------------------------------------------------- build units
course_md = [f"# {TITLE}: full course", f"*{S['tagline']}*", "", S['summary'], ""]
course_doc = new_doc(TITLE, "Full course: 3 days + 3 bonuses, 24 videos")
course_deck = Deck(f"{S['short']} · Full Course"); course_deck.cover(TITLE, [S['tagline'], "Full course · 24 videos"])
course_deck.content("Who this is for", [S['audience'], S['promise_line']])
course_deck.content(S['model']['name'], [plain(p) for p in S['model']['paras']][:6], None, 17)
mm_branches = {}

for u in units:
    k = u['key']; d = os.path.join(OUT, k); os.makedirs(d + "/Scripts", exist_ok=True); os.makedirs(d + "/Artifacts", exist_ok=True)
    A = artifacts_for(u); Q = quiz_for(u)
    for a in A: open(f"{d}/Artifacts/{slug(a['title'])}.md", "w").write(art_md(a))
    for v in u['videos']: open(f"{d}/Scripts/{v['id']}_{slug(v['title'])[:40]}.md", "w").write("\n".join(video_md(v, "#")))
    open(f"{d}/{k}_Quiz.md", "w").write(quiz_md(u, Q))
    open(f"{d}/{k}_Social_Teaser.md", "w").write(teaser_md(u))
    open(f"{d}/{k}.md", "w").write(unit_md(u, A, Q))
    # mind map
    br = [(f"{v['id']} {v['title']}", v['beats']) for v in u['videos']]
    mindmap(f"{d}/{k}_MindMap", f"{S['short']}: {u['label']}", (u['label'].split(":")[0], S['short']), br)
    mm_branches[k] = (f"{k} {u['label'].split(': ', 1)[1]}", [f"{v['id']} {v['title']}" for v in u['videos']])
    # docx
    doc = new_doc(u['label'], TITLE)
    doc.add_heading("Outline", 1)
    table(doc, [["Video", "Title", "Duration", "Purpose", "CTA"]] + [[v['id'], v['title'], v['dur'], v['purpose'], v['cta']] for v in u['videos']])
    doc.add_heading("Mind map", 1); doc.add_picture(f"{d}/{k}_MindMap.png", width=Inches(6.3)) if os.path.exists(f"{d}/{k}_MindMap.png") else None
    doc.add_heading("Videos and coach's scripts", 1)
    for v in u['videos']: doc_video(doc, v)
    doc.add_heading("Artifacts", 1)
    for a in A: doc_art(doc, a)
    doc.add_heading("Quiz", 1); doc_quiz(doc, Q)
    doc.add_heading("Social media teaser", 1); t = S['teaser'][k]; rich(doc, f"**Hook:** {t['hook']}"); doc.add_paragraph(t['caption'])
    if not JSON_ONLY: doc.save(f"{d}/{k}.docx")
    # pptx
    D = Deck(f"{S['short']} · {u['label'].split(':')[0]} · Coach"); D.cover(u['label'], [TITLE, S['tagline']])
    D.content("Today's videos", [f"{v['id']} · {v['title']} ({v['dur']})" for v in u['videos']])
    for v in u['videos']: video_slides(D, v, u)
    D.content("Artifacts for this " + ("day" if k.startswith("Day") else "bonus"), [a['title'] for a in A])
    D.content("Knowledge check", [f"Q{i+1}. {short(q, 100)}" for i, (q, o, a) in enumerate(Q)][:8], None, 16)
    D.cover("Share your notes below", ["See you in the next video", "SuccessLabs Academy · Learn · Architect · Transform · Lead"])
    D.save(f"{d}/{k}.pptx")
    stu_rec, stu_plan, stu_total = student_deck(u, f"{d}/{k}_Student.pptx")
    if not JSON_ONLY: tracker(f"{d}/{k}_Tracker.xlsx", f"{TITLE}: {u['label']}", [u])
    EXPORT['units'].append(dict(key=k, label=u['label'], videos=u['videos'], artifacts=A,
        quiz=[dict(q=q, o=o, a=a) for q, o, a in Q], teaser=S['teaser'][k], slides=D.rec,
        mindmap=open(f"{d}/{k}_MindMap.svg").read(), student=dict(slides=stu_rec, plan=stu_plan, total=stu_total)))
    # course roll-ups
    course_md += [f"# {u['label']}", ""] + sum((video_md(v) for v in u['videos']), [])
    course_doc.add_heading(u['label'], 1)
    for v in u['videos']: doc_video(course_doc, v)
    course_deck.content(u['label'], [f"{v['id']} · {v['title']}: {short(v['purpose'], 70)}" for v in u['videos']], None, 18)

# ---------------------------------------------------------------- course level
c = os.path.join(OUT, "Course"); os.makedirs(c, exist_ok=True)
open(f"{c}/Course_Full.md", "w").write("\n".join(course_md) + "\n")
course_doc.add_heading("Course trailer", 1)
for p in S['trailer']['script']: rich(course_doc, p)
if not JSON_ONLY: course_doc.save(f"{c}/Course_Full.docx")
course_deck.content("Your journey", [f"{s['label']} ({s['name']}): {s['time']}" for s in S['stages']])
course_deck.cover("Start Day 1 now", [S['tagline'], "SuccessLabs Academy"])
course_deck.save(f"{c}/Course_Full.pptx")
if not JSON_ONLY: tracker(f"{c}/Course_Tracker.xlsx", f"{TITLE}: all 24 videos", units)
mindmap(f"{c}/Course_MindMap", f"{S['short']}: the whole course", (S['short'], "24 videos"), [mm_branches[u['key']] for u in units])
tr = S['trailer']
open(f"{c}/Course_Trailer.md", "w").write("\n".join(
    [f"# {TITLE}: course trailer", "", f"*Length: {tr['length']}*", "", "## Script (coach to camera)", ""] + [p + "\n" for p in tr['script']] +
    ["## Visuals brief", ""] + [f"- {x}" for x in tr['visuals']] + ["", "Draft only. Nothing has been posted."]) + "\n")
open(f"{c}/Course_Trailer_Social_Teaser.md", "w").write(teaser_md(dict(key="Course", label="Course trailer")))

# README with compliance check
files_ok = all(os.path.exists(os.path.join(OUT, u['key'], f"{u['key']}{ext}")) for u in units
               for ext in [".md", ".docx", ".pptx", "_Student.pptx", "_Student.md", "_Tracker.xlsx", "_MindMap.svg", "_Quiz.md", "_Social_Teaser.md"])
COMPLIANCE.append(("Each day and bonus has md, docx, coach and student pptx, xlsx, mind map, quiz, teaser, scripts and artifacts", files_ok))
COMPLIANCE.append(("Course trailer and course-level pack", os.path.exists(f"{c}/Course_Trailer.md") and os.path.exists(f"{c}/Course_Full.pptx")))
R = [f"# {TITLE}", "", f"*{S['tagline']}*", "", S['summary'], "", f"**Who it's for:** {S['audience']}", "",
     f"**Flavour:** {S['flavour']}. {S['flavour_line']}", "", "## The course", "", "| Unit | Videos | Pack |", "|---|---|---|"]
for u in units:
    R.append(f"| {u['label']} | {', '.join(v['id'] + ' ' + v['title'] for v in u['videos'])} | [{u['key']}]({u['key']}/{u['key']}.md) |")
R += ["", "Course-level files: [full course](Course/Course_Full.md), [trailer](Course/Course_Trailer.md), [mind map](Course/Course_MindMap.svg), tracker, Word and PPT in [Course](Course/).", "",
      "## The six concepts", ""] + [f"{i+1}. **{c_['title']}**: {c_['dot']}" for i, c_ in enumerate(S['concepts'])]
R += ["", "## Bonuses", ""] + [f"{i+1}. **{b['title']}** (tool: {b['tool']})" for i, b in enumerate(S['bonuses'])]
R += ["", "## ILH compliance check", ""] + [f"- [{'x' if ok else ' '}] {name}" for name, ok in COMPLIANCE]
R += ["", "## Placeholders still to fill", "", "Survey, GST Form and Telegram links; Strangest Secret audio; Trustpilot review link; L3 waitlist / Zoom showcase link."
      + (" The Bonus 3 next-course pointer." if "[" in S['next_course'] else ""), "",
      f"Built with `enterprise-domain-courses/tools/build_course.py` from `specs/{sys.argv[1]}.py`. Edit the spec and rebuild; don't hand-edit the generated files."]
open(os.path.join(OUT, "README.md"), "w").write("\n".join(R) + "\n")
EXPORT['course'] = dict(slides=course_deck.rec, mindmap=open(f"{c}/Course_MindMap.svg").read(), trailer=S['trailer'], teaser=S['teaser']['Course'],
    concepts=[dict(title=x['title'], dot=x['dot']) for x in S['concepts']], bonuses=[dict(title=b['title'], tool=b['tool']) for b in S['bonuses']],
    stages=S['stages'], compliance=COMPLIANCE, hashtags=S['hashtags'])
import json
open(os.path.join(OUT, "course.json"), "w").write(json.dumps(EXPORT, ensure_ascii=False))
print(OUT, "compliance:", sum(ok for _, ok in COMPLIANCE), "/", len(COMPLIANCE))
for name, ok in COMPLIANCE:
    if not ok: print("  FAIL", name)
