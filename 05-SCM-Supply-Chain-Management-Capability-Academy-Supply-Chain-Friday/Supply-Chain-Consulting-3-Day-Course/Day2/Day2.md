# Day 2: Skills, Concepts 1-3, Acceleration
*Supply Chain Consulting: Deliver SAP Supply Chain from Discover to Hypercare: Six moves. One go-live. Trucks still leave on time.*

## Outline

| Video | Title | Duration | Purpose | CTA |
|---|---|---|---|---|
| D2V1 | Skills | 10-12 min | Top 10 skills to reach the goal | Share your notes below; next video. |
| D2V2 | Concept 1: Discover and Prepare: Start Right | 12-15 min | Scope, solution vision, plan and roles before Explore | Share your notes below; next video. |
| D2V3 | Concept 2: Explore: Fit-to-Standard and the Fit-Gap Backlog | 12-15 min | Run Fit-to-Standard workshops and build the backlog | Share your notes below; next video. |
| D2V4 | Concept 3: Realize: Configure in Sprints, Record Every Decision | 12-15 min | Build iteratively and keep the configuration workbook current | Share your notes below; next video. |
| D2V5 | Acceleration | 10-12 min | Principles to make progress faster; Trustpilot; Day 3 teaser | Leave a 5.0-star review on Trustpilot. |

## Coach scripts

### D2V1: Skills
*Duration: 10-12 min · Purpose: Top 10 skills to reach the goal*

**Beats**

- Welcome / congratulate
- Take notes / share toward the end
- Top 10 skills to achieve the goal
- CTA: share your notes (next video)

**Coach's script**

**Hook:** Ten skills. That's what separates a consultant clients ask for by name from one they tolerate.

Welcome to Day 2, and congratulations on finishing Day 1! [pause]

**Take notes.** Keep a page open as we go, and share your notes towards the end. [pause]

Your Goal Card needs skills. Here are the top ten. [show slide]

1. **Requirements discovery**: Ask, listen and separate what the client needs from what they're used to.

2. **Fit-to-Standard facilitation**: Show the standard process first and capture only real gaps.

3. **Supply chain configuration**: MRP, production, warehouse, transport, quality and planning settings in S/4HANA and IBP.

4. **Master data discipline**: Keep materials, BOMs, routings, locations, bins and partners clean and owned.

5. **Data migration**: Load master data, stock and open orders with the Migration Cockpit, then reconcile.

6. **Integration basics**: Know how S/4HANA talks to IBP, EWM, TM, Digital Manufacturing and suppliers.

7. **Test design and defect triage**: Write end-to-end test scripts people can follow and sort defects fast.

8. **Delivery documentation**: Keep the configuration workbook and decision log current every day.

9. **Client communication**: Status reports, RAID logs and change requests with no surprises.

10. **Cutover and hypercare discipline**: Plan stock counts and go-live hour by hour, then hand over a stable system.

Now open the Skills Scorecard below and rate yourself one to five on each. Circle your lowest two. The six concepts will build them.

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 1.

**On-screen / slide cues:** Top 10 skills slide; Skills Scorecard
**Closing CTA:** Share your notes below; next video.

---

### D2V2: Concept 1: Discover and Prepare: Start Right
*Duration: 12-15 min · Purpose: Scope, solution vision, plan and roles before Explore*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below (next video)

**Coach's script**

**Hook:** Most projects are won or lost before the first workshop.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Discover and Prepare: Start Right**. It covers SAP Activate's Discover and Prepare phases, and it applies to any of the 12 Supply Chain streams. [show slide: concept map]

**1. What is the concept?**

Discover and Prepare is the work before design starts: agreeing scope, writing a one-page solution vision, and setting up the plan, team, governance and systems. In supply chain that means naming the plants, warehouses and planning areas in scope and agreeing which SAP Best Practices content you start from.

**2. Why is it important?**

Unclear scope is the biggest source of change requests, overruns and arguments. When everyone agrees in writing which sites, products and processes are in and out, every later decision has a reference point. When they don't, every workshop reopens the scope.

