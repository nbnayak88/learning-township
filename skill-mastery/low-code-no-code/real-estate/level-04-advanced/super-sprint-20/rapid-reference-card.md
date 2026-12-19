# Rapid reference card: Advanced

Review in five minutes before a session.

## Essential terms

- **Quality attribute:** A quality the solution must have: security, availability, performance, cost.
- **ADR:** A short record of a decision, options and reasons.
- **Source of truth:** The one system accountable for a data item.
- **Canonical model:** A shared definition of key business things.
- **Residency:** Rules on which country data may live in.
- **API-led:** System, process and experience APIs kept separate.
- **Event-driven:** Systems publish events and others react.
- **Circuit breaker:** Stops calling a failing service to let it recover.
- **SoD:** No one person creates and approves a risky action.
- **Zero trust:** Verify every request; do not trust location.
- **Release train:** Fixed release dates teams plan toward.
- **RTO / RPO:** Tolerable downtime / tolerable data loss.
- **Federated model:** Central guardrails, local building.
- **Tiering:** More controls as solution risk rises.

## Process flow

```
[Strategy and principles]
          |
          v
 Landscape: systems of record and engagement
          |
          v
 Decide: platform fit, data ownership, integration style
          |
          v
 Secure: identity, roles, SoD, classification, audit
          |
          v
 Deliver: environments, pipeline, tests, release train
          |
          v
 Operate: observe, scale, control cost, recover
          |
          v
 Govern: tiers, inventory, policy, retirement
          |
          v
 Review decisions (ADRs) --> adjust the architecture
```

## Decision matrix

| Need | Use | Note |
|---|---|---|
| Simple form or workflow for one team | Low-code app in a team tier | Light controls; inventory entry |
| Shared data used by several units | Governed data model plus APIs | Define source of truth first |
| Systems must stay loosely coupled | Event-driven integration | Needs observability and contracts |
| Immediate answer required | Synchronous API | Add timeouts and fallback |
| Heavy or bulk work | Asynchronous or batch | Show status to the user |
| Very high volume, strict performance or deep customisation | Professional engineering or another platform | Escalate; do not stretch low-code |

## Common pitfalls

- Choosing the platform before the workload and data are understood.
- No agreed weights before scoring options.
- Copying data into every app instead of naming a source of truth.
- Point-to-point integrations with no contract or version.
- Securing screens only while the data stays reachable elsewhere.
- One shared environment for all teams.
- Optimising before measuring.
- Governance as a policy document with no tooling.
- Recovery targets nobody has tested.

## Quick reference

| Area | Standard | Best practice |
|---|---|---|
| Principles | 3 to 7 durable rules | Write them as ADRs |
| Platform | Weighted criteria, proof of value | Plan the exit |
| Data | Source of truth, classification, residency | Read in place where possible |
| Integration | API-led or event-driven | Contracts, retries, owners |
| Security | Federated identity, SoD, audit | Least privilege at scale |
| Delivery | Pipeline, tests, release train | Rollback and emergency route |
| Scale and cost | Targets, metering | Measure before fixing |
| Operating model | Federated, tiered | Automate policy |
| Resilience | RTO/RPO, failure modes | Test recovery; blameless reviews |
