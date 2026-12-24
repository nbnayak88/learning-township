"""Lab profiles for the Experts Connect explorer (SuperLabs 18 · Engage · ECL).

Sector and domain profiles are starting points for learning and discussion, written in our own
words. The communities (data/research/communities-*.jsonl), expert voices and 2027 events were
each read on the organisation's own page in December 2026. No private individuals are named.
Founder's-pen notes are drafts for Niladri's review, written only from what he has said about
himself.
"""

LAB = dict(n="18", intent="Engage", name="Experts Connect", acr="ECL",
           tagline="SuperLabs 18 · Ask · Listen · Apply")

PEN_HOME = ("I studied at a government school in Odisha. Almost everything I have built since, from SAP HCM and "
            "payroll projects to enterprise architecture and SuccessLabs Academy, grew from people who were willing "
            "to answer a question. This lab is about learning to ask that question well, and then passing the "
            "answer on.")

# The eight rules shown on engage.successlabsacademy.com (titles as on the site; one line each in our words)
RULES = [
    ("Engage is your intent", "You come here to learn from experts and real-world practitioners."),
    ("Come with real questions", "Bring a question from your work or study, not a general wish to network."),
    ("Listen more than you speak", "The expert's story is the lesson. Take notes before you take the floor."),
    ("Honor experience humbly", "Respect the years behind an answer, even when you would do it differently."),
    ("Capture and apply", "Write down one insight and use it within a week."),
    ("Begin where you are", "You do not need to be advanced to ask a good question."),
    ("Connect across the 11 GICS sectors", "Seek practitioners outside your own sector; patterns travel."),
    ("Connection serves the mission", "Every connection should leave someone better off, including the expert."),
]

# The bar every community must clear
PROOF_BAR = [
    ("Open to learners", "An individual can join, attend or take part today, free or paid, without a private invitation."),
    ("Run by a named organisation", "A professional body, association, user group or programme with its own public page."),
    ("Active now", "Its own page shows current members, chapters, forums, events or programmes."),
    ("Real expert access", "Members reach practitioners through chapters, forums, mentoring, working groups or events."),
    ("Gives back", "It shares knowledge beyond its members: standards, open content, mentoring or public events."),
]

SCORES = [
    ("openness", "Openness", "How easy it is for an individual learner to join or take part."),
    ("depth", "Depth of expertise", "How deep the practitioner and expert knowledge in the community is."),
    ("activity", "Activity", "How live it is: chapters, forums, events and programmes running now."),
    ("reach", "Reach", "How far it spans regions, sectors and levels of experience."),
    ("value", "Learner value", "How much a learner gains for the time and money they put in."),
]

# The ECL learning and delivery loop (SuperLabs 18-Engage README), as connection activities
ACTIVITIES = [
    ("FRAME", "Question bank", "Solo prep", "45 min",
     "Write five real questions from your work or study for this lab. Mark the one you most need answered and why.",
     "A question bank with one priority question"),
    ("EXPLORE", "Network map", "Research sprint", "1.5 h",
     "Map three communities and three kinds of practitioner in this lab who could answer your priority question. Score each community on the five lenses.",
     "A scored network map"),
    ("CREATE", "Run an expert session", "Live session", "2 h",
     "Plan and run a 30-minute AMA, fireside or mentor circle with a practitioner or a peer group. Use the session playbook that fits.",
     "A run sheet and session notes"),
    ("VALIDATE", "Apply one insight", "Field test", "1 week",
     "Use one insight from the session in real work or a case study. Ask a peer or the expert whether you applied it well.",
     "An applied-insight note with feedback"),
    ("REFLECT", "Give back", "Journal and share", "45 min",
     "Write half a page on what you learned and who helped. Share one takeaway publicly and thank the people involved.",
     "A reflection and one public takeaway"),
]

