"""Shared content for the Audit BootCamp series (AI audit of each enterprise domain).

Source material: the one-page "The whole audit process on one page" map supplied by the owner (2026-12-18).
Everything the map does not say is generated from its section names and labelled Illustrative.
Facts taken from the map: sections 4 to 13; 8-factor risk tiering (F1-F8 scored 1-4, inherent risk 8-32;
Tier 1 8-12, Tier 2 13-19, Tier 3 20-26, Tier 4 27-32); annual and material-change reassessment; board-approved AI policy and RACI;
complete AI inventory (in-house, API, SaaS); pre-deployment AIIA mandatory for Tier 2-4; 9 core domains plus section 9 GenAI/RAG/agent controls;
section 10 AI VAPT (< 12 months), 180-day logs, 6-hour CERT-In SLA; section 11 contestability (HITL, HOTL, HOVL overrides);
core audit process 7.1 Initiation, 7.2 Risk and Scoping, 7.3 Audit Planning, 7.4 Fieldwork, 7.5 Analysis, 7.6 Reporting (loops back to 7.1);
design and operating effectiveness (7.5); assurance opinion (12.4): Satisfactory, With Reservations, Requires Significant Improvement,
Unsatisfactory (3-month mandatory re-audit); findings (12.1, 12.5): Critical immediate containment and 2+ Critical means re-audit, High escalated,
Moderate 30-day plan and 60-day fix, Low 3-month fix, verified root-cause closure; 5-level maturity (13) L1 Ad hoc to L5 Optimising, weakest-link rule across the 9 core domains.
"""

DOMAIN_TOPS = {
    "HR": "01-HR-Human-Capital-Capability-Academy-Workforce-Monday",
    "CX": "02-CRM-Customer-Experience-Capability-Academy-Revenue-Tuesday",
    "FI": "03-FI-Finance-Capability-Academy-Finance-Wednesday",
    "PROC": "04-PROC-Procurement-Capability-Academy-Procurement-Thursday",
    "SCM": "05-SCM-Supply-Chain-Management-Capability-Academy-Supply-Chain-Friday",
    "BTM": "06-BTM-Business-Transformation-Capability-Academy-Transformation-Saturday",
    "LIT": "07-LIT-Leadership-and-Identity-Transformation-Capability-Academy-Source-Sunday",
}

# (stream code, domain key, folder, short code, title, system under audit)
STREAMS = [
    ("HRAU01", "HR", "HRAU01-AAH1-Auditing-AI-In-Human-Resources", "AAH1", "Auditing AI In Human Resources", "SAP SuccessFactors with SAP Business AI and Joule (HR AI estate)"),
    ("CXAU01", "CX", "CXAU01-AAC1-Auditing-AI-In-Customer-Experience", "AAC1", "Auditing AI In Customer Experience", "SAP customer experience suite with SAP Business AI and Joule (CX AI estate)"),
    ("FIAU01", "FI", "FIAU01-AAF1-Auditing-AI-In-Finance", "AAF1", "Auditing AI In Finance", "SAP S/4HANA Finance with SAP Business AI and Joule (finance AI estate)"),
    ("PRAU01", "PROC", "PRAU01-AAP1-Auditing-AI-In-Procurement", "AAP1", "Auditing AI In Procurement", "SAP Ariba and S/4HANA procurement with SAP Business AI (procurement AI estate)"),
    ("SCAU01", "SCM", "SCAU01-AAS1-Auditing-AI-In-Supply-Chain", "AAS1", "Auditing AI In Supply Chain", "SAP supply chain solutions with SAP Business AI (supply chain AI estate)"),
    ("BTAU01", "BTM", "BTAU01-AAB1-Auditing-AI-In-Business-Transformation", "AAB1", "Auditing AI In Business Transformation", "SAP Signavio, LeanIX and SAP Cloud ALM with SAP Business AI (transformation AI estate)"),
    ("LIAU01", "LIT", "LIAU01-AAL1-Auditing-AI-In-Leadership-And-Identity", "AAL1", "Auditing AI In Leadership And Identity", "SAP identity and access, learning and leadership tools with SAP Business AI"),
]

