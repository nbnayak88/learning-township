# -*- coding: utf-8 -*-
"""Student version of each day / bonus deck.

The coach deck is a planning deck (beats, purpose, speaker notes). The student
deck is what a learner sees while watching: one divider per video with its
running time, then one slide per segment, each stamped with its start and end
time inside that video (mm:ss). Timings are suggestions: each video's target
length is the middle of its planned range, shared across segments by how much
there is to say on each.
"""
import re

LINK_ITEMS = ["Join the Inner Circle", "Fill in the Survey", "Submit the GST Form", "Join the Telegram channel"]


def clean(t):
    t = re.sub(r"\s*\[(pause|show slide[^\]]*|on screen[^\]]*|pause and share|screen share)\]", "", t)
    return t.replace("**", "").strip()


def sents(t):
    return [x.strip() for x in re.split(r"(?<=[.!?])\s+(?=[A-Z\"])", clean(t)) if x.strip()]


def target_seconds(dur):
    nums = [int(x) for x in re.findall(r"\d+", dur)]
    return int(sum(nums) / len(nums) * 60) if nums else 600


def seg(title, lines, weight=None):
    lines = [l for l in lines if l]
    return dict(title=title, lines=lines, w=weight or max(15, sum(len(l.split()) for l in lines)))


SHARE = seg("Your turn: share your notes", ["Write three lines: what you learned, what surprised you, what you'll do first.", "Post them in the comments below."], 30)
CHECK = seg("Quick check", ["Did you share your notes from the last video?", "If not, pause now, post three lines, then come back."], 20)


