# -*- coding: utf-8 -*-
"""Visual slide bodies: turn a list of lines into an infographic layout.

plan(lines) picks a layout and returns (kind, items). draw(deck, slide, kind, items, ...)
renders it with native PowerPoint shapes. The site renderer reads the same kind and items.

Kinds: flow (numbered steps in a row), ladder (numbered rows), tiles (icon cards),
callout (one big message), overview (video summary), list (icon checklist), timeline.
"""
import os, re, math
from pptx.util import Inches as PI, Pt as PP
from pptx.dml.color import RGBColor as PR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

HERE = os.path.dirname(os.path.abspath(__file__))
ICONS = os.path.join(HERE, "icons")
FONT = "Comfortaa"
BLACK, WHITE, LIME, DARK, MID = "0B0B0B", "FFFFFF", "A8E05A", "2B5A14", "4F9A1E"
BX, BY, BW, BH = 0.67, 1.95, 12.0, 4.85

KEYS = [
    (r"goal|intention|target|aim", "target"), (r"communit|partner|team|people|stakeholder|client|customer|learner", "users"),
    (r"note|write|journal|worksheet|template|card", "notebook-pen"), (r"idea|concept|insight|secret|think", "lightbulb"),
    (r"test|prove|uat|sit\b|defect", "test-tube-diagonal"), (r"data|load|migrat|record|master", "database"),
    (r"integrat|connect|interface|api|link", "link"), (r"secur|role|access|complian|govern|control|audit", "shield-check"),
    (r"plan|schedul|calendar|week|month|day \d", "calendar"), (r"time|minute|duration|hour|running", "clock"),
    (r"career|journey|path|stage|roadmap", "route"), (r"certif|award|badge|portfolio", "award"),
    (r"risk|fear|issue|warning|fail|gap", "triangle-alert"), (r"decision|adr|raid|backlog|log\b|checklist", "clipboard-list"),
    (r"design|architect|model|blueprint|view", "layers"), (r"config|setting|build|sprint|workbook", "settings"),
    (r"scope|vision|discover|explore|orient", "compass"), (r"go-live|deploy|launch|cutover|start", "rocket"),
    (r"share|comment|post|message|feedback|listen", "message-circle"), (r"question|quiz|check|review", "list-checks"),
    (r"video|watch|next|play", "play"), (r"story|mission|book|read", "book-open"),
    (r"value|benefit|growth|faster|accelerat|improv", "trending-up"), (r"analytic|metric|measur|kpi|report|dashboard", "chart-column"),
    (r"\bai\b|joule|agent|automat|copilot", "sparkles"), (r"process|workflow|flow|move", "workflow"),
    (r"sector|global|world|gics|countr", "globe"), (r"lead|coach|mentor|teach|train|adoption", "graduation-cap"),
    (r"habit|repeat|daily|routine|cycle", "repeat"), (r"pay|cost|budget|money|price|financ|cash", "coins"),
    (r"mind|emotion|identity|self|values", "brain"), (r"contract|agree|handshake|trust|deal", "handshake"),
    (r"search|find|research|assess", "search"), (r"skill|capabilit|strength", "zap"), (r"heart|care|kind|honou?r", "heart"),
    (r"enterprise|company|organi[sz]ation|business", "building-2"), (r"map|landscape|land\b", "map"),
]
DEFAULTS = ["sparkles", "star", "flag", "puzzle", "eye", "zap", "lightbulb", "target"]
NUM = re.compile(r"^(?:Q?(\d+)[.)]\s+|Move (\d+),?\s+|Step (\d+)[:.]?\s+)")
HEADSPLIT = re.compile(r"^(.{2,60}?):\s+(.+)$")


def icon_for(text, i=0):
    t = text.lower()
    for pat, name in KEYS:
        if re.search(pat, t): return name
    return DEFAULTS[i % len(DEFAULTS)]


def split(line):
    line = re.sub(r"^[•\-]\s*", "", line.strip())
    m = NUM.match(line); n = None
    if m:
        n = int(next(g for g in m.groups() if g)); line = line[m.end():]
    h = HEADSPLIT.match(line)
    head, body = (h.group(1), h.group(2)) if h and len(h.group(1)) <= 60 else ("", line)
    return n, head, body


def items_of(lines):
    out = []
    for i, l in enumerate(lines):
        n, head, body = split(l)
        out.append(dict(n=n, head=head, body=body, icon=icon_for(head + " " + body, i)))
    return out


