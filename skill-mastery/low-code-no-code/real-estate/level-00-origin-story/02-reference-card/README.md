# Five-minute rapid reference card

General · Business Transformation Management · Applied Application Architecture · The Origin Story · Real Estate

*Reconstructed from the recovered card outline. Print the reference card page on a single sheet.*

## Essential terminology

| Term | Plain English |
|---|---|
| No-code (NC) | Configure ready-made pieces without traditional hand coding. |
| Low-code (LC) | Build visually and add custom logic when needed. |
| Pro-code | Engineer software with programming languages and frameworks. |
| AI-native | Generate software with AI; inspect, test and govern the result. |
| RAD | Rapid application development; iterative, tool-supported delivery. |
| Citizen developer / fusion team | Business builder / business and technical professionals working together. |
| API / connector | Defined interface / reusable bridge between systems. |
| Runtime | Software that executes configured or generated application logic. |
| ALM / lock-in | Application lifecycle management / dependence on proprietary data, logic, skills or contracts. |
| System of record | Authoritative home of a business record. |

## Workflow

```text
Discover → Model → Configure → Integrate → Test → Deploy → Improve
Tenant request → Manager approval → Work order → Repair → ERP cost → Notify
                 Identity · data governance · monitoring across all steps
```

## Decision matrix

| Need | Consider |
|---|---|
| Simple inspection form or feedback | No-code where standard features suffice |
| Maintenance portal with roles/workflow | Low-code + governed integration |
| ERP extension | SAP Build or equivalent enterprise suite extension |
| Complex approvals / cases | Case or workflow platform (e.g. Appian, Pega) |
| System synchronization | Integration/workflow automation (e.g. n8n, Pabbly) |
| Complex valuation algorithm | Specialized AI/ML services and pro-code |
| Booking experience prototype | AI-native or low-code (e.g. Lovable, Bolt); test before production |
| Regulated reporting | Existing enterprise or specialist solution |

## Architecture quick reference

| Area | Best practice |
|---|---|
| UI + workflow | Role-based views; explicit state and exception paths |
| Data | Unique identifiers; validate; authoritative source; minimize copies |
| Integration | Approved APIs; retries, idempotency, reconciliation |
| Security | Least privilege; isolate tenants; protect sensitive data |
| Lifecycle | Named owner; dev/test/prod; version, test, rollback |
| Analytics | Track SLA, costs, service quality and adoption |

## Common pitfalls

- Digitizing a bad process → redesign first.
- Treating speed or more apps as value → measure business outcomes.
- Duplicating master data / ERP logic → reuse governed services.
- Assuming visual configuration guarantees security or scale → test both.
- Building 50 versions for 50 properties → common configurable design.
- Ignoring licensing, maintenance and exit → evaluate lifetime ownership.

**Remember:** No-code = configure · Low-code = extend · Pro-code = engineer · AI-native = generate. Select based on complexity, risk, scale and integration, not the label.