# Seven stage names follow the audit map: governance and inputs (section 4 to 6, 8 to 11), core audit (section 7), outcomes (section 12 and 13).
STAGES = ["Governance, policy and RACI", "AI inventory and classification", "Risk tiering", "Impact assessment before deployment",
          "Audit initiation and independence", "Risk and scoping", "Audit planning and evidence requests", "Fieldwork and technical AI tests",
          "Analysis, findings and root cause", "Reporting, CAP closure and maturity"]
MAP_REF = ["Section 4 and 8.1", "Section 8.1", "Section 5", "Section 5 and AIIA", "Section 7.1", "Section 7.2", "Section 7.3", "Section 7.4, 9, 10 and 11",
           "Section 7.5 and 12.1", "Section 7.6, 12 and 13"]
VERIFY = ["Inspection", "Inspection", "Walkthrough", "Inspection", "Walkthrough", "Walkthrough", "Inspection", "Test", "Analysis", "Analysis"]

# TEMPLATES[stage] has four variants; {ai} an AI system in the domain, {ai2} another, {pop} people affected, {event} a trigger, {rule} the sector rule, {sys} source systems
TEMPLATES = {
 0: ["Keep a board-approved AI policy with a RACI that names who owns, who approves and who is informed for {ai}, reviewed at least yearly.",
     "Name an accountable executive for every AI use that touches {pop}, and record the decision rights in the RACI.",
     "Define in policy how exceptions to AI controls for {ai2} are requested, approved, time-limited and reported to the board.",
     "Link the AI policy to {rule}, so an auditor can trace each obligation to a control and an owner."],
 1: ["Record {ai} in one AI inventory entry that states owner, purpose, data used, model source (in-house, API or SaaS) and the people it affects.",
     "Find AI features switched on inside {sys} that nobody registered, and add them to the inventory with an owner.",
     "Classify {ai2} by purpose and by effect on {pop}, so the risk tier can be scored from the inventory alone.",
     "Review the inventory every quarter and after {event}, and retire entries for AI that is no longer in use."],
 2: ["Score {ai} on the eight risk factors F1 to F8, each from 1 to 4, and keep the working so a second person can reproduce the total.",
     "Assign {ai2} to Tier 1 (8 to 12), Tier 2 (13 to 19), Tier 3 (20 to 26) or Tier 4 (27 to 32) from its inherent-risk total, with the approver named.",
     "Re-score {ai} every year and after a material change such as {event}, and show what moved the tier.",
     "Challenge any tier for {ai2} that looks low for its effect on {pop}, and record the challenge and its outcome."],
 3: ["Complete the pre-deployment AI impact assessment (AIIA) for {ai} before it goes live, because Tier 2 to 4 systems cannot launch without one.",
     "Record in the AIIA for {ai2} who could be harmed among {pop}, how it would be noticed and who can stop the system.",
     "Hold deployment of {ai} until the AIIA findings are closed or accepted by the accountable executive, in writing.",
     "Link each AIIA to the inventory entry and the tier for {ai2}, so the audit can start from one record."],
 4: ["Issue an audit mandate for {ai} that states purpose, scope and reporting line, approved by someone outside the team that runs the system.",
     "Confirm the independence of the audit team for {ai2}, including any past involvement in building or approving it.",
     "Sign an engagement letter for the audit of {ai} that lists access to people, logs, models and test data.",
     "Record how the audit of {ai2} will treat the findings of earlier audits and any open corrective action plans."],
 5: ["Validate the tier of {ai} at the start of scoping and record whether the audit depth matches it.",
     "Check the statement of applicability (SoA) for {ai2}: which controls apply, which do not, and why.",
     "List the external obligations that touch {ai}, including {rule}, and map each to a control to be tested.",
     "Agree the scope boundary for {ai2}: models, prompts, retrieval sources, agents, vendors and the people they affect in {pop}."],
 6: ["Draw a sampling plan for {ai} that states population, sample size, method and why it is enough for the tier.",
     "Write a test plan for {ai2} that separates design tests from operating-effectiveness tests and names the evidence for each.",
     "Issue an evidence request list for {ai} with owner, due date and the system or person that holds each item.",
     "Schedule interviews, live demonstrations and technical tests of {ai2} so staff in {pop} and the model owners are not surprised."],
 7: ["Interview the owner and operators of {ai}, and compare what they say with the inventory entry and the logs.",
     "Watch a live demonstration of {ai2} on a real case and record each human decision point and override.",
     "Run technical AI tests on {ai}: bias and fairness checks, robustness, accuracy drift, prompt-injection and data-leak tests where it applies.",
     "Confirm that {ai2} keeps logs for 180 days, passed an AI vulnerability and penetration test within 12 months, and can meet the 6-hour CERT-In reporting SLA where it applies."],
 8: ["Rate each finding on {ai} for severity as Critical, High, Moderate or Low, using the written criteria and a second reviewer.",
     "Trace each finding on {ai2} to a root cause in design, operation, people or vendor, not only to the symptom.",
     "State for {ai} whether each control is effective in design and effective in operation, with the evidence for both.",
     "Share the draft report on {ai2} with the owner for factual accuracy before it is finalised, and record the changes made."],
 9: ["Give the final assurance opinion on {ai} as Satisfactory, With Reservations, Requires Significant Improvement or Unsatisfactory, with the reasons.",
     "Track every corrective action plan (CAP) for {ai2} to closure, with owner, due date and verified root-cause closure.",
     "Trigger the re-audit rules for {ai}: a mandatory re-audit within 3 months after an Unsatisfactory opinion, and a re-audit when 2 or more Critical findings exist.",
     "Rate the maturity of each of the 9 core domains for {ai2} from L1 Ad hoc to L5 Optimising, and report the weakest domain as the overall level."],
}