def video_segments(S, v):
    vid = v['id']; C = S['concepts']; st = S['stages']
    cmap = {"D2V2": 0, "D2V3": 1, "D2V4": 2, "D3V1": 3, "D3V2": 4, "D3V3": 5}
    if vid in cmap:
        c = C[cmap[vid]]; a = c['artifact']
        cols = [", ".join(a['table'][0])] if a.get('table') else [f"{x}" for x in (a.get('fields') or [])][:4]
        return [seg("Opening", [c['hook']]), CHECK,
                seg(f"Today's concept: {c['title']}", [c['purpose'] + "."]),
                seg("What is it?", sents(c['what'])), seg("Why is it important?", sents(c['why'])),
                seg("A pattern you'll meet", sents(c['story'])), seg("Benefits of doing it right", c['benefits']),
                seg(S['lens_label'], sents(c['lens'])),
                seg(f"Your template: {a['title']}", [a['use']] + (["Columns: " + cols[0]] if a.get('table') else cols)),
                seg("Reflect", [c['notes_prompt']], 30), SHARE]
    if vid == "D1V1":
        return [seg("Welcome", [f"Welcome to {S['title']}.", f"For the next three days we'll {S['promise']}."]),
                seg("Before we start", sents(S['shock'])),
                seg("Your journey", ["Day 1: Foundation: the model, you, your goal, your community", "Day 2: Top 10 skills, concepts 1 to 3, acceleration",
                                     f"Day 3: Concepts 4 to 6, your journey from {st[0]['name']} to {st[2]['name']}, connecting the dots",
                                     "Then three bonus mini-courses"]),
                seg("Do these four things now", LINK_ITEMS + ["The links are below this video."]),
                seg("Your intention", ["Finish this sentence out loud: \"I joined this community to ______.\"", "Write it down. You'll use it in Video 4."], 35),
                seg("Next", ["Video 2: the Model"], 15)]
    if vid == "D1V2":
        return [seg("Opening", [S['hooks']['D1V2']]), seg("Meet your coach", sents(S['credibility'])),
                seg("Take notes", ["Keep a page open as we go.", "You'll share your notes at the end."], 20),
                seg("Story and mission", sents(S['story']))] + \
               [seg(S['model']['name'] + (f" ({i+1}/{len(S['model']['paras'])})" if len(S['model']['paras']) > 1 else ""), sents(p)) for i, p in enumerate(S['model']['paras'])] + \
               [seg("Say it back", ["Say the model back to yourself in one sentence."], 20), SHARE]
    if vid == "D1V3":
        return [seg("Opening", [S['hooks']['D1V3']]), CHECK,
                seg("Your Self-Discovery Worksheet", [f"{i+1}. {q}" for i, q in enumerate(S['self_discovery'])], None),
                seg("Be honest", ["It takes about ten minutes.", "Nobody grades it. It's your compass for the next three days."], 25), SHARE]
    if vid == "D1V4":
        return [seg("Opening", [S['hooks']['D1V4']]), CHECK,
                seg("The Strangest Secret", ["We become what we think about.", "It isn't magic. It's focus: decide clearly and your attention organises everything else."]),
                seg("Your Goal Card", [S['goal_sentence'], "Add your why, your first small action this week, and a date."]),
                seg("Visualise (optional)", sents(S['visualise']) + ["Close your eyes for one minute."]),
                seg("Listen", ["Listen to the Strangest Secret recording linked below before the next video."], 20),
                seg("Your turn: share your notes", ["Three lines: what you learned, what surprised you, what you'll do first.", "Add your Goal Card sentence too."], 30)]
    if vid == "D1V5":
        return [seg("Opening", [S['hooks']['D1V5']]), CHECK,
                seg("Code of Honour", ["We honour time, truth and each other.", "We share what we learn and credit our sources.", S['honour_line']]),
                seg("Community guidelines", ["Do: share your notes, ask real questions, help one other person every day.",
                                             "Don't: spam, pitch, post employer or client secrets, or go silent on your partner."]),
                seg("Find your accountability partner", ["Find one partner in the Telegram thread today.", "Send each other your notes after every video and check in at the end of each day."]),
                seg("Tomorrow", sents(S['teasers']['into_day2'])), seg("Day 1 done", ["Congratulations on finishing Day 1. See you tomorrow."], 15)]
    if vid == "D2V1":
        sk = S['skills']
        return [seg("Opening", [S['hooks']['D2V1']]), seg("Welcome to Day 2", ["Congratulations on finishing Day 1.", "Keep a page open for notes."], 20),
                seg("Top 10 skills (1 to 5)", [f"{i+1}. {a}: {b}" for i, (a, b) in enumerate(sk[:5])]),
                seg("Top 10 skills (6 to 10)", [f"{i+6}. {a}: {b}" for i, (a, b) in enumerate(sk[5:])]),
                seg("Rate yourself", ["Open the Skills Scorecard.", "Rate each skill from 1 to 5.", "Circle your lowest two. The six concepts will build them."], 40), SHARE]
    if vid == "D2V5":
        a = S['acceleration']
        return [seg("Opening", [S['hooks']['D2V5']]), CHECK,
                seg("Six acceleration principles", [f"{i+1}. {p}: {d}" for i, (p, d) in enumerate(a['principles'])]),
                seg("Why it works", [a['what'], a['why'], a['benefits']]),
                seg("Help others find this course", ["If this course is helping you, please leave a 5.0-star review on Trustpilot.", "The link is below this video."], 25),
                seg("Tomorrow", sents(S['teasers']['into_day3'])), seg("Day 2 done", ["Congratulations on finishing Day 2!"], 15)]
    if vid == "D3V4":
        return [seg("Opening", [S['hooks']['D3V4']]), CHECK] + \
               [seg(f"{s['label']}: {s['name']}", [f"Time: {s['time']}", f"Skills: {s['skills']}", f"Traits: {s['traits']}", f"You're there when {s['outcome']}"]) for s in st] + \
               [seg("Your commitment", ["Focus. Effort. Dedication. Surrender to the system.", "Follow the system even on the days you think you know better."]),
                seg("Share your commitment", ["Fill in the Commitment Pledge below.", "Write your target stage and the date, and post it in the comments."], 30)]
    if vid == "D3V5":
        return [seg("Opening", [S['hooks']['D3V5']]), seg("Congratulations", ["You've finished all three days."], 15),
                seg("Connect the dots", [f"{i+1}. {c['title']}: {c['dot']}" for i, c in enumerate(C)]),
                seg("The whole picture", sents(S['connect_close'])),
                seg("Pause and share", ["Post your single biggest learning below."], 30),
                seg("Go deeper", [f"Want guidance to {st[2]['name']} level? Join the L3 certification and coaching waitlist or the Zoom showcase.", "The link is below this video."]),
                seg("Next", [f"Bonus 1: {S['bonuses'][0]['title']}"], 15)]
    n = int(vid[1]) - 1; b = S['bonuses'][n]
    prev = "the core 3-day course" if n == 0 else f"Bonus {n}: {S['bonuses'][n-1]['title']}"
    nxt = f"Bonus {n+2}: {S['bonuses'][n+1]['title']}" if n < 2 else S['next_course']
    if vid.endswith("V1"):
        return [seg("Opening", [b['intro_hook']]), seg(f"Welcome to Bonus {n+1}", [b['title']], 20),
                seg("Before you start", [f"Have you finished {prev}? If not, go back first. This bonus builds on it."], 20),
                seg("What this bonus is about", sents(b['about'])),
                seg("Finish in one sitting", ["Block the next 40 minutes.", "Keep your notes page open and do the assignment while it's fresh."], 25)]
    if vid.endswith("V2"):
        return [seg("Opening", [b['hook']]), seg("Take notes", ["Keep a page open. You'll share your notes at the end."], 15),
                seg("What is it?", sents(b['what'])), seg("Why is it important?", sents(b['why'])),
                seg("A pattern you'll meet", sents(b['story'])), seg("Benefits of doing it right", b['benefits']),
                seg("How to do it (steps 1 to 4)", [f"{i+1}. {s}" for i, s in enumerate(b['steps'][:4])], None),
                seg(f"How to do it (steps 5 to {len(b['steps'])})", [f"{i+5}. {s}" for i, s in enumerate(b['steps'][4:])], None),
                seg(f"Your tool: {b['tool']}", ["Open it from the Codex below this video."] + [f"Worksheet: {b['worksheet']['title']}"]),
                seg("Your assignment", [b['assignment']] + [f"Rubric: {r}" for r in b['rubric']]), SHARE]
    return [seg("Opening", [b['outro_hook']]), seg("Congratulations", [f"You've finished Bonus {n+1}.", b['outro_win']]),
            seg("Pause and share", ["Post your biggest learning from this bonus below.", "Attach your assignment if you can."], 30),
            seg("Go deeper", ["The L3 certification and coaching track adds live reviews of your work.", "Join the waitlist or the Zoom showcase from the link below."]),
            seg("Next", [f"Go to {nxt}."], 15)]


