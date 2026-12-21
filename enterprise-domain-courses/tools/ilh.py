# -*- coding: utf-8 -*-
"""Compose a full ILH course (3 days x 5 videos + 3 bonuses x 3 videos) from a spec.

The ILH skeleton (order, openers, CTAs, recurring beats) lives here, so every
domain and flavour gets the same structure. A spec supplies only the
topic-specific content. See specs/hr_consulting.py for the fields.
"""

OPENER = ("Did you share your notes in the previous video? [pause] If you haven't, "
          "pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.")
NOTES_CTA = ("Share your notes below: three lines on what you learned, what surprised you "
             "and what you'll do first.")
NOTES_HALF = "**Take notes.** Keep a page open as we go, and share your notes towards the end. [pause]"
LINKS_LINE = ("Before you go further, do four things from the links below: join the Inner Circle, fill in the Survey, "
              "submit the GST Form and join the Telegram channel.")
LIST_HDR = "Video"


def V(vid, title, dur, purpose, beats, script, cues, cta, resources="", hook=""):
    return dict(id=vid, title=title, dur=dur, purpose=purpose, beats=beats, script=script,
                cues=cues, cta=cta, resources=resources, hook=hook)


def _bullets(items):
    return [f"- {i}" for i in items]


def day1(S):
    t = S["short"]
    vids = []
    vids.append(V("D1V1", "Orientation", "8-10 min", "Welcome, orient and set the intention",
        ["Warm, happy welcome", "Thank you; serve", "Shock them: reverse psychology", "Orientation journey",
         "Links below: Inner Circle, Survey, GST Form, Telegram Channel", "Next video", "Intention of joining this community"],
        [f"**Hook:** {S['hooks']['D1V1']}",
         f"Welcome! I'm genuinely happy you're here, and thank you for trusting me with the next three days. My promise is simple: I'm here to serve you, and to help you {S['promise']}.",
         f"Let me shock you a little. {S['shock']} [pause]",
         f"**Your orientation journey.** Day 1 is Foundation: the model, who you are, your goal and your community. Day 2 is the top ten skills, the first three concepts and how to accelerate. Day 3 is three more concepts, your journey from {S['stages'][0]['name']} to {S['stages'][2]['name']}, and connecting every dot. Five short videos a day, then three bonus mini-courses. [show slide: course map]",
         f"**Links below.** {LINKS_LINE} [on screen: {S['links']['inner_circle']}]",
         "**Intention.** Before you leave this video, finish this sentence out loud: \"I joined this community to ______.\" [pause] Write it down. We'll use it in Video 4.",
         "Next video: the Model. See you there."],
        ["Title card", "Course map: 3 days + 3 bonuses", "Links panel"], "Do the four links, then watch Video 2.",
        "Inner Circle, Survey, GST Form, Telegram", S['hooks']['D1V1']))
    vids.append(V("D1V2", "Model", "10-12 min", "Earn the right, share the mission and teach the model",
        ["Intro: earn the right", "Take notes / share notes toward the end: presence, reinforcement", "Story / mission",
         f"In-depth concept: {S['model']['name']}", "CTA: share your notes below"],
        [f"**Hook:** {S['hooks']['D1V2']}",
         f"Before I teach you anything, let me earn the right to. {S['credibility']}",
         f"**Take notes.** Keep a page open and share your notes towards the end. Presence matters: if you're not writing, you're not learning. [pause]",
         f"**Story and mission.** {S['story']}",
         f"**{S['model']['name']}.** [show slide]"] + S['model']['paras'] +
        ["**Reinforcement.** Say the model back to yourself once, out loud, in one sentence. [pause]",
         f"**CTA.** {NOTES_CTA} Next video: Self Discovery."],
        S['model']['cues'], "Share your notes below; next video.", "", S['hooks']['D1V2']))
    vids.append(V("D1V3", "Self Discovery", "6-8 min", "Learner maps where they start",
        ["Welcome; did you share your notes in the previous video?", "Point them to the resource: Self-Discovery Worksheet",
         "CTA: share your notes below", "See you in the next video"],
        [f"**Hook:** {S['hooks']['D1V3']}",
         f"Welcome back! {OPENER}",
         "Today is about you. Open the Self-Discovery Worksheet linked below. [on screen: worksheet] It asks you five things:"] +
        [f"{i+1}. {q}" for i, q in enumerate(S['self_discovery'])] +
        ["It takes about ten minutes. Be honest; nobody grades it. It's your compass for the next three days.",
         f"**CTA.** {NOTES_CTA} See you in the next video."],
        ["Self-Discovery Worksheet (Day 1 artifact)"], "Share your notes below; next video.", "Self-Discovery Worksheet", S['hooks']['D1V3']))
    vids.append(V("D1V4", "Intention & Goal Setting", "12-15 min", "Turn intention into a written 90-day goal",
        ["Did you share your notes in the previous video?", "Introduce the Strangest Secret concept; power of the mind",
         "Introduce the Goal Card template", "Visualisation (optional)", "Listen to the Strangest Secret", "CTA: share your notes below"],
        [f"**Hook:** {S['hooks']['D1V4']}",
         OPENER,
         "There's a classic idea called the Strangest Secret: we become what we think about. [pause] It isn't magic. It's focus. When you decide clearly what you want, your attention organises everything else around it.",
         f"**Goal Card.** [show slide] Open the Goal Card template below and write one sentence: \"{S['goal_sentence']}\" Then add your why, your first small action this week, and a date.",
         f"**Visualisation (optional).** Close your eyes for one minute. {S['visualise']} Notice how it feels. [pause]",
         "**Listen.** Before the next video, listen to the Strangest Secret recording linked below. [Strangest Secret audio link: add]",
         f"**CTA.** {NOTES_CTA} Add your Goal Card sentence too."],
        ["Goal Card template (Day 1 artifact)", "Strangest Secret audio link", "Optional visualisation music"], NOTES_CTA,
        "Goal Card, Strangest Secret audio", S['hooks']['D1V4']))
    vids.append(V("D1V5", "Community Context", "8-10 min", "Code of Honour, guidelines, partner, Day 2 teaser",
        ["Did you share your notes in the previous video?", "Code of Honour", "Community guidelines: do's and don'ts",
         "Accountability system: find a partner", "What will be covered in Day 2 (reverse psychology teaser)"],
        [f"**Hook:** {S['hooks']['D1V5']}",
         OPENER,
         f"**Code of Honour.** [show slide] We honour time, truth and each other. We share what we learn and credit our sources. {S['honour_line']}",
         "**Guidelines.** Do: share your notes, ask real questions, help one other person every day. Don't: spam, pitch, post employer or client secrets, or go silent on your partner.",
         "**Accountability.** Find one partner in the Telegram thread today. Agree to send each other your notes after every video, and check in at the end of each day.",
         f"**Day 2 teaser.** {S['teasers']['into_day2']}",
         "Congratulations on finishing Day 1. See you tomorrow."],
        ["Code of Honour (Day 1 artifact)", "Do / don't slide", "Partner thread"], "Find your partner in the Telegram thread before Day 2.",
        "Code of Honour, Accountability Partner Agreement", S['hooks']['D1V5']))
    return vids


