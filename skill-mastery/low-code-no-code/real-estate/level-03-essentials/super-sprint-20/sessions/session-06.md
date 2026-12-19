# Essentials Session 6 of 10 - Integration in Practice

Customisation - 2 hours - SuccessLabs Academy

**Objective:** Connect the solution to another system with a custom connector and handle the failures that follow.

**Outcome:** You can describe a custom connector, read an API reference, map fields between systems, and list how you would handle errors, rate limits and duplicates.

**Deliverable:** Mapping sheet, five failure cases with responses and a description of the connector's authentication.

## Key concepts

- **Custom connector:** A connector you define yourself from an API description when no ready-made one exists.
- **Field mapping:** A table showing which field in one system matches which field in another, and how values convert.
- **Authentication method:** How a system proves who calls it: key, token or sign-in.
- **Idempotency:** Running the same request twice gives the same result, not two records.
- **Retry and dead letter:** Trying again after a failure, and parking items that keep failing so a person can check them.
- **Rate limit:** A cap on how often a system accepts requests.

## Activities

| Time | Activity | What you do |
|---|---|---|
| 0:00-0:10 | Warm-up | Run the previous rapid review with no notes. |
| 0:10-0:50 | Learn | An API reference page from a lease or finance product, and an official custom-connector tutorial. |
| 0:50-1:35 | Guided practice | Write a field-mapping sheet between the tracker and a fictional lease system, list five failure cases with the planned response, and describe the sign-in method in words. |
| 1:35-1:55 | Teach-back | Explain to the finance lead what happens when the lease system is down for an hour. |
| 1:55-2:00 | Rapid review | Tick the checklist below with no notes. |

## OmniSpace anchor

Daniel Weber (EA) would ask which system owns each field. Write the three fields where ownership is least clear. The case does not specify a lease system, so this is hypothetical.

## Resources

- Official custom connector tutorial - Search 'custom connector tutorial'.
- SAP Business Accelerator Hub - Browse APIs only.
- An article on idempotency for beginners - Search the term; read one.

## Five-minute rapid review

- [ ] What is a custom connector?
- [ ] Why make requests idempotent?
- [ ] What is a field mapping?
- [ ] What should happen when a call keeps failing?
- [ ] What is a rate limit?

---
Fictional case study. The Lease Renewal Tracker is a classroom scenario, not OmniSpace design. Self-assessment only.