# Session playbooks: the eight formats on engage.successlabsacademy.com, run as expert sessions
PLAYBOOKS = [
    dict(fmt="Webinar", session="Expert AMA", time="60 min", size="Open, any size",
         roles="Host, expert, question moderator",
         steps=["Collect questions in advance and group them by theme", "Open with a 5-minute story from the expert",
                "Run three rounds of questions, live ones first", "Close with one action each attendee will take"],
         output="Recording, question log and a one-page answer digest"),
    dict(fmt="MasterClass", session="Fireside chat", time="75 min", size="Up to 200",
         roles="Interviewer, expert, note-taker",
         steps=["Agree three themes with the expert beforehand", "Ask about decisions and trade-offs, not titles",
                "Keep 20 minutes for audience questions", "Share a takeaway card within a day"],
         output="Takeaway card with three lessons"),
    dict(fmt="Workshop", session="Expert clinic", time="2 h", size="12 to 30",
         roles="Facilitator, two or three experts, table hosts",
         steps=["Learners bring a real problem written on one page", "Experts rotate between tables every 25 minutes",
                "Each table writes the advice it heard", "Tables share the strongest piece of advice"],
         output="Advice sheets for each problem"),
    dict(fmt="Bootcamp", session="Mentor circle", time="3 days, 45 min a day", size="6 to 8 per circle",
         roles="Mentor, circle lead, learners",
         steps=["Day 1: each learner states a goal and a blocker", "Day 2: the mentor shares how they handled a similar blocker",
                "Day 3: each learner presents a next step", "Circle agrees how it will keep in touch"],
         output="A goal and next-step card per learner"),
    dict(fmt="Hackathon", session="Expert judges and office hours", time="1 to 2 days", size="Teams of 3 to 5",
         roles="Organiser, office-hour experts, judges",
         steps=["Publish expert office-hour slots before the start", "Teams book at least one slot",
                "Judges score against criteria shared in advance", "Each team gets written feedback from one expert"],
         output="Scored entries with expert feedback"),
    dict(fmt="Challenge", session="Reverse mentoring", time="2 weeks", size="Pairs",
         roles="Senior practitioner, junior learner, coordinator",
         steps=["Pair a senior practitioner with a learner from another background", "The learner teaches one new skill or view",
                "The senior shares one hard-won lesson in return", "Both write what changed for them"],
         output="Two short reflections per pair"),
    dict(fmt="Sprint", session="Peer clinic", time="90 min", size="5 to 8",
         roles="Case owner, timekeeper, peers",
         steps=["The case owner explains a live problem in 5 minutes", "Peers ask clarifying questions only",
                "Peers suggest options while the owner listens", "The owner picks one option and a deadline"],
         output="Chosen option with an owner and a date"),
    dict(fmt="SuperClass", session="Expert panel", time="90 min", size="Open, any size",
         roles="Moderator, three practitioners from different sectors",
         steps=["Choose one question that matters in every sector", "Each panellist answers from their own sector",
                "The moderator draws out where they agree and differ", "The audience votes on the most useful answer"],
         output="A cross-sector pattern note"),
]