def concept_video(S, i, vid, nxt):
    c = S['concepts'][i]
    beats = ["Did you share your notes in the previous video?", "What is the concept?", "Why is it important?",
             "Benefits of implementing it the right way",
             "CTA: share your notes below" + ("" if vid == "D2V4" else " (next video)")]
    script = [f"**Hook:** {c['hook']}", OPENER,
              f"Today's concept is **{c['title']}**. {c['anchor']} [show slide: concept map]",
              "**1. What is the concept?**", c['what'],
              "**2. Why is it important?**", c['why'],
              f"Here's a pattern you'll meet often. {c['story']} [pause]",
              "**3. Benefits of implementing it the right way**",
              "When you get this right, here's what changes:"] + [f"- {b}" for b in c['benefits']] + [
              f"**{S['lens_label']}.** {c['lens']}",
              f"**Your template.** Open the {c['artifact']['title']} below. {c['artifact']['use']}",
              f"**Take notes.** {c['notes_prompt']} [pause]",
              f"**CTA.** {NOTES_CTA}" + (f" Next video: {nxt}." if nxt else "")]
    return V(vid, f"Concept {i+1}: {c['title']}", "12-15 min", c['purpose'], beats, script,
             ["Concept map", "What / Why / Benefits slide", c['artifact']['title']], "Share your notes below; next video.", c['artifact']['title'], c['hook'])


