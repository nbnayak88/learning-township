# Advanced Session 9 of 10 - Resilience and Complex Problem-Solving

Complex problem-solving - 2 hours - SuccessLabs Academy

**Objective:** Anticipate failures, recover quickly and learn from incidents.

**Outcome:** You can run a failure-mode analysis, set recovery targets, design observability, plan for vendor outages and run a blameless review.

**Deliverable:** Failure-mode table, recovery targets, observability list, continuity plan and review template.

## Key concepts

- **Failure mode and effects analysis (lite):** Listing what can fail, how likely, how bad and how you would notice.
- **RTO and RPO:** How long you can be down and how much recent data you can lose.
- **Observability:** Logs, metrics and traces that let you understand a system from the outside.
- **Disaster recovery vs business continuity:** Restoring technology versus keeping the business running meanwhile.
- **Blameless post-incident review:** Finding causes and fixes without blaming people.
- **Technical debt remediation:** Planned work to remove shortcuts that slow or endanger the system.

## Activities

| Time | Activity | What you do |
|---|---|---|
| 0:00-0:10 | Warm-up | Run the previous rapid review with no notes. |
| 0:10-0:50 | Learn | A site-reliability primer on incident reviews and your platform's availability and backup documentation. |
| 0:50-1:35 | Guided practice | Run a failure-mode table with eight rows for the lease platform. Set recovery targets (placeholders) per tier. Write a continuity plan for a two-day platform outage and a post-incident template. |
| 1:35-1:55 | Teach-back | Defend your recovery targets to a business owner who wants zero downtime. |
| 1:55-2:00 | Rapid review | Tick the checklist below with no notes. |

## OmniSpace anchor

Grace Costa (quality) and Priya Shah (process) would care about continuity of renewals. Write what each would need during an outage. The case does not describe a continuity plan.

## Resources

- Google SRE book chapter on postmortems - Search the title; read the chapter.
- Official availability and backup documentation for your platform - Search 'business continuity disaster recovery'.
- A FMEA primer - Search 'FMEA introduction'.

## Five-minute rapid review

- [ ] RTO vs RPO.
- [ ] Name three observability signals.
- [ ] DR vs business continuity.
- [ ] What makes a review blameless?
- [ ] Why plan debt remediation?

---
Fictional case study. The lease platform scenario is a classroom scenario, not OmniSpace design. Self-assessment only.