Here's a pattern you'll meet often. The statement of work says "Extended Warehouse Management for the central distribution centre", but the client also expects transport planning and two regional warehouses. Nobody wrote a scope document, and Explore turns into weeks of renegotiation. A two-page scope with an explicit site list would have settled it in one meeting. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- Fewer change requests because scope is written and signed

- A shared vision the client can repeat in one sentence

- Clear roles, so decisions don't stall

- A plan with quality gates and go-live windows the client trusts

**In your stream and sector.** Scope differs by stream and sector. A Smart Manufacturing (SCM04) scope must list plants and production types: discrete, process or repetitive. A Logistics and Transportation (SCM05) scope must name shipping points, modes and carriers. In Consumer Discretionary, mark the peak season on day one; nobody goes live in it.

**Your template.** Open the Scope and Solution Vision Canvas below. Fill in every row with your client lead, then get it signed before the first workshop.

**Take notes.** Write down the one scope question you'll ask on your next project that you didn't ask on the last one. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 2, Explore: Fit-to-Standard and the Fit-Gap Backlog.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Scope and Solution Vision Canvas
**Closing CTA:** Share your notes below; next video.

---

### D2V3: Concept 2: Explore: Fit-to-Standard and the Fit-Gap Backlog
*Duration: 12-15 min · Purpose: Run Fit-to-Standard workshops and build the backlog*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below (next video)

**Coach's script**

**Hook:** Show the standard first. Ask for exceptions second.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Explore: Fit-to-Standard and the Fit-Gap Backlog**. It's SAP Activate's Explore phase, and it's the move clients remember most. [show slide: concept map]

**1. What is the concept?**

In Explore you run Fit-to-Standard workshops: you demonstrate the standard SAP process, walk the client's scenarios through it, and record only the real gaps. The output is a fit-gap backlog: each requirement marked as fit, configuration, gap or out of scope, with a decision and an owner.

**2. Why is it important?**

If you start by asking "how do you do it today?", you'll rebuild the old spreadsheets in the new system. Showing the standard first keeps the client on the upgrade path, reduces custom work and makes every gap a conscious, recorded decision.

Here's a pattern you'll meet often. A warehouse team asks for a custom picking sequence for every aisle because that's how the paper pick lists were printed. The consultant shows how standard Extended Warehouse Management sorts bins and builds warehouse orders, and the team settles on standard sorting with one configured rule. That's a recorded decision, not a custom build. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- Less custom work and an easier upgrade path

- Requirements the client has seen working, not just described

- Every gap is a recorded decision with an owner

- A backlog that drives sprints, tests and training

**In your stream and sector.** Workshop content changes by stream: Demand Planning centres on planning levels, key figures and forecast models in SAP Integrated Business Planning; Manufacturing on BOMs and routings; Inventory on putaway and picking; Transportation on freight units and carriers. Health Care brings batch traceability; Consumer Staples brings shelf life and first-expiry-first-out picking.

**Your template.** Open the Fit-Gap Backlog below. Log each requirement live in the workshop, and read the decisions back before you close.

**Take notes.** Write down one requirement from your work that you'd now challenge with the standard process. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Concept 3, Realize: Configure in Sprints, Record Every Decision.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Fit-Gap Backlog
**Closing CTA:** Share your notes below; next video.

---

### D2V4: Concept 3: Realize: Configure in Sprints, Record Every Decision
*Duration: 12-15 min · Purpose: Build iteratively and keep the configuration workbook current*

**Beats**

- Did you share your notes in the previous video?
- What is the concept?
- Why is it important?
- Benefits of implementing it the right way
- CTA: share your notes below

**Coach's script**

**Hook:** If it isn't in the workbook, it didn't happen.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Today's concept is **Realize: Configure in Sprints, Record Every Decision**. It's the build half of SAP Activate's Realize phase. [show slide: concept map]

**1. What is the concept?**

In Realize you build the solution in short sprints: organisational structure, material master and MRP settings, warehouse structure, planning areas and the stream's own settings. After each sprint you demo it with the client's own materials. Every setting and every design decision goes into the configuration workbook and the key design decisions log.

