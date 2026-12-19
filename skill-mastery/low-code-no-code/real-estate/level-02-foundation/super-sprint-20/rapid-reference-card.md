# Rapid reference card: Foundation

Review in five minutes before a session.

## Essential terms

- **Environment:** A fenced space to build or run (dev, test, production).
- **Solution:** A package that holds all parts of one solution so they move together.
- **Lookup:** A field pointing to a record in another table.
- **Choice:** A field limited to fixed options.
- **Trigger:** The event that starts a flow.
- **Approval:** A step that waits for a person to say yes or no.
- **Connector:** A ready-made link to another service.
- **Connection:** The saved sign-in a connector uses; ownership matters.
- **Service account:** A shared non-personal sign-in for production flows.
- **Least privilege:** The minimum access needed for the job.
- **UAT:** User acceptance testing: business users confirm it works.
- **Rollback:** Return to the last working version.
- **Grounding:** Limiting AI answers to trusted data.
- **Human review:** A person approves AI output before use.

## Process flow

```
[Business event]
      |
      v
 Trigger (record change / schedule / button)
      |
      v
 Condition? --no--> End (log it)
      |
     yes
      v
 Approval step --rejected--> Notify owner, set status
      |
   approved
      v
 Update record  -->  Notify person  -->  Dashboard updates
      |
   (any step fails)
      v
 Failure notification + run history entry
```

## Decision matrix

| Need | Use | Note |
|---|---|---|
| A list and form on a data table | Data-driven app | Fast, uniform, easy to maintain |
| A custom layout or unusual screen | Free-form (canvas) app | More control; more to maintain |
| A multi-step, approvals-based task | Automated flow with approval | Visible steps, run history |
| A repetitive task on a screen with no connector | Robotic process automation | Only if no connector or API exists; brittle |
| A question-answering helper on documents | AI assistant with grounding | Needs human review and limits |
| A system that must meet complex performance or legal needs | Professional development or a bought product | Beyond Foundation; escalate |

## Common pitfalls

- Building straight in production instead of dev, then test.
- Running a production flow on someone's personal connection.
- Using free text where a choice field would stop errors.
- Skipping validation messages that tell users how to fix input.
- Giving everyone full access 'just in case'.
- Testing only the happy path.
- Trusting AI output without a person reviewing it.
- Not writing down known limits.
- Ignoring usage limits and premium connector costs until after rollout.

## Quick reference

| Area | Standard | Best practice |
|---|---|---|
| Environments | Dev, test, production | Separate; move by solution |
| Data | Tables, lookups, choices | Use choices; import with mapping |
| App | List plus detail | Required fields, defaults, views |
| Logic | Formula, validation, rule | Write test cases first |
| Flow | Trigger, condition, approval | Add failure notification |
| Connection | Service account | Use environment variables |
| Security | Roles, groups | Least privilege; audit log |
| Release | Export, import, checklist | Record rollback |
| AI | Grounded assistant | Human review; evaluation set |
