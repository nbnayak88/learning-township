# -*- coding: utf-8 -*-
"""Content for CAP-EDU01 Pathshala Reborn (Citizen Architecture Program, Education special sector).
All school, people and numbers for the case school are fictional (synthetic). Real-world facts carry a source."""
FN = "Dr. Niladri Bihari Nayak, Founder and Enterprise Architect, SuccessLabs Academy"

META = dict(
    slug="pathshala-reborn",
    code="CAP-EDU01",
    case_code="OVG",
    name="Pathshala Reborn",
    tagline="From Empty Benches To Full Classrooms",
    full_title="Pathshala Reborn: The Citizen Education Architect BootCamp",
    program="Citizen Architecture Program (CAP)",
    sector="Education (special cross-domain sector, outside the 11 GICS sectors)",
    company="OmniVidya Government School Cluster",
    company_short="OmniVidya",
    synthetic=True,
    footer="OmniVidya Government School Cluster, its people and its figures are fictional. Real-world facts carry their source. Illustrative learning architecture. © SuccessLabs Academy.",
)

GROUPS = [
    # code, group, enterprise lens, analogy, who
    ("ST", "Students", "CX: customer", "Students are the customers the school exists for: they choose to come, stay and succeed, or quietly leave.", "12 student personas from age 5 to Class 12"),
    ("PA", "Parents", "CX: buyer and co-decision maker", "Parents are the buyers: they decide where the child goes and compare the school with a low-fee private school down the road.", "6 parent personas"),
    ("TE", "Teachers", "HCM: employees", "Teachers are the employees who deliver the promise: planning, deployment, development, wellbeing, recognition and careers.", "8 teacher personas"),
    ("AD", "Academic Admin", "Operations and ERP", "Academic administration is the operations backbone: records, timetable, meals, grants, data, exams and hostels.", "7 administration personas"),
    ("OF", "Education Officers", "Governance and portfolio", "District and block officers manage the school portfolio: planning, mergers, monitoring, budgets and accountability.", "6 officer personas (DEO, BEO and similar ranks)"),
    ("EC", "Ecosystem", "Partners and community", "Society around the school: panchayat, NGOs, CSR, EdTech, alumni, activists, health, media, colleges and employers.", "15 ecosystem personas"),
]

STAGES = ["1 Discover & Choose", "2 Enrol & Admit", "3 Onboard & Belong", "4 Learn & Practise", "5 Assess & Progress",
          "6 Support & Care", "7 Engage & Grow", "8 Retain & Recover", "9 Transition & Graduate", "10 Govern & Improve"]
STAGE_LENS = {  # stage -> (CX reading, HCM reading)
    "1 Discover & Choose": ("Awareness and school choice", "Attract teachers to rural posts"),
    "2 Enrol & Admit": ("Admission, documents and first contact", "Recruit and deploy"),
    "3 Onboard & Belong": ("First weeks, belonging and language bridge", "Induct and mentor"),
    "4 Learn & Practise": ("Everyday learning and practice", "Develop and coach"),
    "5 Assess & Progress": ("Assessment, feedback and promotion", "Performance and feedback"),
    "6 Support & Care": ("Health, safety, meals and inclusion", "Wellbeing and working conditions"),
    "7 Engage & Grow": ("Sports, arts, clubs and voice", "Recognition and communities"),
    "8 Retain & Recover": ("Attendance, dropout prevention and re-entry", "Retention and transfers"),
    "9 Transition & Graduate": ("Next class, higher education, jobs, alumni", "Career paths and retirement"),
    "10 Govern & Improve": ("Data, feedback and continuous improvement", "Workforce governance"),
}

PERSONAS = [
    ("ST-P01", "Mitu", "Anganwadi-to-Class-1 child (age 5-6)", "Students"),
    ("ST-P02", "Puja Naik", "First-generation learner, Class 4 girl", "Students"),
    ("ST-P03", "Sanjay Hansda", "First-generation learner, Class 2", "Students"),
    ("ST-P04", "Rani Behera", "Child with low vision (CWSN), Class 5", "Students"),
    ("ST-P05", "Bapi Patra", "Class 7 boy at risk of dropout (seasonal migration)", "Students"),
    ("ST-P06", "Lipsa Pradhan", "Class 9 girl, 6 km by bicycle", "Students"),
    ("ST-P07", "Ankit Sahu", "Class 10 board candidate (BSE Odisha)", "Students"),
    ("ST-P08", "Smruti Das", "Class 11-12 science aspirant", "Students"),
    ("ST-P09", "Raju Majhi", "Out-of-school child returning at 12", "Students"),
    ("ST-P10", "Ayush Mohanty", "AI-curious Class 8 student with a shared phone", "Students"),
    ("ST-P11", "Sneha Sethi", "High achiever, Class 6", "Students"),
    ("ST-P12", "Kabita Jena", "Class 6 girl back from a migrant family's years in Gujarat", "Students"),
    ("PA-P01", "Gopal Patra", "Daily-wage farm labourer, low literacy", "Parents"),
    ("PA-P02", "Sasmita Mohanty", "Aspirational parent weighing a private English-medium school", "Parents"),
    ("PA-P03", "Minati Naik", "Mother managing alone; husband on migrant work in Kerala", "Parents"),
    ("PA-P04", "Prakash Sahu", "School Management Committee (SMC) parent member", "Parents"),
    ("PA-P05", "Sarojini Behera", "Parent of a child with disability", "Parents"),
    ("PA-P06", "Budhuram Hansda", "First-generation school parent", "Parents"),
    ("TE-P01", "Sabita Mishra", "Headmaster", "Teachers"),
    ("TE-P02", "Debasis Rath", "Regular trained graduate teacher", "Teachers"),
    ("TE-P03", "Itishree Swain", "Contractual or junior teacher", "Teachers"),
    ("TE-P04", "Rohit Nayak", "Newly recruited teacher from another district", "Teachers"),
    ("TE-P05", "Pradeep Senapati", "Maths and science teacher", "Teachers"),
    ("TE-P06", "Hrushikesh Panda", "Teacher two years from retirement", "Teachers"),
    ("TE-P07", "Mamata Biswal", "Special educator", "Teachers"),
    ("TE-P08", "Sunita Murmu", "Odia and English language teacher", "Teachers"),
    ("AD-P01", "Bijay Kar", "School office assistant", "Academic Admin"),
    ("AD-P02", "Tapaswini Dash", "Cluster Resource Centre Coordinator (CRCC)", "Academic Admin"),
    ("AD-P03", "Manoj Barik", "Block Resource Centre Coordinator (BRCC)", "Academic Admin"),
    ("AD-P04", "Kuni Dei", "Mid-day meal (PM POSHAN) in-charge", "Academic Admin"),
    ("AD-P05", "Ashok Lenka", "UDISE+ and data nodal person", "Academic Admin"),
    ("AD-P06", "Anjali Toppo", "Hostel warden", "Academic Admin"),
    ("AD-P07", "Santosh Jena", "Exam centre superintendent", "Academic Admin"),
    ("OF-P01", "Dr. Ramakanta Pati", "District Education Officer (DEO)", "Education Officers"),
    ("OF-P02", "Sujata Acharya", "Block Education Officer (BEO)", "Education Officers"),
    ("OF-P03", "Alok Ray", "District Project Coordinator, Samagra Shiksha", "Education Officers"),
    ("OF-P04", "Dr. Meera Das", "DIET principal (teacher education)", "Education Officers"),
    ("OF-P05", "Arpita Singh", "District Collector (convergence)", "Education Officers"),
    ("OF-P06", "Niranjan Mahapatra", "State programme authority officer", "Education Officers"),
    ("EC-P01", "Bhagyalaxmi Sahoo", "Sarpanch, Gram Panchayat", "Ecosystem"),
    ("EC-P02", "Ritesh Kumar", "Education NGO coordinator (fictional Akshar Seva Trust)", "Ecosystem"),
    ("EC-P03", "Neha Agarwal", "CSR head (fictional Omni Steel Foundation)", "Ecosystem"),
    ("EC-P04", "Vikram Jena", "EdTech founder (fictional Vidyut Learn)", "Ecosystem"),
    ("EC-P05", "Saroj Mohapatra", "Alumni association president", "Ecosystem"),
    ("EC-P06", "Kalpana Nayak", "Education and RTE activist", "Ecosystem"),
    ("EC-P07", "Jamuna Dei", "Anganwadi worker (ICDS)", "Ecosystem"),
    ("EC-P08", "Pramila Sethy", "ASHA worker and RBSK health team link", "Ecosystem"),
    ("EC-P09", "Biswajit Rout", "Local journalist", "Ecosystem"),
    ("EC-P10", "Dr. Ashis Panda", "ITI and college principal", "Ecosystem"),
    ("EC-P11", "Farida Khan", "Manager at a local food-processing unit (employer)", "Ecosystem"),
    ("EC-P12", "Sanjukta Mallick", "District Child Protection Unit officer", "Ecosystem"),
    ("EC-P13", "Lalita Behera", "Mission Shakti women's self-help group leader", "Ecosystem"),
    ("EC-P14", "Gourang Charan Das", "Retired teacher and volunteer", "Ecosystem"),
    ("EC-P15", "Ananya Iyer", "Education researcher", "Ecosystem"),
]

