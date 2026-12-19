# Advanced Session 4 of 10 - Integration Architecture

Architecture design - 2 hours - SuccessLabs Academy

**Objective:** Choose integration styles and design them so the platform and its neighbours survive change and failure.

**Outcome:** You can pick between direct, API-led, event-driven and batch styles, define contracts and versioning, and design for failures.

**Deliverable:** Integration map with six interfaces, style choices, contracts, failure plans and owners.

## Key concepts

- **API-led layering:** Separating system APIs, process APIs and experience APIs so changes stay local.
- **Event-driven integration:** Systems publish events and others react, with looser coupling.
- **Synchronous vs asynchronous:** Waiting for an answer versus sending a message and carrying on.
- **Contract and versioning:** A published agreement on fields and behaviour, changed in controlled versions.
- **Resilience patterns:** Retry with limits, circuit breaker, dead-letter queue and fallback.
- **Integration platform (iPaaS) role:** A service that connects applications, transforms data and monitors flows.

## Activities

| Time | Activity | What you do |
|---|---|---|
| 0:00-0:10 | Warm-up | Run the previous rapid review with no notes. |
| 0:10-0:50 | Learn | A classic integration-patterns reference and your platform's integration documentation. |
| 0:50-1:35 | Guided practice | Produce an integration landscape for the lease platform with six interfaces. For each choose a style, state the contract, the failure plan and the owner. Add one change scenario: the finance system changes a field. |
| 1:35-1:55 | Teach-back | Defend your choice of event-driven integration for lease changes to a team that wants nightly batch. |
| 1:55-2:00 | Rapid review | Tick the checklist below with no notes. |

## OmniSpace anchor

The case names an integration suite among its tools. Write which interfaces you would route through it and which you would not, and why. This is your own design.

## Resources

- Hohpe and Woolf, Enterprise Integration Patterns - Search the title; read the pattern catalogue overview.
- SAP Integration Suite documentation overview - Search the title.
- An article on circuit breakers and retries - Search the terms; read one.

## Five-minute rapid review

- [ ] Sync vs async, with an example.
- [ ] What is a contract and why version it?
- [ ] Name two resilience patterns.
- [ ] What does an iPaaS do?
- [ ] Why separate system and experience APIs?

---
Fictional case study. The lease platform scenario is a classroom scenario, not OmniSpace design. Self-assessment only.