SECTORS = [
 dict(n="01", gics="10", code="ENE", name="Energy",
  question="Who has already run the energy transition on the ground, and what would they tell you before you start?",
  frontiers=["Reservoir, drilling and production engineers", "Energy economists and policy analysts",
             "Plant operations and HSE leaders", "SAP or ERP leads in oil, gas and renewables"],
  moves=["What made the last asset-management change stick on site?", "Which data do field teams trust, and why?",
         "Where does safety culture show up in system design?"],
  pen=("My consulting work has taken me into large enterprises where one decision affects thousands of workers. "
       "In energy, the people closest to the field know the risks first. Start your questions there.")),
 dict(n="02", gics="15", code="MAT", name="Materials",
  question="Which materials, mining and chemicals practitioners can show you how a plant really runs?",
  frontiers=["Metallurgists and materials scientists", "Mining and mineral process engineers",
             "Chemical plant managers", "Sustainability and product-compliance leads"],
  moves=["Which quality problem took the longest to solve, and how?", "How do you share lessons between plants?",
         "What would you check first in a new ERP rollout?"],
  pen=("I trained as an engineer before I moved into SAP and architecture. Materials people think in processes "
       "and tolerances. Ask them how a small change on the line reaches the balance sheet.")),
 dict(n="03", gics="20", code="IND", name="Industrials",
  question="Who can teach you how manufacturing, automation and logistics experts keep complex operations running?",
  frontiers=["Automation and controls engineers", "Plant and maintenance managers",
             "Materials and inventory managers", "Industrial SAP user group members"],
  moves=["How do shop-floor and enterprise systems talk to each other in your plant?", "Which maintenance metric do you watch daily?",
         "What did your last digital project teach you about people?"],
  pen=("A postgraduate diploma in supply chain management taught me that industrial work runs on many quiet handoffs. "
       "Ask the people at each handoff what they wish the next person knew.")),
 dict(n="04", gics="25", code="CDI", name="Consumer Discretionary",
  question="Which retail, automotive and hospitality practitioners can show you what customers really do?",
  frontiers=["Store and e-commerce operations leads", "Automotive engineers", "Hotel and hospitality technology managers",
             "Retail SAP and merchandising specialists"],
  moves=["Which customer behaviour surprised you most last year?", "How fast can a store change reach every channel?",
         "What do you measure that customers never see?"],
  pen=("Our mission is architecting experiences for a better world. In consumer businesses the experience is the product. "
       "Ask the people who serve customers every day what a good one looks like.")),
 dict(n="05", gics="30", code="CST", name="Consumer Staples",
  question="Who keeps food and everyday goods safe, traceable and affordable, and how can you learn from them?",
  frontiers=["Food scientists and technologists", "Quality and food-safety managers", "Barcode and traceability specialists",
             "Consumer products SAP practitioners"],
  moves=["How do you trace a batch when something goes wrong?", "Which standard changed your work the most?",
         "Where does demand planning still depend on judgement?"],
  pen=("Growing up in Odisha, I saw how much families depend on everyday goods arriving safely and at a fair price. "
       "The experts behind that are worth seeking out.")),
 dict(n="06", gics="35", code="HLT", name="Health Care",
  question="Which clinicians, health informatics and life sciences experts can help you build safer systems of care?",
  frontiers=["Health informatics and digital health leads", "Interoperability and data-standards experts",
             "Regulatory and clinical development professionals", "Pharma manufacturing and quality practitioners"],
  moves=["Where does data get lost between care settings?", "How do you validate a system for regulators?",
         "What would you tell an architect new to health care?"],
  pen=("In health care, a system that works on paper can still fail a patient. Seek out practitioners who have seen both, "
       "and listen before you design.")),
 dict(n="07", gics="40", code="FIN", name="Financials",
  question="Who can show you how banks, insurers and investors manage risk and trust in practice?",
  frontiers=["Risk managers and actuaries", "Investment and banking professionals", "Open-source fintech contributors",
             "Banking and insurance SAP practitioners"],
  moves=["Which risk did your models miss, and what changed after?", "How do you balance speed and control?",
         "Where is the next skills gap in your team?"],
  pen=("Payroll taught me that every number on a payslip carries someone's trust. Financial experts carry that trust at scale. "
       "Ask them how they protect it.")),
 dict(n="08", gics="45", code="ITE", name="Information Technology",
  question="Which engineers, architects and governance experts can help you build technology people can rely on?",
  frontiers=["Enterprise and solution architects", "Cloud-native and open-source contributors",
             "IT audit, security and governance professionals", "SAP Community members and SAP Champions"],
  moves=["Which architecture decision would you reverse today?", "How do you keep governance light but real?",
         "What is the best question a junior engineer ever asked you?"],
  pen=("Enterprise architecture is my daily work. The best architects I know are generous with answers. "
       "Find them in communities and ask about the decisions they would make differently.")),
 dict(n="09", gics="50", code="COM", name="Communication Services",
  question="Who builds the networks, platforms and media that connect us, and what can they teach about scale?",
  frontiers=["Telecom network and operations engineers", "Internet governance and policy experts",
             "Digital media and platform leads", "Telecommunications SAP practitioners"],
  moves=["What breaks first when a platform grows fast?", "How do you plan for people who are not yet online?",
         "Which open standard made your work easier?"],
  pen=("Connection is the heart of this lab. The people who run our networks know what it takes to connect millions. "
       "Ask them how they think about the next person to come online.")),
 dict(n="10", gics="55", code="UTL", name="Utilities",
  question="Which power, water and grid experts can show you how essential services stay reliable?",
  frontiers=["Power-system and grid engineers", "Energy managers and efficiency engineers",
             "Open-source grid software contributors", "Utilities SAP practitioners"],
  moves=["How do you plan for a failure you have never seen?", "Where does meter data change decisions?",
         "What should every new utilities architect learn first?"],
  pen=("Utilities touch every home, which makes their practitioners some of the most practical teachers I know of. "
       "Ask them what reliability means on the worst day of the year.")),
 dict(n="11", gics="60", code="RES", name="Real Estate",
  question="Who designs, builds and manages the places we live and work, and how can you learn from them?",
  frontiers=["Surveyors and valuers", "Urban planners and developers", "Facility managers", "Green building and data-standards experts"],
  moves=["What makes a building easy to run for twenty years?", "Which data do you wish owners kept?",
         "How do green standards change early design?"],
  pen=("I work from Gurugram, a city that has grown fast around its people. Real estate experts can tell you what that growth "
       "asks of planners, builders and the systems behind them.")),
]