def day2(S):
    sk = S['skills']
    vids = [V("D2V1", "Skills", "10-12 min", "Top 10 skills to reach the goal",
        ["Welcome / congratulate", "Take notes / share toward the end", "Top 10 skills to achieve the goal",
         "CTA: share your notes (next video)"],
        [f"**Hook:** {S['hooks']['D2V1']}",
         "Welcome to Day 2, and congratulations on finishing Day 1! [pause]",
         NOTES_HALF,
         "Your Goal Card needs skills. Here are the top ten. [show slide]"] +
        [f"{n+1}. **{a}**: {b}" for n, (a, b) in enumerate(sk)] +
        ["Now open the Skills Scorecard below and rate yourself one to five on each. Circle your lowest two. The six concepts will build them.",
         f"**CTA.** {NOTES_CTA} Next video: Concept 1."],
        ["Top 10 skills slide", "Skills Scorecard"], "Share your notes below; next video.", "Skills Scorecard", S['hooks']['D2V1'])]
    names = [c['title'] for c in S['concepts']]
    vids.append(concept_video(S, 0, "D2V2", f"Concept 2, {names[1]}"))
    vids.append(concept_video(S, 1, "D2V3", f"Concept 3, {names[2]}"))
    vids.append(concept_video(S, 2, "D2V4", "Acceleration"))
    a = S['acceleration']
    vids.append(V("D2V5", "Acceleration", "10-12 min", "Principles to make progress faster; Trustpilot; Day 3 teaser",
        ["Did you share your notes in the previous video?", "In-depth concept: principles to make progress faster",
         "CTA: ask for a 5.0-star review on Trustpilot", "What will be covered in Day 3; congratulate learners"],
        [f"**Hook:** {S['hooks']['D2V5']}", OPENER,
         "Three concepts down. Here's how to move faster. [show slide]"] +
        [f"{n+1}. **{p}**: {d}" for n, (p, d) in enumerate(a['principles'])] +
        [f"**What it is.** {a['what']}", f"**Why it matters.** {a['why']}", f"**Benefits of doing it right.** {a['benefits']}",
         f"**Trustpilot.** If this course is helping you, please leave us a 5.0-star review on Trustpilot. It helps other professionals find us. [{S['links']['trustpilot']}]",
         f"**Day 3 teaser.** {S['teasers']['into_day3']}",
         "Congratulations on finishing Day 2!"],
        ["Six acceleration principles", "Trustpilot link"], "Leave a 5.0-star review on Trustpilot.", "Acceleration Plan, Trustpilot",
        S['hooks']['D2V5']))
    return vids