def plan(lines):
    lines = [l for l in lines if l and l.strip()]
    if not lines: return "callout", [dict(n=None, head="", body=" ", icon="sparkles")]
    it = items_of(lines)
    total = sum(len(x['head']) + len(x['body']) for x in it); longest = max(len(x['head']) + len(x['body']) for x in it)
    numbered = sum(1 for x in it if x['n'] is not None) >= max(2, len(it) - 1)
    if len(it) >= 3 and re.match(r"^Duration:", lines[0]) and re.match(r"^Purpose:", lines[1]):
        return "overview", it
    if len(it) == 1:
        return "callout", it
    if numbered:
        for k, x in enumerate(it):
            if x['n'] is None: x['n'] = k + 1
        return ("flow" if 3 <= len(it) <= 5 and longest <= 120 else "ladder"), it
    if len(it) <= 6 and longest <= 230 and total <= 900:
        return "tiles", it
    return "list", it


# ------------------------------------------------------------------ text fitting
def est_lines(text, w_in, size):
    cw = size * 0.56 / 72.0
    per = max(1, int(w_in / cw))
    return sum(max(1, math.ceil(len(p) / per)) for p in text.split("\n"))


def fit(paras, w, h, sizes=(24, 22, 20, 18, 16, 15, 14, 13, 12, 11)):
    """paras: list of (text, rel) where rel scales size (head 1.0 bold, body 1.0)."""
    for s in sizes:
        hh = sum(est_lines(t, w - 0.1, s * r) * s * r * 1.32 / 72 + 0.05 for t, r in paras if t)
        if hh <= h - 0.05: return s
    return sizes[-1]