VIEWS = ["the AI policy, RACI and open exceptions for {ai}", "the AI inventory and any unregistered AI found in {sys}",
         "the risk tier of {ai} and what would move it", "the impact assessment status and open conditions for {ai}",
         "the audit mandate, independence statement and engagement letter for {ai}", "the validated tier, applicable controls and external obligations for {ai}",
         "the sampling plan, test plan and evidence request status for {ai}", "the fieldwork results and technical test outcomes for {ai}",
         "the findings, severity ratings and root causes for {ai}", "the assurance opinion, CAP status and maturity level for {ai}"]

# verb phrases for stream-role requirements on odd stages: "Let the <role> <STAGE_ACTION> for <ai>, <focus>."
STAGE_ACTION = ["keep the policy and RACI current", "keep the AI inventory complete", "re-score the risk tier", "complete the impact assessment",
                "confirm independence and mandate", "validate scope and applicable controls", "agree the test plan and evidence list",
                "carry out interviews, demonstrations and technical tests", "rate findings and trace root causes", "track corrective actions to verified closure"]

ROLES = [
 ("Chief Audit Executive", "Enterprise Architect", ["with a mandate that is independent of the teams audited", "and a plan that covers every Tier 3 and Tier 4 system each year", "and an opinion the board can rely on"]),
 ("Lead AI Auditor", "AI Architect", ["against written criteria that a second auditor can repeat", "with evidence kept for each conclusion", "and a clear line between design and operating effectiveness"]),
 ("Audit Manager", "Business Architect", ["with a plan, a budget and dates agreed with the owner", "with sampling that fits the tier", "with every working paper reviewed"]),
 ("Technical AI Tester", "AI Architect", ["using documented test cases and a safe test environment", "with fairness, robustness and security tests recorded", "and results that others can re-run"]),
 ("AI Risk Manager", "Domain Architect", ["with the eight factors scored the same way every time", "with reassessment on every material change", "and tier changes explained"]),
 ("AI System Owner", "Application Architect", ["with the inventory entry kept current", "with controls run as designed", "and corrective actions finished on time"]),
 ("Data Protection Officer", "Data Architect", ["with the lawful basis and purpose recorded", "with data minimisation checked", "and people's rights requests handled"]),
 ("Security Operations Lead", "Security Architect", ["with logs kept for 180 days", "with vulnerability and penetration testing in date", "and incidents reported within the agreed time"]),
 ("Internal Controls Specialist", "Domain Architect", ["with controls mapped to the audit criteria", "with test evidence in one register", "and gaps raised early"]),
 ("Employee and Stakeholder Representative", "Business Architect", ["with the affected people heard before decisions are final", "with consultation recorded", "and concerns traced to actions"]),
 ("Legal and Compliance Counsel", "Domain Architect", ["with external obligations mapped to controls", "with privilege and confidentiality respected", "and regulator contact owned"]),
 ("Remediation Coordinator", "Integration Architect", ["with each corrective action owned and dated", "with overdue actions escalated", "and closure verified by someone else"]),
]
AI_ROLES = [
 ("AI Evidence-Collection Agent Owner", "AI Architect", ["with the agent limited to named systems", "with every item it collects logged", "and a human accepting the evidence"]),
 ("AI Risk-Tiering Assistant Reviewer", "AI Architect", ["with the factor scores shown beside each suggestion", "with every suggested tier challenged by a person", "and the final tier signed by the risk owner"]),
 ("AI Test-Execution Agent Steward", "AI Architect", ["with tests limited to approved targets", "with results stored unaltered", "and failures sent to a person"]),
 ("AI Sampling and Planning Assistant Owner", "AI Architect", ["with the method and seed recorded", "with the sample reproducible", "and the plan approved by the audit manager"]),
 ("AI Finding-Drafting Assistant Reviewer", "AI Architect", ["with every draft finding checked against evidence", "with severity set by a person", "and no unsupported claim in the report"]),
 ("AI Audit Governance and Independence Lead", "AI Architect", ["with each AI tool in the audit itself on the inventory", "with limits on what audit agents may do", "and a named human accountable for every opinion"]),
]