def mmss(s):
    return f"{s // 60:02d}:{s % 60:02d}"


def timed(S, v):
    """Segments with start/end seconds that add up to the video's target length."""
    segs = video_segments(S, v); T = target_seconds(v['dur']); W = sum(x['w'] for x in segs)
    t = 0; out = []
    for i, x in enumerate(segs):
        d = T - t if i == len(segs) - 1 else max(10, int(round(T * x['w'] / W / 5.0)) * 5)
        out.append(dict(title=x['title'], lines=x['lines'], start=t, end=t + d, stamp=f"{mmss(t)}–{mmss(t + d)}".replace("–", "-")))
        t += d
    if out and out[-1]['end'] <= out[-1]['start']:  # rounding guard
        out[-1]['end'] = out[-1]['start'] + 10; out[-1]['stamp'] = f"{mmss(out[-1]['start'])}-{mmss(out[-1]['end'])}"
    return out, T


def unit_plan(S, u):
    """Per video: id, title, running time and timed segments; plus where each video starts in the unit."""
    plan = []; clock = 0
    for n, v in enumerate(u['videos']):
        segs, T = timed(S, v)
        plan.append(dict(id=v['id'], n=n + 1, title=v['title'], length=mmss(segs[-1]['end']), unit_start=mmss(clock), segments=segs))
        clock += segs[-1]['end']
    return plan, mmss(clock)
