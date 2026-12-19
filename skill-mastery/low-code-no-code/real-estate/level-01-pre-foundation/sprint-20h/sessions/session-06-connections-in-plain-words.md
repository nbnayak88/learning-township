# Session 6 of 10 - Connections in Plain Words

Level 1 Pre-Foundation - Concepts - 2 hours - SuccessLabs Academy

**Objective:** Explain how one app asks another system for data, and read a simple API response.

**Outcome:** You can say what an API, endpoint, webhook and sign-in are, and read a small JSON response without help.

**Deliverable:** One-page API cheat sheet in your own words, with the sample JSON annotated line by line.

**Before you start:** Level 0 already named connectors and integration. This session explains what sits beneath them; do not redefine them.

## Activities

| Time | Activity | What you do | Output |
|---|---|---|---|
| 0:00-0:10 | Warm-up | Run the session 5 rapid review without notes. | Session 5 score |
| 0:10-0:25 | Vocabulary sprint | Flash the 10 connection terms below. | Terms marked know / shaky |
| 0:25-1:05 | Learn | Read an introduction to APIs and a connectors overview. Write a request-and-response story using a restaurant analogy that is not from Level 0. | Request/response story |
| 1:05-1:45 | Explore | Annotate the sample JSON below line by line. Then browse a public API catalogue and find one real-estate-adjacent item (for example business partners or locations); note what it reads and whether it can also write. | Annotated JSON + one catalogue entry |
| 1:45-1:55 | Teach-back | Explain webhook versus checking repeatedly (polling) in four sentences. | Four-sentence note |
| 1:55-2:00 | Rapid review | Tick the checklist below with no notes. | Checklist score |

## Key terms

- **API:** A published way for one piece of software to ask another to do something or share data.
- **Endpoint:** The specific address an API is called at for one kind of request.
- **Request and response:** The question sent to an API and the answer that comes back.
- **REST:** A common, simple style of API that uses web addresses and standard actions.
- **JSON:** A plain-text format that labels data as name and value pairs.
- **Authentication:** Proving who you are, such as signing in or presenting a key.
- **Authorization:** What you are allowed to do once your identity is known.
- **Webhook:** A message one system sends automatically when something happens, instead of waiting to be asked.
- **Read vs write:** Reading only looks at data; writing creates or changes it. Writing carries more risk.
- **Standard vs premium connector:** Some connectors are included in a licence; others cost extra.

## Illustrative response (not OmniSpace data)

```json
{
  "unitId": "U-204",
  "status": "available",
  "rentPerMonth": 2450,
  "currency": "USD",
  "availableFrom": "2027-02-01"
}
```

## OmniSpace anchor

Elena Brooks (tenant experience) wants residents to request a viewing and see what is available. Describe in words which system answers the availability question and which one records the booking. This is about naming roles, not designing the link.

## Resources

- Postman Learning Center: What is an API? - Search the title; first page.
- SAP Business Accelerator Hub (api.sap.com) - Browse only; do not sign up.
- Microsoft Learn: connectors overview - Search the title; first page.

Links were found during research on 19 December 2026 and not reopened since. Items without a link are search titles; check the current link before you schedule them.

## Five-minute rapid review

- [ ] Define API in one sentence.
- [ ] Authentication vs authorization.
- [ ] Webhook vs polling, with a property example.
- [ ] Read the sample JSON: what is the rent, and when is the unit free?
- [ ] Why is a write riskier than a read?

## Boundary

Read documentation only. Do not design integrations, choose middleware, or call real APIs.

## Carry forward

Session 7 adds AI on top of these building blocks.

---
Fictional case study (OmniSpace Real Estate Ltd.). Examples and amounts are illustrative. Self-assessment only; not a certificate.
