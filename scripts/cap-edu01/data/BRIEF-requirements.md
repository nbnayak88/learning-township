# Pathshala Reborn (CAP-EDU01) — requirement-writing brief (shared by all writers)

Context: a Citizen Architecture Program (CAP) bootcamp. A citizen "education architect" redesigns a
struggling Odia-medium GOVERNMENT school cluster in rural Odisha, India, whose enrolment falls every year
while parents pay for low-fee private (often English-medium) schools. AI has disrupted learning (students
use phone chatbots; parents expect digital; jobs are changing). Enterprise lens: students and parents are
CUSTOMERS (CX), teachers are EMPLOYEES (HCM), academic admin is OPERATIONS, district/block officers are
GOVERNANCE/PORTFOLIO, the wider ecosystem is PARTNERS/COMMUNITY.
Fictional case school (synthetic, illustrative): "OmniVidya Government School Cluster" — a Government
High School (Classes 6-10, Odia medium, BSE Odisha) with two feeder primary/upper-primary schools and an
Anganwadi centre, in a fictional block of coastal/tribal-mix Odisha. Never name a real school.

## The 10 journey stages (use EXACTLY these strings in "stage")
1 Discover & Choose | 2 Enrol & Admit | 3 Onboard & Belong | 4 Learn & Practise | 5 Assess & Progress
6 Support & Care | 7 Engage & Grow | 8 Retain & Recover | 9 Transition & Graduate | 10 Govern & Improve
(For teachers read them as HCM: attract, recruit/deploy, onboard, develop, performance, wellbeing,
recognition, retain, career/retire, governance. "lens" field says which lens, e.g. "CX: Retain", "HCM: Develop".)

## Personas (use these ids in "persona_id")
Students: ST-P01 Anganwadi-to-Class-1 child (age 5-6); ST-P02 first-generation primary girl (Class 4);
ST-P03 tribal-language child (Santali/Ho/Kui/Saora etc. at home); ST-P04 child with disability (CWSN);
ST-P05 upper-primary boy at risk of dropout (seasonal migration, farm/brick-kiln work); ST-P06 Class 9 girl
(long walk, cycle, safety); ST-P07 Class 10 board candidate (BSE Odisha HSC); ST-P08 Class 11-12 / +2
aspirant (science/commerce/vocational); ST-P09 out-of-school child returning; ST-P10 AI-curious digital
student; ST-P11 high achiever / gifted; ST-P12 child of a family returning from migrant work in another state.
Parents: PA-P01 daily-wage, low-literacy parent; PA-P02 aspirational parent weighing a private English-medium
school; PA-P03 single mother / father away on migrant work; PA-P04 School Management Committee (SMC) parent
member; PA-P05 parent of a child with disability; PA-P06 tribal parent.
Teachers: TE-P01 Headmaster/Head Teacher; TE-P02 regular trained graduate teacher; TE-P03 contractual or
junior teacher; TE-P04 newly recruited teacher; TE-P05 maths/science subject teacher; TE-P06 teacher near
retirement; TE-P07 special educator; TE-P08 language teacher (Odia/English/tribal MLE).
Academic admin: AD-P01 school office assistant/clerk; AD-P02 Cluster Resource Centre Coordinator (CRCC);
AD-P03 Block Resource Centre Coordinator (BRCC); AD-P04 mid-day meal (PM POSHAN) in-charge; AD-P05 UDISE+/
data nodal person; AD-P06 hostel warden; AD-P07 exam centre superintendent.
Officers: OF-P01 District Education Officer (DEO); OF-P02 Block Education Officer (BEO); OF-P03 District
Project Coordinator, Samagra Shiksha; OF-P04 DIET principal (teacher education); OF-P05 District Collector
(convergence); OF-P06 state directorate / programme authority officer.
Ecosystem: EC-P01 Sarpanch / Gram Panchayat; EC-P02 education NGO; EC-P03 CSR funder; EC-P04 EdTech provider;
EC-P05 alumni association; EC-P06 education/RTE activist; EC-P07 Anganwadi worker (ICDS); EC-P08 health
team (ASHA/RBSK); EC-P09 local media; EC-P10 college/ITI/university; EC-P11 local employer/industry;
EC-P12 child protection (Childline 1098, CWC/DCPU); EC-P13 women's self-help group (Mission Shakti SHG);
EC-P14 volunteer / retired teacher; EC-P15 researcher / think tank.

## Output: JSON Lines, one object per line, UTF-8, no trailing commas
{"id":"<PREFIX>-001","group":"Students|Parents|Teachers|Academic Admin|Education Officers|Ecosystem",
 "persona_id":"ST-P02","lens":"CX: Learn","stage":"4 Learn & Practise","theme":"Foundational Literacy",
 "type":"Process|People|Technology & AI|Policy|Infrastructure|Data",
 "requirement":"One clear, testable sentence starting 'The school shall ...' / 'The system shall ...' / 'The BEO shall ...' etc.",
 "outcome":"The measurable result for that stakeholder (a target is fine; do not state invented statistics as facts).",
 "priority":"Must|Should|Could","verify":"Inspection|Test|Walkthrough|Demonstration|Analysis",
 "scenario":"Everyday|AI Disruption|Crisis & Disaster|Equity & Inclusion|Enrolment Turnaround|Policy & Compliance"}

## Quality rules
- Every requirement distinct (no rewording of another), concrete, specific to rural Odisha government schools.
- Cover all 10 stages for your group (spread roughly evenly where it makes sense) and use many personas.
- About 15% scenario "AI Disruption" (chatbot homework, AI tutors, deepfakes, AI literacy, data privacy,
  jobs changing), about 8% "Crisis & Disaster" (cyclone, flood, heatwave, pandemic closure, school merger),
  about 20% "Equity & Inclusion", about 15% "Enrolment Turnaround" (winning back parents from private schools).
- Priority mix about 40% Must, 40% Should, 20% Could.
- Real Indian schemes/systems may be named as context (Samagra Shiksha, NEP 2020, RTE Act 2009, PM POSHAN,
  UDISE+, APAAR ID, DIKSHA, NIPUN Bharat, PM SHRI, NCF, RBSK, Childline 1098). Never name a private company,
  real NGO or real school. No caste slurs; refer to SC/ST communities respectfully.
- Plain English, one sentence each for requirement and outcome.