# LIME 12 teaching alignment (proposed)
STREAM_OF_GROUP = {"Students": "UI-UX Architect", "Parents": "Business Architect", "Teachers": "Domain Architect",
                   "Academic Admin": "Data Architect", "Education Officers": "Enterprise Architect", "Ecosystem": "Integration Architect"}

CONTEXT_ROWS = [
    ("Case enterprise", "OmniVidya Government School Cluster (fictional): one Odia-medium Government High School (Classes 6-10), two feeder primary and upper-primary schools and one Anganwadi centre in a fictional block of coastal and tribal-mix Odisha."),
    ("Enrolment (fictional)", "612 children across the cluster in 2019-20, 418 in 2025-26. A low-fee English-medium private school opened 3 km away in 2021."),
    ("Teachers (fictional)", "18 sanctioned posts, 13 in position, 3 of them contractual. One feeder school runs with one teacher for most of the year."),
    ("What parents say (fictional)", "\"Private school children speak English.\" \"Teachers are busy with other work.\" \"The toilet is broken.\" \"My son uses ChatGPT on my phone anyway.\""),
    ("Real-world signal", "Odisha's government schools fell from 58,740 to 48,625 and their enrolment from 58.97 lakh to 50.46 lakh between 2015-16 and 2024-25 (Ministry of Education, Lok Sabha answer, 9 Feb 2026)."),
    ("Real-world signal", "A CAG audit of 2018-19 to 2022-23 found Odisha's secondary dropout rose from 9.5% to 17.7% and that merging 7,685 schools did not achieve its aims on enrolment or pupil-teacher ratio (CAG, 2025)."),
    ("Real-world signal", "Nationally, UDISE+ 2025-26 shows government enrolment down about 26 lakh in one year while private enrolment rose about 30 lakh (reported 8 Jul 2026)."),
    ("The citizen's lever", "Odisha's Panchasakha Shikhya Setu (formerly Mo School) matches citizen and alumni contributions two to one, with matching capped at Rs 50 lakh (reported 20 Dec 2024)."),
]

ELIM5 = dict(
    title="The Old Shop That Lost Its Customers",
    story=[
        "There was an old shop in the neighbourhood where everyone used to buy rice. Then a shiny new shop opened down the road with bright lights and English signboards.",
        "The old shop's rice was still good, but nobody told people that. Its roof leaked, the shopkeeper was often away filling forms, and nobody asked customers what they wanted.",
        "One day a girl who grew up buying rice there came home. She did not shout or blame. She asked every customer, every worker and every neighbour what would make them come back, wrote it all down, fixed the roof first, and told the whole neighbourhood what changed.",
        "The government school is the old shop. Students and parents are its customers, teachers are its workers, the officers own the chain of shops, and the town or village around it is the neighbourhood. Pathshala Reborn teaches you to be that girl.",
    ],
    rows=[("The old shop", "The government school"), ("Customers who buy rice", "Students and parents (CX lens)"),
          ("Shop workers", "Teachers (HCM lens)"), ("Stock, accounts and opening hours", "Academic administration (operations)"),
          ("The owner of all the shops", "District and block education officers (governance)"),
          ("Neighbours, suppliers and the local council", "Panchayat or ward, NGOs, CSR, EdTech, alumni (ecosystem)"),
          ("The girl who came home", "You, the citizen education architect")],
    remember="Listen to everyone, fix the roof first, and tell the whole community what changed.",
)

ARCH_FLOW = [
    ("Listen", "School visit, data baseline and listening circles with all six groups"),
    ("Map", "Ten-stage journey for students and parents, HCM lifecycle for teachers"),
    ("Require", "1,052 requirements by group, stage, theme and scenario"),
    ("Decide", "Fit-gap against existing schemes, three tabletop decisions"),
    ("Fund", "Community and alumni money with state matching, CSR and scheme convergence"),
    ("Deliver", "90-day Wave 0 quick wins, then the turnaround plan"),
    ("Measure", "Monthly school scorecard, termly social audit, annual review"),
]

CAPABILITIES = [
    ("Student experience (CX)", "Choice, admission, belonging, learning, care, voice, retention, transition", "Students, Parents"),
    ("Family engagement (CX)", "Odia and English communication, transparency, grievance, SMC", "Parents, Ecosystem"),
    ("Teacher workforce (HCM)", "Deployment, induction, development, workload, wellbeing, recognition, careers", "Teachers, Education Officers"),
    ("School operations", "Records, timetable, meals, grants, assets, exams, hostels, compliance", "Academic Admin"),
    ("Portfolio governance", "School mapping, mergers, rationalisation, monitoring, budgets, accountability", "Education Officers"),
    ("Ecosystem orchestration", "Panchayat, NGOs, CSR, EdTech standards, alumni, health, employers, media", "Ecosystem"),
    ("Data and AI governance", "Child data consent, AI use rules, early warning with human decisions", "All groups"),
]

STORY = dict(
    title="The Merger Letter",
    paras=[
        "It is late April. Headmaster Sabita Mishra has a letter from the block office: the cluster's smaller feeder school, now down to 19 children, is on the list for merger review. Block Education Officer Sujata Acharya wants a reply in three weeks.",
        "Prakash Sahu, the SMC member, wants to fight the letter in public. Alumni president Saroj Mohapatra has offered Rs 6 lakh through Panchasakha Shikhya Setu, which the state would match. Sasmita Mohanty has already paid the private school's admission fee for her daughter, \"just in case\".",
        "Teacher Pradeep Senapati says the real problem is not the building: he spends two days a week on surveys and data entry. Anganwadi worker Jamuna Dei says 14 children will turn six this year, and most families have not decided where to send them.",
        "Then Ayush, in Class 8, shows the headmaster a chatbot on his father's phone that answered his science homework in Odia. \"Why should I come to school?\" he asks, only half joking.",
        "You are the citizen education architect the SMC has asked for help. You have three weeks, a list of 1,052 requirements, and a choice to make first.",
    ],
    choose="Choose first: do you (A) spend the three weeks campaigning against the merger, (B) accept the merger and move the money to the high school, or (C) use the three weeks to win back the 14 Anganwadi children and publish a 90-day turnaround plan with the BEO?",
    reveal="Option C reframes the decision. The merger rule is about low enrolment; the BEO's own requirements (OVG-OF) ask for evidence of a credible turnaround and safe access. Winning back the six-year-olds, fixing the toilet, freeing teacher time and showing an AI plan gives the BEO something to approve. A public fight (A) hardens positions; accepting the merger (B) may push young children onto unsafe roads, which the CAG audit flagged as a real risk.",
    counter="Counterexample: if the feeder school is under 1 km from the lead school with a safe road and transport, a merger with a strong lead school can be the better choice. The architect follows evidence, not loyalty to a building.",
    coach=["Ask each table to name the customer, the employee and the governor in the story before they answer.",
           "Make teams defend their option with three requirement ids from at least three groups.",
           "Debrief: who was not in the room? (Usually the children and the parents who cannot read the notices.)"],
)

