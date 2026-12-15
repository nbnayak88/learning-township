"""Field Book style inspiration for every BootCamp page (example data: Finance series). Copy per domain and replace SHLOKAS, quotes and rituals: each enterprise domain (HR, CX, Finance, ...) gets its own Sanskrit set.

Top of page: an inspiring English quote with its author line.
Footer, in this order: Sanskrit verse (Devanagari, plain English, source), then the four reflections
(Intention, Affirmation, Visualization, Gratitude), then the usual footer line.
Each page gets a different verse on the same day: index = (day + page offset) % len(SHLOKAS).
Have a Sanskrit scholar proofread before print.
"""
import html, json

E = lambda s: html.escape(str(s), quote=True)
FN = "Dr. Niladri Bihari Nayak, Founder and Enterprise Architect, SuccessLabs Academy"

# Finance-domain verses: (Sanskrit, source, plain English). Not shared with the HR or CX landings.
SHLOKAS = [
    ("कोशपूर्वाः सर्वारम्भाः।", "Arthashastra 2.8.1", "Every undertaking begins with the treasury."),
    ("सुखस्य मूलं धर्मः। धर्मस्य मूलम् अर्थः।", "Chanakya Sutra 1–2", "Happiness rests on right conduct, and right conduct rests on sound wealth."),
    ("अर्थस्य मूलं राज्यम्।", "Chanakya Sutra 3", "Wealth rests on good governance."),
    ("सत्यं वद। धर्मं चर।", "Taittiriya Upanishad 1.11.1", "Speak the truth. Do what is right."),
    ("भूत्यै न प्रमदितव्यम्।", "Taittiriya Upanishad 1.11.1", "Never be careless about prosperity."),
    ("नास्ति सत्यात् परो धर्मः।", "Mahabharata", "There is no duty higher than truth."),
    ("क्षणशः कणशश्चैव विद्यामर्थं च साधयेत्।", "Subhashita", "Gain knowledge moment by moment, and wealth grain by grain."),
    ("अल्पानामपि वस्तूनां संहतिः कार्यसाधिका।", "Hitopadesha", "Even small things, brought together, get the work done."),
    ("दानं भोगो नाशस्तिस्रो गतयो भवन्ति वित्तस्य।", "Bhartrihari, Nitishataka", "Wealth goes three ways: it is given, it is enjoyed, or it is lost."),
    ("षड् दोषाः पुरुषेणेह हातव्या भूतिमिच्छता। निद्रा तन्द्रा भयं क्रोध आलस्यं दीर्घसूत्रता॥", "Vidura Niti", "Whoever seeks prosperity should drop six faults: oversleeping, drowsiness, fear, anger, idleness and delay."),
    ("उद्योगिनं पुरुषसिंहमुपैति लक्ष्मीः।", "Hitopadesha", "Prosperity comes to the one who keeps working."),
    ("धनधान्यप्रयोगेषु विद्यासंग्रहणेषु च। आहारे व्यवहारे च त्यक्तलज्जः सुखी भवेत्॥", "Chanakya Niti 7.2", "In dealing with money and grain, in learning, in eating and in business, drop false shyness and be at ease."),
    ("जलबिन्दुनिपातेन क्रमशः पूर्यते घटः।", "Chanakya Niti", "Drop by drop, the pot is filled."),
    ("उद्यमेन हि सिध्यन्ति कार्याणि न मनोरथैः।", "Hitopadesha", "Work is done by effort, not by wishing."),
    ("योगः कर्मसु कौशलम्।", "Bhagavad Gita 2.50", "Excellence is skill in action."),
    ("कर्मण्येवाधिकारस्ते मा फलेषु कदाचन।", "Bhagavad Gita 2.47", "Your right is to the work, never to its fruits alone."),
    ("सत्यमेव जयते।", "Mundaka Upanishad 3.1.6", "Truth alone wins."),
    ("विद्या ददाति विनयं विनयाद् याति पात्रताम्। पात्रत्वाद् धनमाप्नोति धनाद् धर्मं ततः सुखम्॥", "Hitopadesha", "Knowledge gives humility, humility gives worth, worth brings wealth, wealth supports right conduct, and from that comes happiness."),
    ("आचारः परमो धर्मः।", "Manusmriti 1.108", "Good conduct is the highest duty."),
    ("अति सर्वत्र वर्जयेत्।", "Subhashita", "Avoid excess in everything."),
    ("शनैः पन्थाः शनैः कन्था शनैः पर्वतलङ्घनम्।", "Subhashita", "Step by step the road is walked and the mountain is crossed."),
    ("धर्मो रक्षति रक्षितः।", "Manusmriti 8.15", "Right conduct protects those who protect it."),
    ("संघे शक्तिः कलौ युगे।", "Subhashita", "In this age, strength lies in standing together."),
    ("श्रद्धावाँल्लभते ज्ञानम्।", "Bhagavad Gita 4.39", "The one with faith and focus gains knowledge."),
]