# (name, autonomy, stage index, owner role, does, never, guardrail)
USECASES = [
 ("Policy and RACI gap checker", "Monitor", 0, "Internal Controls Specialist", "Compares the AI policy and RACI with the audit criteria and lists missing owners or approvals.", "Never edits the policy or approves an exception.", "Reads only the policy documents supplied."),
 ("Unregistered AI finder", "Recommend", 1, "AI System Owner", "Compares system configuration lists with the AI inventory and proposes entries that look missing.", "Never adds an entry or switches a feature off.", "A named owner confirms each proposed entry."),
 ("Inventory completeness monitor", "Monitor", 1, "AI Risk Manager", "Checks every inventory entry for owner, purpose, data, model source and affected people, and lists gaps.", "Never fills a gap by guessing.", "Gaps go to the entry owner."),
 ("Risk-tier score assistant", "Recommend", 2, "AI Risk-Tiering Assistant Reviewer", "Proposes F1 to F8 scores with the evidence for each and shows the total and tier.", "Never sets the final tier.", "The risk owner signs the tier; the working is kept."),
 ("Reassessment trigger watcher", "Monitor", 2, "AI Risk Manager", "Watches for material changes and annual dates and reminds the risk owner that a re-score is due.", "Never re-scores a system alone.", "Triggers come from the change log supplied."),
 ("AIIA completeness checker", "Draft", 3, "Data Protection Officer", "Checks a draft impact assessment for missing harms, owners and stop conditions.", "Never approves a deployment.", "The accountable executive decides."),
 ("Evidence request drafter", "Draft", 6, "Audit Manager", "Drafts the evidence request list from the test plan, with owners and due dates.", "Never sends a request without the audit manager.", "Lists only items in the approved scope."),
 ("Sampling plan builder", "Recommend", 6, "AI Sampling and Planning Assistant Owner", "Proposes a sample size and method for the tier and records the seed so the sample can be repeated.", "Never changes a sample after results are seen.", "The audit manager approves the plan."),
 ("Evidence collector", "Act with approval", 7, "AI Evidence-Collection Agent Owner", "Collects approved logs, configurations and records from named systems into the evidence register.", "Never changes a source record or reaches outside the named systems.", "Every collection is logged and accepted by a person."),
 ("Technical test runner", "Act with approval", 7, "AI Test-Execution Agent Steward", "Runs approved fairness, robustness, prompt-injection and data-leak tests in a safe environment and stores results unaltered.", "Never tests production without written approval.", "Failures go to the technical tester."),
 ("Finding and root-cause drafter", "Draft", 8, "AI Finding-Drafting Assistant Reviewer", "Drafts findings from evidence, proposes a severity and a root cause, and flags claims with no evidence.", "Never rates severity as final or issues a report.", "The lead auditor reviews every draft."),
 ("CAP tracker", "Monitor", 9, "Remediation Coordinator", "Tracks corrective actions against the 30-day, 60-day and 3-month limits and lists overdue ones.", "Never closes an action.", "Closure needs verified root-cause evidence from a person."),
]
PROMPT_KINDS = [("Explain", "Explain in plain words what this use case does for {pop}, and list what it must never do."),
                ("Draft", "Using only the approved inputs below, draft the output for {ai}. Mark anything you are unsure of and anything with no evidence."),
                ("Check", "Check the draft below against {rule} and the audit criteria. List each problem with the line it affects."),
                ("Explain a result", "Explain this result in two short paragraphs for a business reader. Say what was tested, what was not, and how sure we are."),
                ("Escalate", "List the cases in the data below that need a human decision, with the reason for each. Do not decide them.")]

