# Enterprise Domain Courses: 7 domains x 2 flavours

Fourteen 3-day courses in the ILH Course Creation Challenge format (3 days x 5 videos, then 3 bonuses x 3 videos, 24 videos per course). Every enterprise domain gets two versions:

- **Consulting:** deliver. Run a client engagement end to end. For the SAP domains the six concepts follow SAP Activate: Discover and Prepare, Explore, Realize (configure), Realize (integrate and migrate), Test, Deploy and Run.
- **Architect:** design. Map the domain's 12 streams as six design areas, seen through four views (capability, data, integration, decisions), with the 11 GICS sectors as lenses.

Each course has the full ILH pack for every day and bonus: mind map (.svg, .png, .md), .md, Word, PowerPoint, Excel tracker, quiz, social media teaser, artifacts and a coach's script for every video, plus a course trailer and course-level files.

## The 14 courses

| # | Domain | Consulting | Architect | Status |
|---|---|---|---|---|
| 01 | HR (Workforce Monday) | [HR Consulting](../01-HR-Human-Capital-Capability-Academy-Workforce-Monday/HR-Consulting-3-Day-Course/) | [HR Architect](../01-HR-Human-Capital-Capability-Academy-Workforce-Monday/HR-Architect-3-Day-Course/) | Pilot built |
| 02 | CX / CRM (Revenue Tuesday) | CX Consulting | CX Architect | Planned |
| 03 | Finance (Finance Wednesday) | Finance Consulting | Finance Architect | Planned |
| 04 | Procurement (Procurement Thursday) | Procurement Consulting | Procurement Architect | Planned |
| 05 | Supply Chain (Supply Chain Friday) | Supply Chain Consulting | Supply Chain Architect | Planned |
| 06 | Business Transformation (Transformation Saturday) | Transformation Consulting | Transformation Architect | Planned |
| 07 | Leadership and Identity (Source Sunday) | Leadership Consulting | Leadership Architect | Planned |

**Leadership Consulting** is framed as coaching and advising leaders: a leadership engagement taken from contracting to lasting change (Contract, Assess, Design, Deliver, Measure, Sustain). **Leadership Architect** designs a leadership identity across the 12 LIT streams.

HR Architect is the tightened successor of `HR-Human-Capital-Transformation-132-3-Day-Course`, which is left in place unchanged.

## How to build or rebuild a course

```
cd enterprise-domain-courses/tools
python3 build_course.py hr_consulting ../../01-HR-Human-Capital-Capability-Academy-Workforce-Monday/HR-Consulting-3-Day-Course
```

- `tools/ilh.py` holds the ILH skeleton: video order, openers, CTAs, teasers and the compliance check. It's the same for every course.
- `specs/<domain>_<flavour>.py` holds only the topic content: model, story, top 10 skills, six concepts, stages, three bonuses, quizzes, teasers and trailer.
- `tools/build_course.py` renders every format and writes a README with the ILH compliance check.

Edit the spec and rebuild; don't hand-edit generated files. Needs python-docx, python-pptx, openpyxl and LibreOffice (for the mind map PNGs).