DOMAINS = [
 dict(n="D1", code="HCM", name="Human Capital Management", day="HCM Monday",
  desc="Meet HR, reward and people-technology practitioners who shape how work and careers are run.",
  signals=["HR business partners and HR leaders", "Reward and payroll specialists", "SuccessFactors and HR technology practitioners"],
  experiences=["Join one HR community chapter meeting", "Ask a payroll expert how they test a pay change", "Shadow an HR technology user group session"],
  moves=["Which people process would you redesign first?", "How do you measure whether a change helped employees?",
         "What do new HR consultants usually miss?"],
  pen=("My career started in SAP HCM and SuccessFactors, and I later worked as an HR business partner in a transformation team. "
       "HR practitioners helped me at every step. This lab is where you find yours.")),
 dict(n="D2", code="CXR", name="Customer Experience and Revenue", day="Revenue Tuesday",
  desc="Meet customer experience, sales and customer success practitioners who turn relationships into growth.",
  signals=["Customer experience leaders", "Revenue and sales operations practitioners", "Customer success managers"],
  experiences=["Attend a free revenue community session", "Ask a CX leader how they choose one metric", "Join a customer success chapter meetup"],
  moves=["Which customer signal do you trust most?", "How do sales and service share what they learn?",
         "What would you build first for a new CX team?"],
  pen=("Every learner who joins SuccessLabs is a relationship before they are a customer. CX experts understand that better "
       "than anyone. Ask them how they listen at scale.")),
 dict(n="D3", code="FNC", name="Finance", day="Finance Wednesday",
  desc="Meet accountants, controllers and finance transformation experts who keep enterprises honest and solvent.",
  signals=["Chartered and management accountants", "Controllers and finance business partners", "SAP finance practitioners"],
  experiences=["Attend one professional body CPD webinar", "Ask a controller how month-end really runs", "Post one finance question in an open forum"],
  moves=["Which control would you never remove?", "How do you explain numbers to non-finance leaders?",
         "Where is finance automation most useful today?"],
  pen=("Payroll and finance meet on every payday. I learned more from finance colleagues reconciling one stubborn number "
       "than from many manuals. Ask them for that story.")),
 dict(n="D4", code="PRC", name="Procurement", day="Procurement Thursday",
  desc="Meet buyers, category managers and supply market experts who decide what an enterprise spends and with whom.",
  signals=["Category managers and buyers", "Supplier relationship and risk leads", "Spend management and Ariba practitioners"],
  experiences=["Join a procurement network discussion", "Ask a category manager how they run a sourcing event", "Attend a local materials management chapter"],
  moves=["How do you judge a supplier beyond price?", "What makes a contract easy to manage later?",
         "Which procurement skill is most in demand?"],
  pen=("I have spent time on vendor reviews and requests for information as an enterprise architect. The best procurement "
       "experts ask sharper questions than any template. Learn their questions.")),
 dict(n="D5", code="SCM", name="Supply Chain", day="Supply Chain Friday",
  desc="Meet planners, logistics leaders and supply chain experts who move goods from source to customer.",
  signals=["Demand and supply planners", "Logistics and transport managers", "Supply chain SAP practitioners"],
  experiences=["Attend a supply chain association chapter event", "Ask a planner how they handle a forecast miss", "Join a women in supply chain leadership session"],
  moves=["Where does your plan meet reality first?", "How do you share risk with suppliers?",
         "Which certification helped your career most?"],
  pen=("My diploma in supply chain management showed me how many people stand between a factory and a family. "
       "Each one is an expert in their link. Ask them about it.")),
 dict(n="D6", code="BTM", name="Business Transformation", day="Transformation Saturday",
  desc="Meet architects, business analysts, project and change leaders who turn strategy into working change.",
  signals=["Enterprise architects", "Business analysts and project managers", "Change management practitioners", "SAP user group members"],
  experiences=["Join an architecture forum call", "Ask a change lead how they handled resistance", "Attend an SAP user group chapter in your region"],
  moves=["What made your last transformation succeed or stall?", "How do you keep architecture and change in step?",
         "Which framework do you actually use?"],
  pen=("My doctorate in strategic management and my work in transformation taught me that change is a team sport. "
       "Find the architects, analysts and change leads who have done it, and learn their playbooks.")),
 dict(n="D7", code="LDR", name="Leadership", day="Source Sunday",
  desc="Meet mentors, senior leaders and peer circles who help you lead with purpose and grow others.",
  signals=["Mentors on open mentoring platforms", "Chiefs of staff and senior operators", "Peer circles and leadership associations"],
  experiences=["Book one free mentoring call", "Start or join a peer circle", "Ask a leader how they choose what not to do"],
  moves=["Who helped you most early in your career, and how?", "How do you give feedback that lands?",
         "What would you tell your first-year self?"],
  pen=("I founded SuccessLabs Academy because I believe no one becomes great alone. Leaders who mentor others multiply that belief. "
       "Seek them out, and one day become one.")),
]