**2. Why is it important?**

Configuration without documentation can't be tested, supported or upgraded. Sprint demos catch misunderstandings while they're cheap to fix. Most hypercare tickets trace back to a setting nobody can explain.

Here's a pattern you'll meet often. Months after go-live a planner notices that one material group always gets very large replenishment orders. The cause is a lot-sizing setting nobody can explain. A one-line decision log entry, "Fixed lot size agreed for supplier minimum order quantities, approved by the supply chain lead", would have saved a week of investigation. [pause]

**3. Benefits of implementing it the right way**

When you get this right, here's what changes:

- Fewer misunderstandings because the client sees progress every sprint

- A workbook support can actually use

- Faster testing because expected results are written down

- Smoother upgrades and audits

**In your stream and sector.** Each stream has its own heavy area: planning areas and key figures in Integrated Business Planning, production versions in Manufacturing, storage types and process-oriented storage control in Extended Warehouse Management, freight unit building rules in Transportation Management, inspection types in Quality Management. In Health Care, record the regulatory basis for each setting.

**Your template.** Open the Configuration Workbook and Decision Log below. Add a row for every setting you change and every decision you make, on the same day.

**Take notes.** Write down the last setting you changed and whether anyone could explain it in six months. [pause]

**CTA.** Share your notes below: three lines on what you learned, what surprised you and what you'll do first. Next video: Acceleration.

**On-screen / slide cues:** Concept map; What / Why / Benefits slide; Configuration Workbook and Decision Log
**Closing CTA:** Share your notes below; next video.

---

### D2V5: Acceleration
*Duration: 10-12 min · Purpose: Principles to make progress faster; Trustpilot; Day 3 teaser*

**Beats**

- Did you share your notes in the previous video?
- In-depth concept: principles to make progress faster
- CTA: ask for a 5.0-star review on Trustpilot
- What will be covered in Day 3; congratulate learners

**Coach's script**

**Hook:** The consultants who grow fastest aren't the smartest. They follow six habits.

Did you share your notes in the previous video? [pause] If you haven't, pause here, drop three lines in the comments, then come back. Sharing is how learning becomes yours.

Three concepts down. Here's how to move faster. [show slide]

1. **Standard first**: Show the system before you take requirements.

2. **Same-day notes**: Write every decision into the log the day it's made.

3. **Small sprints**: Configure a little, demo it, adjust.

4. **Real data early**: Test with the client's materials, bins and orders, not invented samples.

5. **No surprises**: Tell the client about risks before they find them.

6. **Own your templates**: Reuse and improve your own toolkit on every project.

**What it is.** Acceleration is the set of habits that make delivery faster without cutting corners.

**Why it matters.** Projects don't slow down because people are lazy. They slow down because of rework, waiting and surprises. These habits remove all three.

**Benefits of doing it right.** You finish sooner, with less rework and a client who trusts your estimates.

**Trustpilot.** If this course is helping you, please leave us a 5.0-star review on Trustpilot. It helps other professionals find us. [Trustpilot review link: add]

**Day 3 teaser.** Tomorrow we cover the moves where supply chain projects actually go wrong: stock and open-order migration, testing and go-live. Honestly, you may not want to see how many warehouse go-lives stumble on a missed cutover step. If you're brave, come back.

Congratulations on finishing Day 2!

**On-screen / slide cues:** Six acceleration principles; Trustpilot link
**Closing CTA:** Leave a 5.0-star review on Trustpilot.

---

## Artifacts

- [Top 10 Skills Scorecard](Artifacts/Top_10_Skills_Scorecard.md)
- [Scope and Solution Vision Canvas](Artifacts/Scope_and_Solution_Vision_Canvas.md)
- [Fit-Gap Backlog](Artifacts/Fit_Gap_Backlog.md)
- [Configuration Workbook and Decision Log](Artifacts/Configuration_Workbook_and_Decision_Log.md)
- [Acceleration Plan](Artifacts/Acceleration_Plan.md)

## Quiz

See [Day2_Quiz.md](Day2_Quiz.md) (8 questions).