def rt(sl, x, y, w, h, paras, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    """paras: list of (text, size, bold, color)."""
    tb = sl.shapes.add_textbox(PI(x), PI(y), PI(w), PI(h)); tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = PI(0.04); tf.margin_top = tf.margin_bottom = PI(0.02); tf.vertical_anchor = anchor
    first = True
    for text, size, bold, color in paras:
        if not text: continue
        p = tf.paragraphs[0] if first else tf.add_paragraph(); first = False
        p.alignment = align; p.space_after = PP(4)
        r = p.add_run(); r.text = text; r.font.size = PP(size); r.font.bold = bold; r.font.name = FONT
        r.font.color.rgb = PR.from_string(color)
    return tb


def shape(sl, kind, x, y, w, h, fill, adj=None, line=None, rot=0):
    s = sl.shapes.add_shape(kind, PI(x), PI(y), PI(w), PI(h))
    if adj is not None: s.adjustments[0] = adj
    s.fill.solid(); s.fill.fore_color.rgb = PR.from_string(fill)
    if line: s.line.color.rgb = PR.from_string(line); s.line.width = PP(1.5)
    else: s.line.fill.background()
    s.shadow.inherit = False
    if rot: s.rotation = rot
    return s


def card(sl, x, y, w, h, fill=WHITE):
    return shape(sl, 5, x, y, w, h, fill, adj=min(0.18, 0.22 / max(0.4, min(w, h))))


def badge(sl, x, y, d, text, fill=LIME, color=BLACK, size=None):
    c = shape(sl, 9, x, y, d, d, fill)
    tf = c.text_frame; tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = str(text); r.font.size = PP(size or max(10, int(d * 26))); r.font.bold = True; r.font.name = FONT
    r.font.color.rgb = PR.from_string(color)
    return c


def icon(sl, name, x, y, d, fill=DARK, tone="l"):
    shape(sl, 9, x, y, d, d, fill)
    p = os.path.join(ICONS, f"{name}-{tone}.png")
    if os.path.exists(p): sl.shapes.add_picture(p, PI(x + d * 0.22), PI(y + d * 0.22), PI(d * 0.56), PI(d * 0.56))


def arrow(sl, x, y, w=0.26, h=0.34):
    shape(sl, 7, x, y, h, w, LIME, rot=90)


def head_body(x, size, hc=DARK, bc=BLACK):
    out = []
    if x['head']: out.append((x['head'], size, True, hc))
    if x['body']: out.append((x['body'], size, False, bc))
    return out


# ------------------------------------------------------------------ layouts
def draw(sl, kind, it, area=(BX, BY, BW, BH)):
    X, Y, W, H = area
    if kind == "callout":
        x = it[0]; d = 1.45; cy = Y + H / 2
        icon(sl, x['icon'], X + 0.1, cy - d / 2, d, BLACK, "l")
        cw = W - d - 0.45; ch = min(H - 0.3, 2.9)
        card(sl, X + d + 0.4, cy - ch / 2, cw, ch, LIME)
        paras = [(x['head'], 1.0), (x['body'], 1.0)]
        s = fit(paras, cw - 0.7, ch - 0.5, (30, 28, 26, 24, 22, 20, 18, 16))
        rt(sl, X + d + 0.75, cy - ch / 2 + 0.25, cw - 0.7, ch - 0.5, head_body(x, s, BLACK, BLACK), anchor=MSO_ANCHOR.MIDDLE)
        return
    if kind == "flow":
        n = len(it); gap = 0.42; cw = (W - gap * (n - 1)) / n; d = 0.72
        s = min(fit([(x['head'], 1), (x['body'], 1)], cw - 0.4, H - 1.25, (20, 18, 17, 16, 15, 14, 13, 12)) for x in it)
        for k, x in enumerate(it):
            cx = X + k * (cw + gap)
            card(sl, cx, Y + d / 2, cw, H - d / 2)
            badge(sl, cx + cw / 2 - d / 2, Y, d, x['n'])
            icon(sl, x['icon'], cx + cw / 2 - 0.3, Y + d + 0.1, 0.6, DARK, "l")
            rt(sl, cx + 0.2, Y + d + 0.8, cw - 0.4, H - d - 0.95, head_body(x, s), PP_ALIGN.CENTER)
            if k < n - 1: arrow(sl, cx + cw + gap / 2 - 0.17, Y + H / 2 + 0.1)
        return
    if kind in ("ladder", "list"):
        n = len(it); cols = 2 if n > 6 or (n > 3 and sum(len(x['body']) for x in it) > 520) else 1
        rows = math.ceil(n / cols); gap = 0.12; cw = (W - 0.3 * (cols - 1)) / cols; rh = (H - gap * (rows - 1)) / rows
        d = min(0.62, rh - 0.12)
        s = min(fit([(x['head'], 1), (x['body'], 1)], cw - d - 0.55, rh - 0.1, (20, 18, 17, 16, 15, 14, 13, 12, 11)) for x in it)
        for k, x in enumerate(it):
            c, r = divmod(k, rows); cx = X + c * (cw + 0.3); cy = Y + r * (rh + gap)
            card(sl, cx, cy, cw, rh)
            if kind == "ladder": badge(sl, cx + 0.12, cy + (rh - d) / 2, d, x['n'])
            else: icon(sl, x['icon'], cx + 0.12, cy + (rh - d) / 2, d, DARK, "l")
            txt = head_body(x, s) if not x['head'] else [(x['head'] + ": " + x['body'], s, False, BLACK)]
            if x['head']:
                tb = rt(sl, cx + d + 0.3, cy + 0.03, cw - d - 0.45, rh - 0.06, [], anchor=MSO_ANCHOR.MIDDLE)
                p = tb.text_frame.paragraphs[0]
                for text, bold, col in ((x['head'] + ": ", True, DARK), (x['body'], False, BLACK)):
                    rr = p.add_run(); rr.text = text; rr.font.size = PP(s); rr.font.bold = bold; rr.font.name = FONT; rr.font.color.rgb = PR.from_string(col)
            else:
                rt(sl, cx + d + 0.3, cy + 0.03, cw - d - 0.45, rh - 0.06, txt, anchor=MSO_ANCHOR.MIDDLE)
        return
    if kind == "tiles":
        n = len(it); cols = n if n <= 3 else (2 if n == 4 else 3); rows = math.ceil(n / cols)
        gap = 0.3; cw = (W - gap * (cols - 1)) / cols; ch = (H - gap * (rows - 1)) / rows
        vertical = rows == 1 or cw < 4.5
        d = 0.8 if vertical else 0.66
        tw = cw - 0.5 if vertical else cw - d - 0.6
        th = ch - d - 0.55 if vertical else ch - 0.4
        s = min(fit([(x['head'], 1), (x['body'], 1)], tw, th, (22, 20, 18, 17, 16, 15, 14, 13, 12)) for x in it)
        for k, x in enumerate(it):
            r, c = divmod(k, cols)
            off = (W - (min(cols, n - r * cols) * cw + gap * (min(cols, n - r * cols) - 1))) / 2 if r == rows - 1 else 0
            cx = X + off + c * (cw + gap); cy = Y + r * (ch + gap)
            card(sl, cx, cy, cw, ch)
            shape(sl, 1, cx + 0.25, cy, 1.2 if vertical else 0.9, 0.09, LIME)
            if vertical:
                icon(sl, x['icon'], cx + 0.25, cy + 0.35, d, DARK, "l")
                rt(sl, cx + 0.25, cy + d + 0.5, tw, th, head_body(x, s))
            else:
                icon(sl, x['icon'], cx + 0.22, cy + 0.3, d, DARK, "l")
                rt(sl, cx + d + 0.4, cy + 0.22, tw, th, head_body(x, s), anchor=MSO_ANCHOR.MIDDLE)
        return
    if kind == "overview":
        dur = it[0]['body']; pur = it[1]['body']; rest = it[2:]
        lw = 3.7
        card(sl, X, Y, lw, H, BLACK)
        icon(sl, "clock", X + 0.3, Y + 0.3, 0.75, LIME, "d")
        rt(sl, X + 1.2, Y + 0.3, lw - 1.4, 0.8, [("Duration", 13, True, LIME), (dur, 22, True, WHITE)])
        icon(sl, "target", X + 0.3, Y + 1.45, 0.75, LIME, "d")
        rt(sl, X + 1.2, Y + 1.45, lw - 1.4, 0.4, [("Purpose", 13, True, LIME)])
        rt(sl, X + 0.3, Y + 2.35, lw - 0.6, H - 2.5, [(pur, fit([(pur, 1)], lw - 0.6, H - 2.5, (20, 18, 16, 15, 14, 13)), False, WHITE)])
        draw(sl, "list", rest, (X + lw + 0.3, Y, W - lw - 0.3, H))
        return


def draw_timeline(sl, segs, area=(BX, BY, BW, BH)):
    """segs: list of dict(label, title, secs). A proportional bar on top, numbered rows below."""
    X, Y, W, H = area
    tot = sum(max(1, s['secs']) for s in segs) or 1
    cols = ["A8E05A", "FFFFFF", "6FBF2A", "D9F2B4", "8FD13A", "F0F9E4"]
    x = X; bh = 0.62
    shape(sl, 5, X - 0.05, Y - 0.05, W + 0.1, bh + 0.1, BLACK, adj=0.3)
    for k, s in enumerate(segs):
        w = W * max(1, s['secs']) / tot
        b = shape(sl, 1, x + 0.02, Y, max(0.05, w - 0.04), bh, cols[k % len(cols)])
        if w > 0.32:
            tf = b.text_frame; tf.margin_left = tf.margin_right = 0; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; r = p.add_run(); r.text = str(k + 1)
            r.font.size = PP(13 if w > 0.5 else 10); r.font.bold = True; r.font.name = FONT; r.font.color.rgb = PR.from_string(BLACK)
        x += w
    n = len(segs); ncol = 2 if n > 5 else 1; rows = math.ceil(n / ncol)
    top = Y + bh + 0.3; gap = 0.1; rh = min(0.62, (Y + H - top - gap * (rows - 1)) / rows); cw = (W - 0.3 * (ncol - 1)) / ncol
    s = 16 if rh >= 0.55 and ncol == 1 else 14 if rh >= 0.45 else 12
    for k, sg in enumerate(segs):
        c, r = divmod(k, rows); cx = X + c * (cw + 0.3); cy = top + r * (rh + gap)
        card(sl, cx, cy, cw, rh)
        d = rh - 0.12
        badge(sl, cx + 0.08, cy + 0.06, d, k + 1, cols[k % len(cols)] if cols[k % len(cols)] != "FFFFFF" else LIME)
        tb = rt(sl, cx + d + 0.25, cy, cw - d - 0.35, rh, [], anchor=MSO_ANCHOR.MIDDLE)
        p = tb.text_frame.paragraphs[0]
        for text, bold, col in ((sg['label'] + "   ", True, DARK), (sg['title'], False, BLACK)):
            rr = p.add_run(); rr.text = text; rr.font.size = PP(s); rr.font.bold = bold; rr.font.name = FONT; rr.font.color.rgb = PR.from_string(col)


def secs_of(stamp):
    m = re.match(r"(\d+):(\d+)\s*[-–]\s*(\d+):(\d+)", stamp)
    if not m: return 60
    a, b, c, d = map(int, m.groups()); return (c * 60 + d) - (a * 60 + b)


def mmss_to_secs(t):
    m = re.match(r"(\d+):(\d+)", t or ""); return int(m.group(1)) * 60 + int(m.group(2)) if m else 60