TABLETOP = [
    ("T1", "Merge Or Revive?", "The feeder school has 19 children and a merger review.", "Decide with the BEO using enrolment forecast, distance and safety, and a 90-day turnaround test. Record the decision and its review date.", "OVG-OF, OVG-PA, OVG-ST (Enrolment Turnaround)"),
    ("T2", "AI Homework On Phones: Ban Or Guide?", "Students use chatbots for homework on shared phones.", "Guide, not ban: AI literacy lessons, an AI-use policy agreed with parents, assessments that test thinking, and child data rules.", "OVG-ST (AI Literacy, AI Tutors), OVG-TE (AI For Teachers)"),
    ("T3", "Compete With The Private School Or Partner?", "A low-fee private school is drawing families with English and buildings.", "Compete on what parents value (English, safety, results, communication) and partner where it helps children (shared sports, events). Never run down the other school.", "OVG-PA (School Choice), OVG-EC"),
]

FITGAP = [
    # need, existing option, fit, label, decision
    ("Lifelong student identity and records", "APAAR ID and UDISE+", "Fits for identity and returns; school-level analytics are thin", "Documented by source", "Use APAAR and UDISE+ as the record of truth; build no parallel student register."),
    ("Foundational literacy and numeracy tracking", "NIPUN Bharat; Odisha NIPUN app", "Partial: tracks outcomes, not home support", "Documented by source", "Use the state app; add parent read-aloud nudges in Odia."),
    ("Teaching in Odia and English", "Odisha state curriculum in Odia medium with English taught from Class 1", "Partial: English confidence varies by school and teacher", "Conditional", "Train teachers in spoken English; build Odia-English word walls and bridge periods."),
    ("Digital content in Odia", "DIKSHA (QR-coded textbooks)", "Fits for content; offline use in low bandwidth is limited", "Limit noted", "Pre-load content on one offline device per class."),
    ("Hot cooked meals", "PM POSHAN", "Fits", "Documented by source", "Add a monthly parent tasting day and a meal-to-attendance check."),
    ("Health screening", "RBSK", "Fits", "Documented by source", "Schedule screening in the first term; track referrals to closure."),
    ("Community and alumni funding", "Panchasakha Shikhya Setu (formerly Mo School), 2:1 state matching up to Rs 50 lakh", "Fits", "Conditional", "Route alumni money through the scheme; publish every rupee."),
    ("Model infrastructure", "PM SHRI; Godabarish Mishra model primary schools", "Conditional: only selected schools", "Conditional", "Prepare the cluster's case for selection; do not wait for it."),
    ("AI classrooms and labs", "Odisha AI classrooms and robotics and AI labs (announced)", "Conditional: only selected schools", "Conditional", "Run AI literacy with existing devices while applying."),
    ("Parent communication in Odia voice", "No statewide service confirmed for this use", "Gap", "Illustrative", "Pilot a voice-note line run by the school with SMC consent."),
    ("Dropout early warning", "No school-level service confirmed", "Gap", "Governance gate", "Build a simple attendance-based watch list; humans decide every action; children's data under DPDP Act consent rules."),
    ("Teacher non-teaching workload", "No relief mechanism confirmed", "Gap", "Governance gate", "Log non-teaching hours for one term and take the evidence to the BEO."),
]

USECASES = [
    # id suffix, name, personas, problem, ai role, autonomy, human check, keywords (to link requirements), kpi
    ("01", "Early-Warning Dropout Radar", "ST-P05, ST-P09, PA-P01, AD-P02", "Children drift away before anyone notices.", "Flags children whose attendance, marks or migration signals show risk and suggests a home visit.", "L2 recommend", "Headmaster and class teacher decide every action; no child is labelled publicly.", ["early warning", "absent", "attendance", "dropout", "migrat"], "Children re-engaged within 10 school days of a flag"),
    ("02", "Odia Voice Parent Connect", "PA-P01, PA-P03, PA-P06", "Written notices do not reach low-literacy parents.", "Turns school notices into short Odia voice notes with an English text copy, and summarises parent replies.", "L3 act with approval", "A teacher approves every outgoing message.", ["voice", "parent", "odia", "whatsapp", "message", "sms"], "Parents reached by voice each month"),
    ("03", "FLN Reading Coach", "ST-P01, ST-P02, ST-P03, TE-P08", "Many children cannot read a Class 2 text by Class 5.", "Listens to a child read in Odia offline and suggests the next practice passage.", "L1 assist", "Teacher checks the level before it is recorded.", ["read", "literacy", "fln", "numeracy", "fluency"], "Share of Class 3-5 children reading a Class 2 text"),
    ("04", "Odia-English Bridge", "ST-P03, PA-P06, TE-P08", "Children lose confidence when they move between Odia lessons and English textbooks, apps and exams.", "Drafts Odia-English word lists, stories and worksheets.", "L1 assist", "The language teacher approves every item.", ["bridge", "bilingual", "spoken english", "odia-english", "word wall", "primer"], "Children reading grade-level text in Odia and English"),
    ("05", "Socratic AI Tutor", "ST-P07, ST-P10, ST-P11", "Students copy chatbot answers without learning.", "Guides with questions and hints instead of answers; works in Odia and English.", "L1 assist", "Teachers review usage logs weekly; parents agree to the use policy.", ["ai tutor", "chatbot", "homework", "tutor", "artificial intelligence"], "Students who can explain their own answer"),
    ("06", "Lesson And Worksheet Co-Pilot", "TE-P02, TE-P05, TE-P04", "Teachers lack time to prepare levelled material.", "Drafts lesson plans and three-level worksheets aligned to the state syllabus.", "L1 assist", "Teacher edits and owns every plan.", ["lesson plan", "worksheet", "teacher", "pedagogy", "remedial"], "Teacher preparation hours saved per week"),
    ("07", "Paperwork Assistant", "AD-P01, AD-P05, TE-P01", "Teachers lose teaching days to forms and returns.", "Pre-fills routine returns from school records and lists what still needs a human.", "L2 recommend", "Office assistant checks and the headmaster signs.", ["udise", "report", "return", "data entry", "paperwork", "record"], "Non-teaching hours per teacher per week"),
    ("08", "Meal And Health Monitor", "AD-P04, EC-P08, ST-P04", "Meal counts, health checks and referrals are tracked on paper.", "Matches meals served to attendance and tracks RBSK referrals to closure.", "L2 recommend", "MDM in-charge and ASHA confirm each exception.", ["meal", "poshan", "nutrition", "health", "rbsk", "screening"], "Referrals closed within 30 days"),
    ("09", "Enrolment Campaign Studio", "TE-P01, EC-P05, PA-P02, EC-P09", "Families never hear the school's good news.", "Turns real school results and events into posters, voice notes and open-day plans.", "L2 recommend", "SMC approves all public material; no child's photo without consent.", ["enrol", "campaign", "open day", "reputation", "admission", "private school"], "New admissions in Class 1 and Class 6"),
    ("10", "Career And Future-Of-Work Guide", "ST-P07, ST-P08, EC-P10, EC-P11", "Students choose streams without information.", "Explains streams, ITI courses, scholarships and local jobs, including how AI is changing them.", "L1 assist", "Career teacher reviews advice; families decide.", ["career", "stream", "iti", "vocational", "scholarship", "future of work"], "Class 10 students with a written next-step plan"),
    ("11", "Block Merger Decision Twin", "OF-P02, OF-P01, OF-P03", "Merger decisions miss distance, safety and future enrolment.", "Models enrolment forecasts, travel distance and transport cost for each option.", "L2 recommend", "BEO and DEO decide; SMC is heard before any decision.", ["merger", "consolidation", "school mapping", "rationalis", "distance"], "Decisions recorded with evidence and review date"),
    ("12", "Community Voice Analyser", "OF-P02, PA-P04, EC-P06, EC-P01", "Complaints and social audit findings get lost.", "Groups grievances and survey replies by theme and routes them to an owner.", "L2 recommend", "A named officer closes each grievance.", ["grievance", "complaint", "feedback", "social audit", "survey"], "Grievances closed within the stated time"),
]