def day3(S):
    names = [c['title'] for c in S['concepts']]
    vids = [concept_video(S, 3, "D3V1", f"Concept 5, {names[4]}"),
            concept_video(S, 4, "D3V2", f"Concept 6, {names[5]}"),
            concept_video(S, 5, "D3V3", "Journey")]
    st = S['stages']
    vids.append(V("D3V4", "Journey", "10-12 min", "Stages, commitment and the pledge",
        ["Did you share your notes in the previous video?", "What to expect: stages STARTER, PRO, STAR, each with Time, Skills, Traits",
         "Demand commitment: focus, effort, dedication, surrender to the system", "Share their commitment (next video)"],
        [f"**Hook:** {S['hooks']['D3V4']}", OPENER, "Your journey has three stages. [show slide]"] +
        [f"- **{s['label']} ({s['name']})** | Time: {s['time']} | Skills: {s['skills']} | Traits: {s['traits']}. You'll know you're there when: {s['outcome']}" for s in st] +
        ["**Commitment.** I need four things from you: focus, effort, dedication, and surrender to the system. Follow the system even on the days you think you know better. [pause]",
         "**Share your commitment.** Fill in the Commitment Pledge below, write the stage you're aiming for and the date, and post it in the comments. Next video: Connect the Dots."],
        ["Three stages slide", "Commitment Pledge (Day 3 artifact)"], "Share your Commitment Pledge below.", "Stage Tracker, Commitment Pledge",
        S['hooks']['D3V4']))
    vids.append(V("D3V5", "Connect Dots", "10-12 min", "Recap, biggest learnings, L3 waitlist, Bonus 1",
        ["Congratulate learners", "Ask them to share their biggest learnings (pause and share)",
         "Talk about your L3 certification / high-ticket coaching: link to the waitlist / Zoom showcase", "Go to the next course: Bonus 1"],
        [f"**Hook:** {S['hooks']['D3V5']}",
         "Congratulations! You've finished all three days. [pause]",
         "**Connect the dots.** [show slide]"] + [f"- Concept {n+1}, **{c['title']}**: {c['dot']}" for n, c in enumerate(S['concepts'])] +
        [S['connect_close'],
         "**Pause and share.** Post your single biggest learning below. [pause and share]",
         f"**Go deeper.** If you want me to guide you to {st[2]['name']} level, I run an L3 certification and high-ticket coaching track. Join the waitlist or the Zoom showcase here: [{S['links']['waitlist']}]",
         f"**Next.** Go to Bonus 1: {S['bonuses'][0]['title']}. See you there!"],
        ["Six concepts on one page", "Waitlist / Zoom showcase link", "Bonus 1 card"], "Join the L3 waitlist; start Bonus 1.",
        "Certification Waitlist Page", S['hooks']['D3V5']))
    return vids


def bonus(S, n):
    b = S['bonuses'][n]
    prev = "the core 3-day course" if n == 0 else f"Bonus {n}: {S['bonuses'][n-1]['title']}"
    nxt = f"Bonus {n+2}: {S['bonuses'][n+1]['title']}" if n < 2 else S['next_course']
    k = f"B{n+1}"
    v1 = V(f"{k}V1", "Welcome / Intro", "5-6 min", "Welcome and frame the bonus",
        ["Welcome", f"Watch the previous course ({prev})", "What is this course all about", "Finish in one sitting"],
        [f"**Hook:** {b['intro_hook']}",
         f"Welcome to Bonus {n+1}, **{b['title']}**. I'm so glad you kept going.",
         f"Quick check first: have you watched {prev}? If not, go back and finish it. This bonus builds on it. [pause]",
         f"**What this bonus is about.** {b['about']}",
         "**Finish in one sitting.** Block the next 40 minutes, keep your notes page open, and do the assignment while it's fresh. Next video: the in-depth concept."],
        ["Bonus title card", "What you'll walk away with"], "Watch the in-depth video now, in the same sitting.", "", b['intro_hook'])
    v2 = V(f"{k}V2", f"In-Depth Concept: {b['title']}", "20-30 min", "Teach the concept with a tactical how-to, tool and assignment",
        ["Take notes / share towards the end", "What is the concept?", "Why is it important?", "Benefits of implementing it the right way",
         "How to do it? Tactical (step by step)", f"Resources: Tool ({b['tool']})", "CTA: share your notes below; next video"],
        [f"**Hook:** {b['hook']}", NOTES_HALF,
         "**1. What is the concept?** (about 3 min)", b['what'],
         "**2. Why is it important?** (about 4 min)", b['why'], f"Here's a pattern you'll meet often. {b['story']}",
         "**3. Benefits of implementing it the right way** (about 3 min)"] + [f"- {x}" for x in b['benefits']] +
        ["**4. How to do it? Tactical** (about 10-12 min) Pause at each step and do it. [screen share]"] +
        [f"{i+1}. {s}" for i, s in enumerate(b['steps'])] +
        [f"**5. Resources and tool** (about 3 min) Your tool for this bonus is the **{b['tool']}**, in the Codex below. [on screen: tool walkthrough]",
         f"**Assignment.** {b['assignment']}",
         f"**CTA.** {NOTES_CTA} Next video: the outro."],
        ["Concept slide", "Tactical steps slide", f"Tool walkthrough: {b['tool']}"], NOTES_CTA,
        f"{b['tool']}, Worksheet, Assignment, Codex", b['hook'])
    v3 = V(f"{k}V3", "Outro", "5-6 min", "Celebrate, share learnings, waitlist, next course",
        ["Congratulate learners", "Ask them to share their biggest learnings (pause and share)",
         "Talk about your L3 certification / high-ticket coaching: link to the waitlist / Zoom showcase", f"Go to the next course: {nxt}"],
        [f"**Hook:** {b['outro_hook']}",
         f"Congratulations! You've finished Bonus {n+1}. [pause] {b['outro_win']}",
         "**Pause and share.** Post your biggest learning from this bonus below, and attach your assignment if you can. [pause and share]",
         f"**Go deeper.** My L3 certification and high-ticket coaching track takes this further with live reviews of your work. Join the waitlist or the Zoom showcase: [{S['links']['waitlist']}]",
         f"**Next.** Go to {nxt}. See you there!"],
        ["Congratulations card", "Waitlist link", "Next course card"], f"Join the waitlist; go to {nxt}.", "", b['outro_hook'])
    return [v1, v2, v3]


