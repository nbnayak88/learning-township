# Feynman technique: model rounds

Same principle as before: you explain, the guide rates your clarity, finds gaps, re-explains with analogies, you re-explain, repeat until 9 or 10. Here the model answers are given for every step. The scores are illustrative model scores, not your results. Use the improve boxes to add what has not been discussed.

## Round 1: first explanation

**Model explanation:** Low-code is when you build apps without much coding. You drag things onto a screen, connect a table and publish. A flow sends emails when something happens. You can then share the app with people and it just works. Anyone in the business can do it, so you do not need IT.

**Clarity:** 5 of 10 (model score)

**Gaps found**

- 'Just works' hides environments, testing and release.
- 'You do not need IT' ignores security, connection ownership and support.
- No mention of data design, so the app could break on bad data.
- No mention of who owns the flow when a person leaves.
- Jargon such as 'flow' and 'publish' is not explained to a beginner.

**Re-explained with analogies**

- Think of a hotel. Rooms are the environments: a rehearsal room, a guest-check room and the live floor. You test in the first two before guests arrive.
- A connection is a key card. If it is issued to one person and that person leaves, doors stop opening. Production should use a shared, managed key.
- Roles are different key cards: the cleaner opens many rooms but not the safe.
- A flow is a checklist the hotel runs by itself. When something goes wrong it must tell a person, not fail silently.

**Your improvement:** (write here)

## Round 2: second explanation

**Model explanation:** Low-code is a way to build business apps using visual tools, standard building blocks and ready-made connections. You work in three stages. First you build in a development environment: tables, screens, rules and flows. Then you test with business users. Then you move the whole package into production. Each flow uses a connection, and in production it should be a shared account so it keeps running. People get roles so they only see what they need, and a person reviews anything AI drafts.

**Clarity:** 8 of 10 (model score)

**Gaps found**

- Does not say why tables and choices matter for data quality.
- Does not mention run history and failure alerts.
- Does not mention rollback or a change log.
- No example from real estate.

**Re-explained with analogies**

- A table is like a filing cabinet with labelled drawers; a choice field is a drawer with printed labels instead of handwriting.
- Run history is the building's CCTV for flows: you do not watch it every day, but you need it when something goes wrong.
- Rollback is the spare key to the previous version of the building plan.
- In real estate: a lease with the wrong status can send the wrong renewal letter, so the data design is not decoration.

**Your improvement:** (write here)

## Round 3: complete explanation

**Model explanation:** Imagine I am teaching a new property manager. A low-code platform lets a small team build business apps from standard parts instead of writing everything from scratch. The standard parts are tables for data, screens for people, rules to keep data correct, flows that carry out steps and ask for approval, connectors to other systems and roles for who can see what. You build in a development area, test with business users in a test area, and release the packaged solution to the live area with a checklist and a way to go back. Flows run on shared accounts so they keep working when people change jobs, and every flow tells someone when it fails. In a lease renewal tracker, a calculated field raises a flag at 60 days, a flow asks the manager to approve, finance sees amounts but agents do not, and a dashboard shows what is coming. AI can summarise an email thread, but it only reads trusted data and a person decides what to send. What a beginner should remember: it is quicker to build, but it still needs design, testing, security and an owner.

**Clarity:** 9.5 of 10 (model score)

**Gaps found**

- Costs, licences and usage limits are only hinted at.
- Trade-offs against buying a product or writing custom code are not explored.
- Larger-scale design and governance are not covered, by design, until later levels.

**Re-explained with analogies**

- Costs are like a meter in a flat: low at first, but you should know the tariff.
- Choosing build, buy or code is choosing between cooking, ordering in and hiring a chef.

**Your improvement:** (write here)

## Not yet discussed: add your own

- Licensing and usage costs for your preferred platform.
- What happens to your solution if the vendor changes terms.
- Accessibility on phones and for people using screen readers.
- Data location and privacy rules for tenant information.
- Working offline in a building basement or plant room.
- Training and support for citizen developers.
- How you would measure whether the tracker saved time.
- A different analogy of your own for environments or connections.
