# Lab explorer content file: schema

One JSON file per SuperLab: `content/<slug>.json`. UTF-8, plain English, no em dashes, no emoji in text.
Write in our own words. Never copy text from a source page. No prices, no claims of partnership.

```json
{
  "n": "01",                       // SuperLabs number, two digits
  "intent": "Discover",            // folder intent
  "name": "Product Discovery Lab",
  "acr": "PDL",
  "slug": "product-discovery",
  "folder": "01-Discover",         // SuperLabs repo folder
  "notion": "https://app.notion.com/p/...",   // the lab's page in MIL Lab (Founders Edition)
  "stage": "Beginner",             // from Notion Maturity Stage
  "core": "...",                   // Notion Core Intention, as written there
  "outcome": "...",                // Notion Student Outcome, as written there
  "typical": "...",                // Notion Typical Activities, as written there
  "promise": "Three-word or short motto shown big on the overview",
  "lead": "One or two sentences: what this explorer is for and what makes it different.",
  "loop": [["Frame","Name the product question","sub-line"], ... 5 items],  // the SuperLabs loop Frame, Explore, Create, Validate, Reflect, relabelled for this lab
  "rules": [["Discover before you judge","What it means for you"], ... 8],   // the lab's own Rule Book from Notion, shortened lightly if needed
  "dos": [["Do ...","Don't ..."], ... up to 10],                            // the lab's Do's & Don'ts from Notion
  "pen": {"home": "...", "sectors": "...", "domains": "..."},             // founder's-pen drafts, see rules below
  "plays": [                        // 8 signature techniques that belong ONLY to this lab
    {"id":"PDL-P1","title":"...","when":"When to use it","how":"How it works in 2-3 sentences","output":"What you leave with","origin":"Where the technique comes from, or 'SuccessLabs'"}
  ],
  "focus": [                        // exactly 18: the 11 GICS sectors then the 7 domains, codes fixed below
    {"code":"ENE","kind":"Sector","n":"01","gics":"10","name":"Energy",
     "question":"This lab's question for this sector (one sentence)",
     "challenges":["three short, concrete scenarios a learner works on in THIS lab for THIS sector"],
     "sap":"SAP lens: which SAP products or tools a learner would look at, and how, in one or two sentences",
     "agnostic":"Product-agnostic lens: the same work on any platform, in one or two sentences",
     "artifact":"The one artifact a learner produces for this sector"}
  ],
  "activities": [                   // exactly 10: two per loop step, in loop order; unique to this lab
    {"id":"PDL-A01","step":"Frame","title":"...","format":"e.g. Solo sprint, Pair, Studio, Peer review","time":"45 min",
     "what":"What you do, 2-3 sentences, imperative","output":"What you hand in","prompt":"One thinking question for the 1-minute showcase timer"}
  ],
  "rubric": [                       // exactly 5 self-check lenses for this lab's artifacts
    {"key":"value","name":"Business value","what":"What the lens checks","l1":"What a 1 looks like","l3":"What a 3 looks like","l5":"What a 5 looks like"}
  ],
  "shelf": [                        // 8 to 12 public references, each opened and read in Dec 2026
    {"title":"Name of the resource","publisher":"Who publishes it","url":"https://... exact page you read",
     "kind":"Official product resource | Standard | Framework | Method | Research | Community | Book page",
     "why":"Why a learner in THIS lab should open it (our words)","checked":"What you confirmed on the page, one sentence",
     "status":"verified | partly-verified"}
  ],
  "assets": [                       // things that already exist in his repos for this lab (link, do not repeat)
    {"title":"...","url":"https://github.com/nbnayak88/SuperLabs/tree/main/01-Discover/...","what":"one line"}
  ],
  "not_here": [                     // what this explorer deliberately leaves to another lab or explorer
    ["Process maps and value streams","Process Excellence Lab"], ...
  ],
  "glossary": [["Term","Plain definition in our words"], ... 10 terms unique to this lab]
}
```

## Fixed focus codes (same order in every file)
Sectors (kind "Sector", n 01-11, gics): ENE Energy 10, MAT Materials 15, IND Industrials 20,
CDI Consumer Discretionary 25, CST Consumer Staples 30, HLT Health Care 35, FIN Financials 40,
ITC Information Technology 45, COM Communication Services 50, UTL Utilities 55, RES Real Estate 60.
Domains (kind "Domain", n 12-18, no gics; add "day"): HCM Human Capital (Workforce Monday),
CX Customer Experience and Revenue (Revenue Tuesday), FNC Finance (Finance Wednesday),
PRC Procurement (Procurement Thursday), SCM Supply Chain (Supply Chain Friday),
BTM Business Transformation (Transformation Saturday), LIT Leadership and Identity (Source Sunday).

## Founder's pen rules
Three short notes (2 to 3 sentences each) in Dr. Niladri Bihari Nayak's first-person voice. Use ONLY these facts:
government school in Odisha; B.Tech, NIST (2010); MBA Gold Medal, Manipal; Postgraduate Diploma in Supply Chain
Management, Symbiosis; Doctorate in Strategic Management, SSBM Geneva (research: the 9P4V framework); career built
in SAP HCM and SuccessFactors implementation, Employee Central Payroll, S/4HANA, BTP and integration architecture;
global payroll transformation; enterprise architect; consulting at enterprise scale; nearly two decades of
experience; founder and CEO of SuccessLabs Academy, mission "Architecting Experiences for a Better World".
Do not invent stories, clients, numbers, places or feelings beyond these. Do not reuse a sentence from another lab.
Each note must say something about THIS lab's intent.

## No-overlap rule
Every play, activity, artifact, challenge, glossary term and shelf item must belong to this lab's territory in
REGISTER.md, and must not repeat anything owned by another of the 20 lab explorers or by the SAP Learn → Prove explorer
(labs 18 to 20 and the SAP explorer are listed at the top of REGISTER.md).
Sector and domain names repeat across labs (they are the frame); the questions, challenges and artifacts must not.
