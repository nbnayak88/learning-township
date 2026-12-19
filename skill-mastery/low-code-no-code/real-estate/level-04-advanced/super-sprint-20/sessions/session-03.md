# Advanced Session 3 of 10 - Data Architecture and Residency

Architecture design - 2 hours - SuccessLabs Academy

**Objective:** Design how data is owned, shared and kept compliant across business units and countries.

**Outcome:** You can place data in the right system, define ownership and a shared model, and show how residency and privacy rules shape the design.

**Deliverable:** Ownership map, classification table, residency rules and a shared model sketch.

## Key concepts

- **Source of truth:** The one system accountable for a given piece of data, with others holding copies.
- **Canonical (shared) model:** A common definition of key things such as Property, Unit and Lease that systems map to.
- **Master data management (awareness):** Practices to keep key business data consistent across systems.
- **Data residency and sovereignty:** Rules about which country data may be stored or processed in.
- **Data classification:** Labels such as public, internal, confidential and personal that decide how data is protected.
- **Analytical feed:** A controlled flow of data to reporting tools so reports do not query live applications.

## Activities

| Time | Activity | What you do |
|---|---|---|
| 0:00-0:10 | Warm-up | Run the previous rapid review with no notes. |
| 0:10-0:50 | Learn | A data architecture primer, a privacy-by-design guide for your region and your platform's documentation on data storage and regions. |
| 0:50-1:35 | Guided practice | Draw a data ownership map of the lease platform. For each of eight data items state source of truth, classification, allowed regions and consumers. Decide what is copied and what is read in place. |
| 1:35-1:55 | Teach-back | Defend a decision not to copy tenant personal data into the shared model. |
| 1:55-2:00 | Rapid review | Tick the checklist below with no notes. |

## OmniSpace anchor

Sofia Tan (digital) and Maya Patel (property) would each own part of the model. The case lists enterprise systems such as finance and procurement; write which holds the truth for rent and for tenant identity in your scenario. These are your assumptions.

## Resources

- A privacy by design primer for your region - Search your regulator's introduction.
- Official documentation on data regions for your platform - Search 'data residency region'.
- A data ownership and stewardship primer - Pick one under 15 minutes.

## Five-minute rapid review

- [ ] What is a source of truth?
- [ ] Why a shared model?
- [ ] Residency vs classification.
- [ ] When is reading in place better than copying?
- [ ] Why use an analytical feed?

---
Fictional case study. The lease platform scenario is a classroom scenario, not OmniSpace design. Self-assessment only.