PROMPT_TASKS = {
    "01": [("TE-P01", "Weekly risk list", "List the children absent for 5 or more of the last 10 school days, with a likely reason and a suggested first step for a home visit."),
           ("AD-P02", "Cluster pattern", "Compare absence across the three schools in the cluster and point out any pattern by month, class or habitation."),
           ("PA-P01", "Explaining the visit", "Write a short, kind Odia script the teacher can use when visiting a family whose child has missed school."),
           ("TE-P02", "Re-entry plan", "Draft a two-week catch-up plan for a Class 7 child returning after a month away."),
           ("OF-P02", "Block summary", "Summarise the block's dropout-risk signals without naming any child, for the monthly review.")],
    "02": [("TE-P01", "Voice notice", "Turn this written school notice into a 30-second Odia voice-note script in simple words."),
           ("TE-P08", "English version", "Draft a simple English version of this voice note for the language teacher to check."),
           ("PA-P04", "SMC invite", "Write a warm invitation to the next SMC meeting, with the date, time and three topics."),
           ("TE-P02", "Reply summary", "Summarise these parent voice replies into three themes and list the questions that need an answer."),
           ("AD-P01", "Exam reminder", "Write a reminder for parents about exam dates and what the child should bring.")],
    "03": [("TE-P08", "Next passage", "Given this child's reading level, suggest the next Odia practice passage and three questions."),
           ("TE-P02", "Class grouping", "Group these 30 children into three reading-level groups and suggest one activity for each."),
           ("PA-P03", "Home reading", "Write a short Odia message telling parents how to read with their child for 10 minutes at home."),
           ("AD-P02", "Cluster progress", "Summarise reading progress across the cluster this term for the CRCC review."),
           ("EC-P07", "Anganwadi readiness", "List five school-readiness activities an Anganwadi worker can do with five-year-olds.")],
    "04": [("TE-P08", "Word bridge", "Draft a 20-word Odia-English picture word list for Class 1 on the theme of the home."),
           ("TE-P08", "Bilingual story", "Draft a short bilingual story in Odia and English about a market day, for the language teacher to check."),
           ("PA-P06", "Parent welcome", "Draft a welcome message for first-generation school parents explaining how the school teaches Odia and English."),
           ("TE-P02", "Classroom phrases", "List 15 everyday classroom phrases in Odia and English that a teacher can use with Class 1."),
           ("OF-P04", "Teacher module", "Outline a two-hour DIET module on teaching early spoken English to children who learn in Odia.")],
    "05": [("ST-P10", "Hint, not answer", "Help me understand this science question by asking me questions, without giving the final answer."),
           ("ST-P07", "Board revision", "Quiz me on this BSE Odisha Class 10 maths chapter, one question at a time, and explain my mistakes."),
           ("ST-P11", "Stretch task", "Give me a harder problem on this topic and a hint I can ask for if I am stuck."),
           ("TE-P05", "Usage review", "Summarise this week's tutor logs: topics asked, common mistakes and students who may need help."),
           ("PA-P02", "Parent guide", "Explain in Odia, in five points, how a child should use an AI tutor without copying.")],
    "06": [("TE-P05", "Levelled worksheet", "Make a three-level worksheet (basic, standard, stretch) on fractions for Class 6 in Odia."),
           ("TE-P04", "Lesson plan", "Draft a 40-minute lesson plan on photosynthesis for Class 7 with one activity using local plants."),
           ("TE-P02", "Remedial plan", "Draft a four-week remedial plan for Class 8 children who cannot yet divide."),
           ("TE-P07", "Adapted material", "Adapt this worksheet for a child with low vision: larger print, oral options, tactile ideas."),
           ("TE-P03", "Activity bank", "List ten low-cost, no-device activities for teaching measurement.")],
    "07": [("AD-P05", "Return pre-fill", "From these school records, pre-fill the routine return and list every field that still needs checking."),
           ("AD-P01", "Register check", "Find mismatches between the admission register and the attendance register."),
           ("TE-P01", "Workload log", "Summarise this month's non-teaching hours by teacher and by task."),
           ("AD-P07", "Exam logistics", "Draft the checklist for running the exam centre on day one."),
           ("OF-P02", "Data request", "Draft a reply to the block office explaining which data is already in UDISE+ and need not be re-collected.")],
    "08": [("AD-P04", "Meal check", "Compare meals served with attendance for this month and list days that do not match."),
           ("EC-P08", "Referral tracker", "List RBSK referrals still open after 30 days, with the next step for each."),
           ("PA-P04", "Tasting day", "Draft the plan for a monthly parent tasting day for the mid-day meal."),
           ("AD-P06", "Hostel health", "Draft a weekly health check routine for the hostel warden."),
           ("TE-P07", "Disability support", "List assistive devices and certificates each child with disability still needs.")],
    "09": [("TE-P01", "Open day plan", "Plan a school open day for Anganwadi parents with five things they should see."),
           ("EC-P05", "Alumni appeal", "Write an alumni appeal for the toilet and library fund, mentioning the state matching."),
           ("PA-P02", "Fair comparison", "Draft a fair, factual comparison of what the government school offers free, without criticising any other school."),
           ("EC-P09", "Good news story", "Turn these three school results into a short local news story."),
           ("PA-P04", "Door-to-door script", "Write a script for SMC members visiting families of children turning six.")],
    "10": [("ST-P07", "After Class 10", "Explain the options after Class 10 in Odisha: science, commerce, arts, vocational and ITI, with what each leads to."),
           ("ST-P08", "Scholarships", "List the kinds of scholarships a Class 11 science student should ask about and the documents usually needed."),
           ("EC-P10", "ITI talk", "Draft a 10-minute talk for Class 9 about ITI trades and local jobs."),
           ("EC-P11", "Work visit", "Plan a safe half-day workplace visit for Class 9 to a food-processing unit."),
           ("ST-P10", "AI and jobs", "Explain how AI is changing three jobs in our district and what skills still matter.")],
    "11": [("OF-P02", "Option model", "Compare three options for a 19-child school: keep, merge, or keep with turnaround, on distance, safety, cost and enrolment."),
           ("OF-P01", "District view", "List the schools under merger review with enrolment trend and nearest school distance."),
           ("OF-P03", "Transport cost", "Estimate transport support needed if this school merges, with assumptions stated."),
           ("PA-P04", "SMC submission", "Draft the SMC's evidence-based submission for the merger review."),
           ("OF-P05", "Convergence", "List departments whose schemes could support this school's turnaround.")],
    "12": [("OF-P02", "Grievance themes", "Group these grievances by theme and suggest an owner and a closing date for each."),
           ("PA-P04", "Social audit", "Draft the agenda and question list for the termly social audit."),
           ("EC-P06", "RTE check", "List the RTE norms to check at this school and how to evidence each."),
           ("EC-P01", "Gram Sabha", "Draft a five-minute school update for the Gram Sabha."),
           ("OF-P01", "District report", "Summarise this quarter's community feedback for the district review.")],
}

