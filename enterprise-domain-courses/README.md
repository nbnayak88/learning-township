# Enterprise Domain Courses: 7 domains x 2 flavours

Fourteen 3-day courses in the ILH Course Creation Challenge format (3 days x 5 videos, then 3 bonuses x 3 videos, 24 videos per course). Every enterprise domain gets two versions:

- **Consulting:** deliver. Run a client engagement end to end. For the SAP domains the six concepts follow SAP Activate: Discover and Prepare, Explore, Realize (configure), Realize (integrate and migrate), Test, Deploy and Run.
- **Architect:** design. Map the domain's 12 streams as six design areas, seen through four views (capability, data, integration, decisions), with the 11 GICS sectors as lenses.

Each course has the full ILH pack for every day and bonus: mind map (.svg, .png, .md), .md, Word, the coach PowerPoint (planning view with speaker notes), the student PowerPoint (`<Unit>_Student.pptx`, what learners see, with a mm:ss time stamp on every segment) and its timings file (`<Unit>_Student.md`), Excel tracker, quiz, social media teaser, artifacts and a coach's script for every video, plus a course trailer and course-level files.

Student time stamps are suggestions: each video's target length is the middle of its planned range (for example 12-15 min becomes 13:30), shared across segments by how much is on each slide.

## The 14 courses

| # | Domain | Consulting | Architect | Status |
|---|---|---|---|---|
| 01 | HR (Workforce Monday) | [HR Consulting](../01-HR-Human-Capital-Capability-Academy-Workforce-Monday/HR-Consulting-3-Day-Course/) | [HR Architect](../01-HR-Human-Capital-Capability-Academy-Workforce-Monday/HR-Architect-3-Day-Course/) | Built |
| 02 | CX / CRM (Revenue Tuesday)| [CX Consulting](../02-CRM-Customer-Experience-Capability-Academy-Revenue-Tuesday/CX-Consulting-3-Day-Course/) | [CX Architect](../02-CRM-Customer-Experience-Capability-Academy-Revenue-Tuesday/CX-Architect-3-Day-Course/) | Built |
| 03 | Finance (Finance Wednesday)| [Finance Consulting](../03-FI-Finance-Capability-Academy-Finance-Wednesday/Finance-Consulting-3-Day-Course/) | [Finance Architect](../03-FI-Finance-Capability-Academy-Finance-Wednesday/Finance-Architect-3-Day-Course/) | Built |
| 04 | Procurement (Procurement Thursday)| [Procurement Consulting](../04-PROC-Procurement-Capability-Academy-Procurement-Thursday/Procurement-Consulting-3-Day-Course/) | [Procurement Architect](../04-PROC-Procurement-Capability-Academy-Procurement-Thursday/Procurement-Architect-3-Day-Course/) | Built |
| 05 | Supply Chain (Supply Chain Friday)| [Supply Chain Consulting](../05-SCM-Supply-Chain-Management-Capability-Academy-Supply-Chain-Friday/Supply-Chain-Consulting-3-Day-Course/) | [Supply Chain Architect](../05-SCM-Supply-Chain-Management-Capability-Academy-Supply-Chain-Friday/Supply-Chain-Architect-3-Day-Course/) | Built |
| 06 | Business Transformation (Transformation Saturday)| [Transformation Consulting](../06-BTM-Business-Transformation-Capability-Academy-Transformation-Saturday/Transformation-Consulting-3-Day-Course/) | [Transformation Architect](../06-BTM-Business-Transformation-Capability-Academy-Transformation-Saturday/Transformation-Architect-3-Day-Course/) | Built |
| 07 | Leadership and Identity (Source Sunday)| [Leadership Consulting](../07-LIT-Leadership-and-Identity-Transformation-Capability-Academy-Source-Sunday/Leadership-Consulting-3-Day-Course/) | [Leadership Architect](../07-LIT-Leadership-and-Identity-Transformation-Capability-Academy-Source-Sunday/Leadership-Architect-3-Day-Course/) | Built |

**Leadership Consulting** is framed as coaching and advising leaders: a leadership engagement taken from contracting to lasting change (Contract, Assess, Design, Deliver, Measure, Sustain). **Leadership Architect** designs a leadership identity across the 12 LIT streams.

HR Architect is the tightened successor of `HR-Human-Capital-Transformation-132-3-Day-Course`, which is left in place unchanged.

## View every format online

Every course is viewable in one website, with each format shown in the page: mind maps, coach scripts, slides (the PPT), the Word document, the Excel tracker, quizzes, social teasers, artifacts and the Markdown source, plus links to download the original files.

- GitHub Pages: https://nbnayak88.github.io/learning-township/enterprise-domain-courses/site/
- The same site is also published privately on claude.ai.

## How to build or rebuild a course

```
cd enterprise-domain-courses/tools
python3 build_course.py hr_consulting ../../01-HR-Human-Capital-Capability-Academy-Workforce-Monday/HR-Consulting-3-Day-Course
```

- `tools/ilh.py` holds the ILH skeleton: video order, openers, CTAs, teasers and the compliance check. It's the same for every course.
- `specs/<domain>_<flavour>.py` holds only the topic content: model, story, top 10 skills, six concepts, stages, three bonuses, quizzes, teasers and trailer.
- `tools/build_course.py` renders every format and writes a README with the ILH compliance check.

Edit the spec and rebuild; don't hand-edit generated files. `tools/build_all.sh` rebuilds every course, then `python3 tools/build_site.py` rebuilds the website (`site/` for GitHub Pages, `claude/` for the claude.ai copy). Needs python-docx, python-pptx, openpyxl and LibreOffice (for the mind map PNGs).