def compose(S):
    units = [
        dict(key="Day1", label="Day 1: Foundation", videos=day1(S)),
        dict(key="Day2", label="Day 2: Skills, Concepts 1-3, Acceleration", videos=day2(S)),
        dict(key="Day3", label="Day 3: Concepts 4-6, Journey, Connect the Dots", videos=day3(S)),
    ]
    for n in range(3):
        units.append(dict(key=f"Bonus{n+1}", label=f"Bonus {n+1}: {S['bonuses'][n]['title']}", videos=bonus(S, n)))
    return units


def check(S, units):
    """ILH compliance check. Returns a list of (check, ok) tuples."""
    core = sum(len(u['videos']) for u in units[:3]); bon = sum(len(u['videos']) for u in units[3:])
    allv = [v for u in units for v in u['videos']]
    res = [
        ("15 core videos", core == 15), ("9 bonus videos", bon == 9),
        ("6 core concepts with What / Why / Benefits", len(S['concepts']) == 6 and all(c['what'] and c['why'] and len(c['benefits']) >= 3 for c in S['concepts'])),
        ("3 bonus concepts with tactical how-to and tool", all(len(b['steps']) >= 5 and b['tool'] for b in S['bonuses'])),
        ("Top 10 skills", len(S['skills']) == 10), ("3 stages with time, skills, traits", len(S['stages']) == 3),
        ("Notes opener on every video from D1V3 on", all(OPENER in "\n".join(v['script']) for v in allv if v['id'] not in ("D1V1", "D1V2", "D2V1", "D3V5") and not v['id'].startswith("B"))),
        ("Every video ends with a CTA", all(v['cta'] for v in allv)),
        ("Each day previews the next", "Day 2 teaser" in "\n".join(units[0]['videos'][4]['script']) and "Day 3 teaser" in "\n".join(units[1]['videos'][4]['script'])),
        ("Final core video has waitlist and Bonus 1", "waitlist" in "\n".join(units[2]['videos'][4]['script']) and "Bonus 1" in "\n".join(units[2]['videos'][4]['script'])),
        ("Every bonus outro has waitlist and next-course pointer", all("waitlist" in "\n".join(u['videos'][2]['script']) and "**Next.**" in "\n".join(u['videos'][2]['script']) for u in units[3:])),
    ]
    return res