UTILITY_SKILLS = [
    ("13", "Citizen Architect School Visit", "A structured visit checklist across the six groups and ten stages, ending in a one-page baseline."),
    ("14", "Requirement Triage", "Filters the 1,052 requirements to the 100 that matter most for a given school's baseline."),
    ("15", "School Turnaround Scorecard", "Builds a monthly scorecard: enrolment, attendance, reading, meals, teacher time and grievances."),
    ("16", "SMC Meeting Facilitator", "Prepares agenda, Odia minutes template and action log for School Management Committee meetings."),
]

PLAN = [
    ("Discover", "Weeks 1-2", "School visit with the six-group checklist; enrolment and attendance baseline from UDISE+ and registers; listening circles with children, parents and teachers.", "Gate D: baseline signed by headmaster and SMC"),
    ("Prepare", "Weeks 3-4", "SMC charter for the turnaround; named owners; alumni fund opened through Panchasakha Shikhya Setu; data and child-safety rules agreed.", "Gate P: charter, owners and consent rules agreed"),
    ("Explore", "Weeks 5-6", "Fit-gap workshops with the 1,052 requirements; pick the top 100 Must; run tabletop tests T1 to T3 with the BEO.", "Gate E: top 100 and decisions recorded"),
    ("Realize", "Weeks 7-10", "Quick wins: toilet and water, reading camps, Odia voice line, AI literacy lessons, teacher time log, open day.", "Gate R: quick wins verified by SMC walk-through"),
    ("Deploy", "Weeks 11-13", "Enrolment drive before the new session; door-to-door with Anganwadi; public results board; merger review submission.", "Gate Dp: Wave 0 report to BEO and Gram Sabha"),
    ("Run", "Month 4 onwards", "Monthly scorecard, termly social audit, yearly review and the next 100 requirements.", "Review: yearly turnaround review"),
]

RAID = [
    ("Risk", "Teacher vacancies stay unfilled and quick wins stall.", "High", "Volunteer and retired-teacher roster; evidence to BEO for deployment.", "TE-P01"),
    ("Risk", "The feeder school is merged before the turnaround can show results.", "High", "Submit evidence and a review date to the BEO in Week 6.", "PA-P04"),
    ("Risk", "Children's data is shared without consent through apps or partners.", "High", "Consent rules under the DPDP Act 2023; no partner gets child data without a signed agreement.", "OF-P02"),
    ("Risk", "A partner or EdTech provider overpromises and leaves.", "Medium", "Written outcomes, exit plan and no lock-in.", "EC-P03"),
    ("Risk", "AI tools give wrong answers or encourage copying.", "Medium", "Socratic settings, teacher review, AI literacy first.", "TE-P05"),
    ("Risk", "Cyclone or flood closes the school during the drive.", "Medium", "Continuity plan with take-home packs and voice lessons.", "TE-P01"),
    ("Assumption", "Alumni will contribute if every rupee is published.", "", "Test with a small first appeal.", "EC-P05"),
    ("Assumption", "State matching under Panchasakha Shikhya Setu remains open.", "", "Check the current scheme rules before the appeal.", "OF-P03"),
    ("Issue", "The toilet block has been unusable for months.", "", "First quick win with panchayat funds.", "EC-P01"),
    ("Issue", "Teachers spend about two days a week on non-teaching work (fictional baseline).", "", "Time log and Paperwork Assistant.", "TE-P01"),
    ("Dependency", "Anganwadi lists of children turning six.", "", "Monthly sync with the Anganwadi worker.", "EC-P07"),
    ("Dependency", "BEO approval for any change to school status.", "", "Fortnightly check-in during Wave 0.", "OF-P02"),
]

BUSINESS = dict(
    rows=[
        ("Enrolment (fictional cluster)", "418 in 2025-26", "520 by 2028-29", "Win back Class 1 and Class 6 entrants and cut dropouts."),
        ("Class 3-5 reading a Class 2 text", "Baseline in Week 2", "Up 20 points in two years", "Odisha rural average was 51.1% in ASER 2024 (real-world benchmark)."),
        ("Teacher non-teaching time", "About 2 days a week (fictional)", "Under 1 day a week", "Time log, paperwork assistant, BEO agreement."),
        ("Grievances closed on time", "Not tracked", "90% within the stated time", "Community Voice Analyser and named owners."),
        ("Family savings (illustrative)", "", "About Rs 9.6 lakh a year", "If 100 children return from schools charging Rs 800 a month (CSF: 70% of private pupils pay under Rs 1,000 a month)."),
        ("Community investment", "", "Rs 6 lakh alumni + up to Rs 12 lakh state matching", "Panchasakha Shikhya Setu matches two to one (scheme rules to be checked)."),
    ],
    why="A government school that loses its children loses its teachers, then its building, and finally the fairest start that every family, in a town or a village, can afford. Turning one cluster around is cheaper than any new school and shows the block a repeatable method.",
    note="Fictional baselines and targets. No achieved outcome is claimed. Real-world figures carry their sources below.",
)

LEVELS = [
    ("Origin Story", "Basics", "Anyone curious", "The story of why this bootcamp began, published and linked later.", "Not available", 0),
    ("Pre-Foundation", "BaseCamp", "New citizens", "Orientation: how a government school works in Odisha, the six groups and the glossary.", "Not available", 0),
    ("Foundation", "Citizen builder", "Volunteers, alumni, SMC members", "Run a structured school visit, read the 100 Must requirements and build a one-page baseline and scorecard.", "Visit checklist, baseline, scorecard", 1),
    ("Essentials", "Facilitator level", "School improvement facilitators, NGO staff, CRCCs", "Run listening circles and fit-gap workshops, write user stories and a 90-day turnaround plan with owners.", "Workshops, requirements, fit-gap, stories, tests, Wave 0 plan", 2),
    ("Advanced", "Education architect", "Education architects, BRCCs, DIET faculty, EdTech leads", "Design the CX, HCM, operations, governance and partner architecture with data and AI guardrails, and run tabletop tests T1 to T3.", "Architecture views, AI use cases, data rules, decisions", 3),
    ("Ultimate", "Leader level", "DEOs, Collectors, CSR heads, policy leads", "Decide investment, merger policy, risk appetite and a district roadmap from the business case.", "Business case, roadmap, go or no-go decision", 4),
]

SECTION_MARKS = [  # section, F, E, A, U (3 lead, 2 practise, 1 aware)
    ("Enterprise Context", 3, 2, 2, 3), ("Architecture", 1, 2, 3, 2), ("9P4V Framework", 2, 3, 3, 3), ("Story", 3, 2, 2, 3), ("Fit-Gap And Decisions", 1, 3, 3, 2),
    ("Business Requirements", 2, 3, 2, 1), ("Business Case", 1, 2, 2, 3), ("Delivery Pack", 2, 3, 2, 1),
    ("Online Resources", 3, 2, 2, 1), ("LIME 12 Map", 1, 1, 3, 2), ("Where This Continues", 1, 1, 2, 2),
]

NEXT = [
    ("Origin Story", "Published and linked later."),
    ("Pre-Foundation", "Learn how Odisha's school system is organised from state to cluster, and the six stakeholder groups."),
    ("Foundation", "Visit one government school with the checklist and publish its baseline to the SMC."),
    ("Essentials", "Facilitate one fit-gap workshop and a Wave 0 plan with named owners."),
    ("Advanced", "Defend the architecture and AI guardrails in the T1 to T3 tabletop tests."),
    ("Ultimate (this page)", "Present the business case and roadmap to a DEO or CSR board for a go or no-go decision. No result is achieved merely by completing a lesson."),
]