# English quotes for the top of the landing page. Named people's quotes carry their name; the rest carry FN.
LANDING_QUOTES = [
    ("Every number tells a story. Make sure it is a true one.", FN),
    ("Beware of little expenses; a small leak will sink a great ship.", "Benjamin Franklin"),
    ("Price is what you pay. Value is what you get.", "Warren Buffett"),
    ("A trusted close is built in the eleven months before it.", FN),
    ("Pay people on time, pay suppliers fairly, and the business keeps its word.", FN),
    ("Cash is the oxygen of the enterprise; treasury keeps it flowing.", FN),
    ("Controls are not a brake. They are how finance earns the right to move fast.", FN),
]
HUB_QUOTES = [
    "Eleven sectors, one standard: close fast, close right, close traced.",
    "Context changes by industry; integrity does not.",
    "Learn from every sector and copy none blindly.",
    "A good close travels well and adapts wisely.",
    "Compare cases to sharpen your own judgement.",
    "Every sector closes its books; the best ones can explain them.",
    "Standards give freedom when they are clearly explained.",
]
HUB_TAILS = ["Read the story before the solution.", "Compare two cases and note the difference.", "Practise the decision, not only the screen.",
             "Evidence turns learning into confidence.", "One case a day builds an architect."]

# Four reflections, Field Book order: Intention, Affirmation, Visualization, Gratitude.
LANDING_RITUAL = ("Today I will choose one finance challenge and practise it end to end.",
                  "I build finance that people can trust.",
                  "I see a close that runs on a plan, suppliers paid on time and every figure traced to its source.",
                  "I am grateful for the colleagues, teachers and teams who keep the books honest.")
HUB_RITUAL = ("Today I will compare two sectors and note one difference in how they close.",
              "I close the books with care and clarity.",
              "I see every figure traced to its source, in every sector.",
              "I am grateful for colleagues who raise a problem early.")

CSS = (".sla-verse{margin:14px 0 0;padding:10px 12px;border-radius:10px;background:rgba(11,11,11,.62);color:#f1fbdc;line-height:1.45;text-align:center}"
       ".sla-verse b{display:block;font-family:'Noto Sans Devanagari',Comfortaa,sans-serif;font-size:17px;font-weight:600;color:#d9f5a8;margin-bottom:2px}"
       ".sla-verse span{font-size:13px}"
       ".sla-soft4{display:grid;grid-template-columns:repeat(4,1fr);gap:6px 14px;margin:10px 0 0;padding:8px 10px;border-radius:10px;background:rgba(11,11,11,.62);font-size:12px;line-height:1.4;color:#eaf8cf;text-align:left}"
       ".sla-soft4 b{display:block;font-weight:700;color:#C6EE74;letter-spacing:.03em}"
       ".sla-fine{margin:8px 0 0;color:#1d3a10;font-size:12px}"
       "@media(max-width:760px){.sla-soft4{grid-template-columns:1fr 1fr;font-size:10.5px}.sla-verse b{font-size:14px}.sla-verse span{font-size:11px}}"
       "@media print{.sla-verse,.sla-verse b,.sla-soft4,.sla-soft4 b{color:#000;background:none}}")
FONT_DEV = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@600&display=swap">'
HEAD = FONT_DEV + "<style id=\"sla-inspire\">" + CSS + "</style>"


def verse(off):
    s = SHLOKAS[off % len(SHLOKAS)]
    return (f'<p class="sla-verse" data-off="{off}" aria-label="Sanskrit verse of the day"><b lang="sa">{s[0]}</b>'
            f'<span>{E(s[2])} ({E(s[1])})</span></p>')


def soft(intent, aff, vis, grat):
    return ('<div class="sla-soft4">'
            f'<div><b>Intention</b>{E(intent)}</div><div><b>Affirmation</b>{E(aff)}</div>'
            f'<div><b>Visualization</b>{E(vis)}</div><div><b>Gratitude</b>{E(grat)}</div></div>')


# One script per page: rotates every .sla-verse daily (IST), each page shifted by its offset.
JS = ("<script id=\"sla-verse-js\">(function(){var S=" + json.dumps([[a, c, b] for a, b, c in SHLOKAS], ensure_ascii=False)
      + ";var d=Math.floor((Date.now()+19800000)/864e5);document.querySelectorAll('.sla-verse').forEach(function(p){"
      "var x=S[(d+(+p.dataset.off||0))%S.length];p.querySelector('b').textContent=x[0];p.querySelector('span').textContent=x[1]+' ('+x[2]+')'})})();</script>")