UTILITY = [("evidence-register-entry", "Turn an item of audit evidence into a register entry with source, date, owner and what it proves."),
           ("severity-rating-check", "Check a proposed finding rating against the Critical, High, Moderate and Low criteria and say what evidence would change it."),
           ("label-scenario-vs-measured", "Label every figure in an audit summary as scenario, measured or unsure."),
           ("cap-due-date-calculator", "Work out the due date of a corrective action from its severity: Critical immediate, High escalated, Moderate 30-day plan and 60-day fix, Low 3 months.")]

SOURCES = [("The whole audit process on one page (owner-supplied map, sections 4 to 13), 2026-12-18", "#"),
           ("SAP Business AI (SAP product page)", "https://www.sap.com/products/artificial-intelligence.html"),
           ("SAP Help Portal (product documentation)", "https://help.sap.com/")]

# Eleven GICS sectors. Energy is the pilot; add the rest by adding an entry (same keys) and run the builder with --only.
SECTORS = {
 "01-ENE-energy": dict(
    code="OVA", short="OmniVerse", sector="Energy", lime="sec_energy", folder_sector="energy", prefix="omniverse",
    company_key="OVE",
    ai=["the CV screening assistant for offshore and control-room roles", "the credential-matching model for safety-critical hires",
        "the interview scheduling assistant", "the HR policy chatbot built on Joule", "the attrition and workforce-demand forecast",
        "the safety-certification learning recommender"],
    pops=["offshore and refinery job applicants", "control-room and maintenance employees", "contract workers on projects", "employees in 42 countries"],
    events=["a new screening vendor going live for 200 project hires", "a model update to the matching score", "a works-council request about automated shortlisting"],
    rule="data-protection and works-council rules, safety-critical role fairness, and critical-infrastructure security duties",
    sys="SAP SuccessFactors, the applicant system, and the HR policy chatbot",
    scope="Workforce planning, recruiting, onboarding, learning and HR service AI across upstream, refining, retail, power and renewables.",
    tension="Nina Kohli wants the screening assistant extended to 200 project hires; Dr. Leila Haddad will not agree until the AI inventory is complete, the tier is scored and an independent audit has reported.",
    quote_l="Energy · AI audit of HR",
    quotes=["Safe energy needs trusted decisions about people, and trust needs evidence.",
            "An AI that picks who keeps the plant safe must itself be audited.",
            "Count every AI first; you cannot audit what you cannot see.",
            "Remote sites need fair decisions made on time and explained afterwards.",
            "A human who can say no is the best control an AI has.",
            "Reliable power rests on reliably fair people decisions.",
            "Audit the design and then the daily practice; both can fail."],
    soft=["I protect people with clear, honest checks.", "I see every AI decision explained and open to challenge.",
          "I am grateful for those who ask hard questions of the machines we trust.", "Today I will make one AI decision easier to explain."],
    hr_dir="01-HR02-ENE-energy"),
}