SOURCES = [
    ("Ministry of Education, annexure to Lok Sabha unstarred question 1405 (answered 9 Feb 2026): Odisha government schools and enrolment 2015-16 to 2024-25", "https://www.education.gov.in/sites/upload_files/mhrd/files/parliament_annexure_en/LSUQ_1405_en.pdf"),
    ("CAG performance audit of school education in Odisha, Chapter 3 (2025)", "https://saiindia.gov.in/uploads/download_audit_report/2025/Chapter-3-06938179c5c92a5.57357912.pdf"),
    ("CAG performance audit, Chapter 1: administrative structure (2025)", "https://saiindia.gov.in/uploads/download_audit_report/2025/Chapter-1-06938179c547bb4.78320082.pdf"),
    ("Careers360: UDISE+ 2025-26 government and private enrolment (8 Jul 2026)", "https://news.careers360.com/udise-plus-2025-26-sc-st-obc-enrolment-lowest-6-yr-8000-govt-schools-closed-26-lakh-student-dropout-rate-kendriya-vidyalaya-kv-jnv/amp"),
    ("OdishaTV: Odisha UDISE+ 2024-25 schools and enrolment (29 Aug 2025)", "https://odishatv.in/news/odisha/odisha-sees-decline-in-schools-enrolment-despite-national-rise-in-teacher-strength-udise-2024-25-270960"),
    ("OdishaTV: High Court division bench upholds merger of schools with fewer than 20 students (30 Oct 2024)", "https://odishatv.in/news/odisha/orissa-hc-rules-in-favour-of-state-govt-s-schools-merger-decision-247664"),
    ("Ommcom News: 5,633 low-enrolment schools merged in five years (5 Dec 2025)", "https://ommcomnews.com/odisha-news/5633-low-enrolment-schools-merged-in-odisha-in-five-years-minister/"),
    ("OrissaPOST: Panchasakha Shikhya Setu modalities and matching (20 Dec 2024)", "https://www.orissapost.com/odisha-govt-prescribes-modalities-for-implementation-of-panchasakha-sikhya-setu-scheme/"),
    ("OdishaBytes: Godabarish Mishra model primary schools (22 Jan 2025)", "https://odishabytes.com/odisha-to-have-godabarish-mishra-adarsha-prathamik-vidyalaya-in-all-panchayats-cm-says-5t-model-was-not-proper"),
    ("OdishaBytes: AI classrooms plan for Odisha schools (26 Jan 2026)", "https://odishabytes.com/odisha-plans-ai-classrooms-in-5000-schools-to-transform-learning/"),
    ("OdishaTV: ASER 2024 findings for Odisha (30 Jan 2025)", "https://odishatv.in/news/odisha/odisha-achieves-near-universal-pre-primary-enrollment-key-findings-of-aser-254742"),
    ("PIB: NEP 2020 key points (29 Jul 2020)", "https://pib.gov.in/PressReleasePage.aspx?PRID=1642049"),
    ("PIB: Computational thinking and AI curriculum for Classes 3-8 (1 Apr 2026)", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2247963"),
    ("Central Square Foundation: State of the Sector report on private schools, fact sheet (Jul 2020)", "https://centralsquarefoundation.org/Fact-sheet-State-of-the-Sector-Report-on-Private-Schools-in-India.pdf"),
    ("Muralidharan, Das, Holla, Mohpal: The fiscal cost of weak governance, teacher absence (NBER w20299)", "https://www.nber.org/papers/w20299"),
]

# Education domain inspiration (Field Book style). Proofread with a Sanskrit scholar before print.
EDU_DOMAIN = dict(
    name="EDU",
    cover=("#56C79A", "#E8F8FF"),
    shlokas=[
        ("विद्या ददाति विनयं विनयाद् याति पात्रताम्।", "Hitopadesha", "Knowledge gives humility, and humility makes one worthy."),
        ("न हि ज्ञानेन सदृशं पवित्रमिह विद्यते।", "Bhagavad Gita 4.38", "Nothing in this world purifies like knowledge."),
        ("सा विद्या या विमुक्तये।", "Vishnu Purana 1.19.41", "True learning is that which sets one free."),
        ("उत्तिष्ठत जाग्रत प्राप्य वरान्निबोधत।", "Katha Upanishad 1.3.14", "Arise, awake, and learn from the best."),
        ("सह नाववतु। सह नौ भुनक्तु। सह वीर्यं करवावहै।", "Taittiriya Upanishad, Shanti Mantra", "May teacher and student be protected, nourished and strong together."),
        ("तेजस्वि नावधीतमस्तु मा विद्विषावहै।", "Taittiriya Upanishad, Shanti Mantra", "May our learning shine, and may we never turn against each other."),
        ("मातृदेवो भव। पितृदेवो भव। आचार्यदेवो भव।", "Taittiriya Upanishad 1.11.2", "Honour your mother, your father and your teacher."),
        ("विद्याधनं सर्वधनप्रधानम्।", "Subhashita", "Knowledge is the greatest of all wealth."),
        ("नास्ति विद्यासमं चक्षुः।", "Mahabharata, Shanti Parva", "There is no eye like knowledge."),
        ("आचार्यात् पादमादत्ते पादं शिष्यः स्वमेधया। पादं सब्रह्मचारिभ्यः पादं कालक्रमेण च॥", "Subhashita", "A learner takes a quarter from the teacher, a quarter from their own thinking, a quarter from classmates and a quarter from time."),
        ("काकचेष्टा बकध्यानं श्वाननिद्रा तथैव च। अल्पाहारी गृहत्यागी विद्यार्थीपञ्चलक्षणम्॥", "Subhashita", "A student keeps a crow's effort, a heron's focus, light sleep, simple food and a willingness to leave comfort behind."),
        ("असतो मा सद्गमय। तमसो मा ज्योतिर्गमय।", "Brihadaranyaka Upanishad 1.3.28", "Lead us from untruth to truth, from darkness to light."),
        ("श्रद्धावाँल्लभते ज्ञानम्।", "Bhagavad Gita 4.39", "The one with faith and focus gains knowledge."),
        ("अभ्यासेन तु कौन्तेय वैराग्येण च गृह्यते।", "Bhagavad Gita 6.35", "It is mastered through steady practice."),
        ("क्षणशः कणशश्चैव विद्यामर्थं च साधयेत्।", "Subhashita", "Gain knowledge moment by moment, and wealth grain by grain."),
        ("सर्वद्रव्येषु विद्यैव द्रव्यमाहुरनुत्तमम्।", "Hitopadesha", "Of all possessions, knowledge is the finest."),
        ("गुरुर्ब्रह्मा गुरुर्विष्णुः गुरुर्देवो महेश्वरः।", "Guru Stotram", "The teacher creates, sustains and transforms."),
        ("उद्यमेन हि सिध्यन्ति कार्याणि न मनोरथैः।", "Hitopadesha", "Work succeeds through effort, not by wishing."),
        ("सं गच्छध्वं सं वदध्वं सं वो मनांसि जानताम्।", "Rig Veda 10.191.2", "Walk together, speak together, understand one another."),
        ("वसुधैव कुटुम्बकम्।", "Maha Upanishad 6.71", "The world is one family."),
        ("योगः कर्मसु कौशलम्।", "Bhagavad Gita 2.50", "Excellence is skill in action."),
    ],
    quotes=[
        ("A government school is a promise a society makes to every child.", FN),
        ("Education is the most powerful weapon which you can use to change the world.", "Nelson Mandela"),
        ("Fix the roof first; trust comes in through it.", FN),
        ("Children vote with their feet. Listen before they leave.", FN),
        ("A teacher freed from paperwork is a school reborn.", FN),
        ("Architect the school around the child, not the file.", FN),
        ("Every empty bench is a question the system has not answered.", FN),
    ],
    ritual=("Today I will listen to one child, one parent and one teacher before I design anything.",
            "I architect schools that children run towards.",
            "I see full classrooms, confident teachers and parents choosing the government school with pride.",
            "I am grateful for the teachers who stayed when the benches were empty."),
    day_sector=["A government school is a promise a society makes to every child.",
                "Every empty bench is a question the system has not answered.",
                "Children vote with their feet; listen before they leave.",
                "Fix the roof first; trust comes in through it.",
                "A teacher freed from paperwork is a school reborn.",
                "A strong government school gives every child, rich or poor, in a town or a village, the same fair start.",
                "Win back one six-year-old and you win back a family.",
                "My school, my pride."],
    day_topic=["Treat students as customers and teachers as colleagues.", "Publish every rupee.",
               "Let humans decide; let AI assist.", "Speak to parents in simple Odia.", "Evidence beats loyalty to a building."],
)

# Odia lines shown beside the English. Written for Odisha readers and checked by
# back-translation with Google Translate. Keys are the English text exactly.
ODIA = {
    "A government school is a promise a society makes to every child.": "ସରକାରୀ ବିଦ୍ୟାଳୟ ହେଉଛି ପ୍ରତ୍ୟେକ ପିଲା ପାଇଁ ସମାଜର ଏକ ପ୍ରତିଶ୍ରୁତି।",
    "Every empty bench is a question the system has not answered.": "ପ୍ରତ୍ୟେକ ଖାଲି ବେଞ୍ଚ ଏକ ପ୍ରଶ୍ନ, ଯାହାର ଉତ୍ତର ବ୍ୟବସ୍ଥା ଏଯାଏଁ ଦେଇନାହିଁ।",
    "Children vote with their feet; listen before they leave.": "ପିଲାମାନେ ସ୍କୁଲ ଛାଡ଼ିବା ଆଗରୁ ସେମାନଙ୍କ କଥା ଶୁଣନ୍ତୁ।",
    "Fix the roof first; trust comes in through it.": "ପ୍ରଥମେ ଛାତ ମରାମତି କରନ୍ତୁ; ବିଶ୍ୱାସ ସେହି ବାଟେ ଫେରିଆସେ।",
    "A teacher freed from paperwork is a school reborn.": "ଶିକ୍ଷକଙ୍କୁ କାଗଜପତ୍ରରୁ ମୁକ୍ତି ଦିଅନ୍ତୁ, ବିଦ୍ୟାଳୟ ପୁଣି ଜୀବନ୍ତ ହୋଇଉଠିବ।",
    "A strong government school gives every child, rich or poor, in a town or a village, the same fair start.": "ଏକ ସୁଦୃଢ଼ ସରକାରୀ ବିଦ୍ୟାଳୟ ସହର ହେଉ ବା ଗାଁ, ଧନୀ ହେଉ ବା ଗରିବ, ପ୍ରତ୍ୟେକ ପିଲାକୁ ସମାନ ସୁଯୋଗ ଦିଏ।",
    "Win back one six-year-old and you win back a family.": "ଗୋଟିଏ ଛଅ ବର୍ଷର ପିଲାକୁ ଫେରାଇ ଆଣନ୍ତୁ, ଗୋଟିଏ ପରିବାରକୁ ଫେରାଇ ଆଣିବେ।",
    "My school, my pride.": "ମୋ ସ୍କୁଲ, ମୋ ଗର୍ବ।",
    "Treat students as customers and teachers as colleagues.": "ଛାତ୍ରଛାତ୍ରୀଙ୍କୁ ଗ୍ରାହକ ଭଳି ଆଉ ଶିକ୍ଷକଙ୍କୁ ସହକର୍ମୀ ଭଳି ସମ୍ମାନ ଦିଅନ୍ତୁ।",
    "Publish every rupee.": "ପ୍ରତିଟି ଟଙ୍କାର ହିସାବ ସମସ୍ତଙ୍କ ଆଗରେ ରଖନ୍ତୁ।",
    "Let humans decide; let AI assist.": "ନିଷ୍ପତ୍ତି ମଣିଷ ନେବ; AI କେବଳ ସାହାଯ୍ୟ କରିବ।",
    "Speak to parents in simple Odia.": "ଅଭିଭାବକଙ୍କ ସହ ସରଳ ଓଡ଼ିଆ ଭାଷାରେ କଥା ହୁଅନ୍ତୁ।",
    "Evidence beats loyalty to a building.": "କୋଠା ପ୍ରତି ମୋହ ନୁହେଁ, ପ୍ରମାଣ ଦେଖି ନିଷ୍ପତ୍ତି ନିଅନ୍ତୁ।",
    "Today I will listen to one child, one parent and one teacher before I design anything.": "ଆଜି କିଛି ପରିକଳ୍ପନା କରିବା ଆଗରୁ ମୁଁ ଜଣେ ପିଲା, ଜଣେ ଅଭିଭାବକ ଓ ଜଣେ ଶିକ୍ଷକଙ୍କ କଥା ଶୁଣିବି।",
    "I architect schools that children run towards.": "ମୁଁ ଏମିତି ବିଦ୍ୟାଳୟ ଗଢ଼େ, ଯେଉଁଠିକୁ ପିଲାମାନେ ଖୁସିରେ ଦୌଡ଼ି ଆସନ୍ତି।",
    "I see full classrooms, confident teachers and parents choosing the government school with pride.": "ମୁଁ ଦେଖୁଛି ପିଲାଙ୍କ ହସରେ ଭରା ଶ୍ରେଣୀ, ଆତ୍ମବିଶ୍ୱାସୀ ଶିକ୍ଷକ, ଆଉ ଗର୍ବର ସହ ସରକାରୀ ସ୍କୁଲକୁ ବାଛୁଥିବା ଅଭିଭାବକ।",
    "I am grateful for the teachers who stayed when the benches were empty.": "ବେଞ୍ଚ ଖାଲି ପଡ଼ିଥିବା ବେଳେ ମଧ୍ୟ ଯେଉଁ ଶିକ୍ଷକମାନେ ରହିଗଲେ, ସେମାନଙ୍କ ପ୍ରତି ମୁଁ କୃତଜ୍ଞ।",
    "From Empty Benches To Full Classrooms": "ଖାଲି ବେଞ୍ଚ ପୁଣି ପିଲାଙ୍କ ହସରେ ଭରିବ",
    "Listen to everyone, fix the roof first, and tell the whole community what changed.": "ସମସ୍ତଙ୍କ କଥା ଶୁଣନ୍ତୁ, ପ୍ରଥମେ ଛାତ ମରାମତି କରନ୍ତୁ, ଆଉ କ'ଣ ବଦଳିଲା ସମସ୍ତଙ୍କୁ ଜଣାନ୍ତୁ।",
    "Pathshala Reborn": "ପାଠଶାଳା ପୁଣି ଜାଗିଛି",
}


# ---------------------------------------------------------------- 9P4V (author's SSBM Geneva DBA research)
THESIS = dict(
    title="From Vision to Venture: Enterprise Architecture in Odisha's Educational Landscape",
    author="Dr. Niladri Bihari Nayak", school="Swiss School of Business and Management (SSBM) Geneva", year="2025",
    degree="Doctor of Business Administration (DBA) thesis",
    rq="How can Enterprise Architecture (EA) principles be effectively implemented in Odisha's government school education system, what challenges come with adopting it, and how can they be reduced?",
    method="Mixed methods: twelve district case studies, semi-structured interviews, surveys and document review, with a participatory approach that co-creates solutions with stakeholders.",
    quote="This research provides a repeatable way to deliver educational outcomes at scale, empowering every learner to thrive.",
)

NINE_P = [  # pillar, meaning (from the research), what it looks like in this case
    ("Policy", "The formal rules and strategic guidelines that set the direction.", "NEP 2020, RTE, child-data consent, AI use rules and SMC decisions that every turnaround step must respect."),
    ("Practice", "The established methods and skills used in daily educational delivery.", "Odia-first teaching with English, foundational reading and maths, remedial periods, assessment and wellbeing in every classroom."),
    ("Process", "The defined workflows, from student enrolment through to placement.", "Admission, attendance and early warning, meals, exams, migration, re-entry and the move to higher education."),
    ("Project", "The specific, temporary efforts, like building new facilities or developing new curricula.", "Toilets, roofs, labs, disaster readiness, school mapping and any merger decision, each with an owner and an end date."),
    ("Product", "The tangible outputs and services, from learning modules to the skilled graduates themselves.", "What families choose: results, skills, career guidance, entrepreneurship and the school's reputation against private schools."),
    ("Portfolio", "The strategic management of all initiatives to make sure they stay aligned.", "Block-level budgets, grants, dashboards, UDISE+ data, teacher deployment and the decision on which schools to turn around first."),
    ("People", "The human capital, students, teachers, administrators and partners, whose engagement matters most.", "Teacher recruitment, growth, workload and recognition; parents, alumni, volunteers and community ownership."),
    ("Platform", "The technological and physical infrastructure that supports learning and operations.", "Smart classrooms, AI tutors with human checks, student records, offline content, transport and hostels."),
    ("Program", "The coordinated initiatives, like the 5T High School Transformation and Entrepreneurship Development Programmes.", "Mo School alumni giving, scholarships, nutrition and health convergence, girls' education, NGO and CSR partnerships."),
]

PILLAR_OF_THEME = {
    "Policy": ["Policy Implementation (NEP 2020, RTE)", "AI Policy & Data Governance", "Child Rights & Advocacy", "Compliance & Audit", "Ethics, Data Sharing & AI Safeguards",
               "Safety & Child Protection", "Panchayat & Local Governance", "School Management Committee", "Transparency & Progress Reporting",
               "Grievance Redressal & Accountability", "Monitoring & Inspection", "Entitlements & Cost Of Schooling"],
    "Practice": ["Pedagogy & Classroom Practice", "Foundational Literacy & Numeracy", "Maths & Science Learning", "English & Communication", "Odia & English Language Bridge",
                 "Remedial & Personalised Learning", "Assessment & Board Exam Readiness", "Classroom Experience", "Early Years & School Readiness", "Arts, Odia Culture & Heritage",
                 "Life Skills & Citizenship", "Sports & Physical Education", "AI For Teachers", "Teacher Communities Of Practice", "Children With Special Needs", "Mental Health & Wellbeing"],
    "Process": ["Enrolment & Admission", "Admissions & Records Administration", "Attendance & Early Warning", "Attendance Operations", "Dropout Prevention & Re-entry",
                "Migration & Mobility", "Transition To Higher Education", "Examinations & Assessment Operations", "Timetable & Academic Calendar", "Mid-Day Meal Operations",
                "Hostel & Residential Operations", "Grievance & Feedback", "Communication In Odia & Local Languages", "Crisis Management", "Onboarding & Belonging"],
    "Project": ["Infrastructure & Sanitation", "Infrastructure & Asset Management", "Disaster & Climate Resilience", "School Consolidation & Mergers",
                "Enrolment Planning & School Mapping", "Research & Evidence"],
    "Product": ["Vocational & Skill Education", "Career Guidance & Future of Work", "Entrepreneurship & Innovation", "Skills & Employer Linkages",
                "Clubs, Competitions & Student Leadership", "AI Literacy & Responsible AI Use", "School Choice & Reputation", "School Choice Versus Private Schools",
                "Trust & Reputation", "Media & Public Narrative"],
    "Portfolio": ["Budget, Grants & Convergence", "School Grants & Procurement", "Data-Driven Decisions & Dashboards", "Data, UDISE+ & Reporting",
                  "Cluster & Block Academic Support", "Teacher Rationalisation", "Workforce Planning & Deployment", "Recognition Of Turnaround Schools",
                  "Student Voice & Experience Measurement"],
    "People": ["Recruitment & Onboarding", "Professional Development", "Career Paths & Leadership", "Wellbeing & Working Conditions", "Workload & Non-Teaching Duties",
               "Recognition & Motivation", "Retention & Transfers", "Performance & Feedback", "Parent Engagement & Learning At Home", "Parent Wellbeing & Livelihood Links",
               "Digital & AI Literacy For Parents", "Alumni & Lifelong Learning", "Alumni Networks", "Community Ownership", "Volunteering"],
    "Platform": ["Digital & Smart Classrooms", "AI Tutors & Learning Assistants", "Digital Operations & AI Automation", "Student Records & Digital Identity",
                 "EdTech Partnerships & Standards", "Hostels, Transport & Access"],
    "Program": ["Scholarships & Entitlements", "Nutrition & Health", "Health & Nutrition Convergence", "Girls' Education & Hygiene", "NGO & Civil Society Partnerships",
                "Public-Private & Community Partnerships", "CSR & Philanthropy"],
}

FOUR_V = [  # value driver, meaning, moves in this bootcamp, how you know
    ("Vision", "A shared north star, aligned with policy.", "Listen, Map", "Every group can say in one line why this school should be the first choice, and the SMC has signed it."),
    ("Value", "Value for learners, teachers and society, with discipline on cost against impact.", "Require, Decide, Fund", "Each rupee and each requirement is tied to a child outcome, and the fit-gap shows what existing schemes already pay for."),
    ("Victory", "Celebrate every small win, because each one moves the venture to the next level.", "Deliver (Wave 0, first 90 days)", "Quick wins are published to parents every month: a fixed toilet, a full timetable, a reading score that rose."),
    ("Venture", "The entrepreneurial undertakings that grow from the work, the visible result of the vision.", "Measure, then scale", "Enrolment rises, graduates find work or start ventures, and the model moves to lighthouse schools across the block."),
]

PLAYS = [  # from the research: four transformation plays built from the pillars
    ("Leadership development", "People + Practice + Performance", "Align leaders to the vision, set a rhythm for decisions, and model the behaviour that delivers value."),
    ("Strategic alignment", "Policy + Portfolio + Process", "Turn the vision into a capability roadmap, manage change, and tie budgets to outcomes."),
    ("Cultural transformation", "Principles + People + Practice", "Assess the culture, improve communication, and build transparency and teamwork that fuel small wins."),
    ("Innovation management", "Platform + Product + Program", "Pick high-impact experiments, use resources well, and scale proven wins into ventures."),
]

CCA = [  # cross-case patterns from the twelve Odisha case studies
    ("Community and alumni involvement", "Alumni and community money, often matched by government grants, plus active help from planning to delivery and WhatsApp groups that keep support going."),
    ("Adaptive infrastructure", "Classrooms, libraries, labs and toilets renovated to each school's need, with boundary walls and CCTV for safety."),
    ("Technology for learning", "Smart classrooms, computer labs and new tools such as voice assistants for interactive lessons."),
    ("Sustainable practice", "Solar power, school gardens and eco-clubs."),
    ("Education beyond marks", "Sports facilities, clubs and life-skills training for all-round development."),
]

EA_CHALLENGES = [  # challenge, how the research suggests reducing it
    ("Resistance to Enterprise Architecture", "Explain the why in plain language and show early value."),
    ("Goals that do not fit schools", "Write goals in terms of learning, retention and safety, not IT."),
    ("Limited resources and expertise", "Build local capacity and reuse state-supported shared services."),
    ("Complex implementation", "Think big, start small: work in phases with a pilot first."),
    ("Integration with existing systems", "Use a service-oriented design and the national IndEA reference models."),
    ("Weak stakeholder buy-in", "Co-create with teachers, parents, students and officers from day one."),
    ("Drift from educational outcomes", "Link every initiative to an education KPI and review it each term."),
]

RECOMMENDATIONS = [
    "Adopt the 9P4V framework as the shared playbook for school reform.",
    "Set up an Enterprise Architecture governance cell inside the education department.",
    "Launch pilots in lighthouse districts to test, refine and then scale the framework.",
    "Adapt national frameworks such as IndEA to local school needs rather than copying them.",
]

LEANIX = [  # level, meaning, example from the research
    ("Idea", "A suggestion that is not approved yet.", "Augmented reality educational tours"),
    ("Project", "A time-bound effort with clear deliverables.", "AI-assisted learning in classrooms"),
    ("Program", "A group of related projects with one strategic goal.", "Digital literacy advancement"),
    ("Epic", "A large initiative that spans programs and projects.", "Technology-enabled education ecosystem"),
]
