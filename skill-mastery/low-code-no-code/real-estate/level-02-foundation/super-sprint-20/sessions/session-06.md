# Foundation Session 6 of 10 - Connections and Standard Connectors

Standard configuration - 2 hours - SuccessLabs Academy

**Objective:** Configure a ready-made connector safely and understand who owns the connection.

**Outcome:** You can add a standard connector, authenticate it, use it in a flow, explain connection ownership and say when a standard connector is not enough.

**Deliverable:** Connection register: connector, owner, purpose, premium or standard, and what breaks if the owner leaves.

## Key concepts

- **Connector:** A pre-built link to another service with ready-made actions.
- **Connection and credentials:** The saved sign-in a connector uses. Whoever owns it determines what the flow can do.
- **Service account:** A shared non-personal sign-in for production flows, so they do not break when a person leaves.
- **Standard vs premium vs custom connector:** Included in licence, extra cost, or one you define yourself.
- **Environment variable:** A named setting, such as an email address or URL, that changes per environment without editing the flow.
- **Rate limit / throttling:** A cap on how often a service can be called.

## Activities

| Time | Activity | What you do |
|---|---|---|
| 0:00-0:10 | Warm-up | Run the previous rapid review with no notes. |
| 0:10-0:50 | Learn | Official connector overview and a tutorial using one email or calendar connector. |
| 0:50-1:35 | Guided practice | Add an email connector to the Renewal Flow. Move the recipient address into an environment variable. List who owns the connection and what happens if that person leaves. |
| 1:35-1:55 | Teach-back | Explain why a production flow should not run on a personal connection. |
| 1:55-2:00 | Rapid review | Tick the checklist below with no notes. |

## OmniSpace anchor

Daniel Weber (EA) would want to know what systems the app talks to. Write a one-line list of the systems your tracker touches. Do not design the integration.

## Resources

- Microsoft Learn: connectors overview - Search the title.
- SAP Business Accelerator Hub - Browse APIs only; no sign-up.
- Official page on connection ownership for your platform - Search 'connection owner service account flow'.

## Five-minute rapid review

- [ ] Connector vs connection.
- [ ] Why use a service account?
- [ ] Where do environment variables help?
- [ ] Standard vs premium vs custom, in one line each.
- [ ] What is throttling?

---
Fictional case study. The Lease Renewal Tracker is a classroom scenario, not OmniSpace design. Self-assessment only.