# ---------------------------------------------------------------------------------------------
# Per-domain wording. Everything here is Illustrative (not in the owner-supplied map).
# ---------------------------------------------------------------------------------------------
DOMAIN_INFO = {
 "HR":   dict(noun="HR", hub="HR Hub", nav="HR navigation", lime="hr", suite="the HR suite", unit="shortlist", units="shortlists",
              quiet="quietly ranks applicants", plan="the hiring plan", same="the HR series", decisions="people decisions", has_hub=True),
 "CX":   dict(noun="customer experience", hub="CX Hub", nav="Customer experience navigation", lime="cx", suite="the customer experience suite", unit="reply", units="replies",
              quiet="quietly decides which customers see which offers", plan="the winter-peak contact centre plan", same="the other series of this case", decisions="customer decisions", has_hub=True),
 "FI":   dict(noun="finance", hub="Finance Hub", nav="Finance navigation", lime="finance", suite="the finance suite", unit="posting", units="postings",
              quiet="quietly proposes postings that go through without review", plan="the quarter-end close timetable", same="the other series of this case", decisions="money decisions", has_hub=False),
 "PROC": dict(noun="procurement", hub="Procurement Hub", nav="Procurement navigation", lime="procurement", suite="the procurement suite", unit="award", units="awards",
              quiet="quietly drops suppliers from the shortlist", plan="the next tender wave", same="the other series of this case", decisions="buying decisions", has_hub=False),
 "SCM":  dict(noun="supply chain", hub="Supply Chain Hub", nav="Supply chain navigation", lime="supplychain", suite="the supply chain suite", unit="plan", units="plans",
              quiet="quietly changes safety stock and release dates", plan="the winter supply plan", same="the other series of this case", decisions="supply decisions", has_hub=False),
 "BTM":  dict(noun="business transformation", hub="Transformation Hub", nav="Business transformation navigation", lime="bizx", suite="the transformation toolset", unit="ranking", units="rankings",
              quiet="quietly decides which programmes get funded", plan="the annual funding round", same="the other series of this case", decisions="change decisions", has_hub=False),
 "LIT":  dict(noun="leadership and identity", hub="Leadership Hub", nav="Leadership and identity navigation", lime="leadership", suite="the leadership and identity toolset", unit="rating", units="ratings",
              quiet="quietly scores the potential of people who never see the score", plan="the leadership programme rollout", same="the other series of this case", decisions="leadership and development decisions", has_hub=False),
}

_GEN_Q = ["Count every AI first; you cannot audit what you cannot see.", "A human who can say no is the best control an AI has.", "Audit the design and then the daily practice; both can fail."]
_GEN_SOFT = ["I protect people with clear, honest checks.", "I see every AI decision explained and open to challenge.",
             "I am grateful for those who ask hard questions of the machines we trust.", "Today I will make one AI decision easier to explain."]
_TENSION = "{lead} wants {ai0} {ask}; Dr. Leila Haddad will not agree until the AI inventory is complete, the tier is scored and an independent audit has reported."

ENERGY_BY_DOMAIN = {
 "CX": dict(
    ai=["the customer service reply assistant for the contact centre", "the outage communication generator", "the next-best-offer model for retail loyalty",
        "the customer 360 identity-matching model", "the churn and sentiment predictor for power customers", "the billing-query chatbot built on Joule"],
    pops=["retail fuel and convenience customers", "household and business power customers", "customers affected by outages", "industrial customers on contract pricing"],
    events=["a new generative reply assistant going live for the contact centre", "a model update to the next-best-offer score", "a regulator query about automated outage messages"],
    rule="consumer-protection and data-privacy rules, vulnerable-customer duties, and regulated outage-communication duties",
    sys="the customer experience suite, the customer data platform, and the billing-query chatbot",
    scope="Retail experience, digital customer service, outage communication, loyalty and customer 360 AI across retail, power and industrial accounts.",
    tension=_TENSION.format(lead="Grace Okafor", ai0="the reply assistant live for the contact centre before the winter peak", ask="").replace("  ", " ").replace(" ;", ";"),
    quote_l="Energy · AI audit of customer experience",
    quotes=["Customers trust an energy company most when the lights go out, so every automated message must be right.", "An AI that speaks for the company must be audited like an employee who does.",
            "Offers made by a model must be fair to every customer who never sees the score.", "Outage messages need speed and truth, and an audit shows which one slipped."] + _GEN_Q, soft=_GEN_SOFT),
 "FI": dict(
    ai=["the journal and posting suggestion assistant", "the cash application matching model", "the cash-flow and forecast model",
        "the journal-entry anomaly detector", "the close-checklist assistant built on Joule", "the credit-limit recommendation model"],
    pops=["suppliers and customers whose payments are matched", "finance and shared-service staff", "business units whose forecasts feed the plan", "investors and regulators who rely on reported numbers"],
    events=["a new journal suggestion model going live for the quarter-end close", "a model update to the cash application matching rules", "an external auditor request about AI-assisted postings"],
    rule="financial-reporting and internal-control rules, segregation of duties, audit-trail retention, and critical-infrastructure security duties",
    sys="SAP S/4HANA Finance, the close and cash applications, and the finance assistant",
    scope="Financial close, payables and receivables, cash and treasury, planning and forecasting AI across upstream, refining, retail, power and renewables.",
    tension=_TENSION.format(lead="Michael Reed", ai0="the journal suggestion assistant live for the quarter-end close", ask="").replace("  ", " ").replace(" ;", ";"),
    quote_l="Energy · AI audit of finance",
    quotes=["Reported numbers are a promise to investors, and an AI that touches them must be able to prove its work.", "A posting nobody reviewed is a control that quietly stopped working.",
            "Segregation of duties applies to machines too.", "The close is a deadline; the audit trail is the proof."] + _GEN_Q, soft=_GEN_SOFT),
 "PROC": dict(
    ai=["the supplier risk scoring model", "the sourcing recommendation assistant", "the contract clause extraction and risk model",
        "the spend classification model", "the purchase-requisition assistant built on Joule", "the reorder suggestion model for critical spares"],
    pops=["suppliers and contractors bidding for work", "buyers and category managers", "contractors working on remote sites", "business units that depend on critical spares"],
    events=["a new supplier scoring model going live for a drilling services tender", "a model update to the spend classification rules", "a supplier challenge to an automated award recommendation"],
    rule="public-procurement and anti-corruption rules, supplier fairness, sanctions screening, and critical-infrastructure security duties",
    sys="SAP Ariba, SAP S/4HANA procurement, and the sourcing assistant",
    scope="Strategic sourcing, supplier management, contract and purchasing AI for drilling services, spares, chemicals and construction.",
    tension=_TENSION.format(lead="Wei Zhang", ai0="the supplier scoring model to drive award recommendations for the next tender wave", ask="").replace("  ", " ").replace(" ;", ";"),
    quote_l="Energy · AI audit of procurement",
    quotes=["A supplier ranked out by a model deserves an answer a person can give.", "Fair tenders need evidence, and AI-assisted tenders need more of it.",
            "Spend that nobody can explain is spend nobody can defend.", "Critical spares are bought on trust; audit the model behind the trust."] + _GEN_Q, soft=_GEN_SOFT),
 "SCM": dict(
    ai=["the demand forecast for fuels and chemicals", "the feedstock supply plan optimiser", "the safety-stock recommendation model",
        "the route and carrier selection assistant", "the supply disruption early-warning model", "the planner assistant built on Joule"],
    pops=["planners and schedulers", "terminal, pipeline and fleet operators", "retail sites that depend on fuel deliveries", "customers who depend on on-time supply"],
    events=["a new demand forecast model going live for the winter plan", "a model update to the safety-stock rules", "a disruption where the model's advice differed from the planner's"],
    rule="energy-supply continuity and safety rules, trade and sanctions controls, and critical-infrastructure security duties",
    sys="the supply chain planning and execution solutions, and the planner assistant",
    scope="Demand and supply planning, inventory, logistics and disruption response AI across fuels, chemicals, power and renewables.",
    tension=_TENSION.format(lead="Farah Al-Hassan", ai0="the supply plan optimiser to release feedstock orders automatically for the winter plan", ask="").replace("  ", " ").replace(" ;", ";"),
    quote_l="Energy · AI audit of supply chain",
    quotes=["A forecast that is wrong in winter is a cold home, so the model behind it needs an audit.", "A planner who can override the optimiser is part of the control, not a delay.",
            "Disruptions test the AI when nobody has time to explain it afterwards.", "Supply continuity rests on plans people can question."] + _GEN_Q, soft=_GEN_SOFT),
 "BTM": dict(
    ai=["the process mining and bottleneck recommendation model", "the architecture landscape analysis assistant", "the transformation risk and benefit prediction model",
        "the change impact assessment assistant", "the portfolio prioritisation model", "the programme status assistant built on Joule"],
    pops=["programme and transformation teams", "process owners and employees affected by change", "business leaders who fund the portfolio", "workers and customers on the processes being changed"],
    events=["a new portfolio prioritisation model going live for the annual funding round", "a model update to the process mining recommendations", "a sponsor's challenge to an automated risk score"],
    rule="change-governance and works-council consultation duties, financial-control rules, and critical-infrastructure security duties",
    sys="SAP Signavio, SAP LeanIX, SAP Cloud ALM, and the programme assistant",
    scope="Process and architecture analysis, portfolio prioritisation, change impact and programme assurance AI across the energy group.",
    tension=_TENSION.format(lead="Hannah Fischer", ai0="the portfolio prioritisation model to rank the annual funding round", ask="").replace("  ", " ").replace(" ;", ";"),
    quote_l="Energy · AI audit of business transformation",
    quotes=["A model that ranks the programmes decides what the enterprise becomes, so it must be audited.", "Change that cannot be explained cannot be owned.",
            "Funding follows the score, so the score needs a second pair of eyes.", "Transformation is a promise; the audit shows whether it is kept."] + _GEN_Q, soft=_GEN_SOFT),
 "LIT": dict(
    ai=["the AI leadership coach for managers", "the learning pathway recommender", "the leadership potential and succession scoring model",
        "the 360-feedback summary assistant", "the wellbeing nudge assistant", "the mentor-matching model"],
    pops=["managers and aspiring leaders", "employees whose potential is scored", "control-room and field staff reached by nudges", "employees in 42 countries"],
    events=["a new leadership coach going live for 3,000 managers", "a model update to the potential score", "a works-council question about automated succession ratings"],
    rule="data-protection and works-council rules, fairness in talent decisions, and the dignity and consent of people whose identity data is used",
    sys="the learning and succession tools, identity and access services, and the leadership coach",
    scope="Leadership development, coaching, succession, mentoring and wellbeing AI, and the identity data that feeds them, across the energy group.",
    tension=_TENSION.format(lead="Nina Kohli", ai0="the leadership coach live for 3,000 managers", ask="").replace("  ", " ").replace(" ;", ";"),
    quote_l="Energy · AI audit of leadership and identity",
    quotes=["A score about a person's potential must never be a secret from that person.", "Coaching by machine still needs a human accountable for the advice.",
            "Identity data is trust lent to the enterprise, so it must be accounted for.", "Leaders are made by honest feedback, and honest feedback can be audited."] + _GEN_Q, soft=_GEN_SOFT),
}


def sector_for(key, dom):
    """Sector record for a domain: the shared sector facts plus the domain's own wording."""
    base = dict(SECTORS[key])
    if dom != "HR":
        base.update(ENERGY_BY_DOMAIN[dom])
    return base
