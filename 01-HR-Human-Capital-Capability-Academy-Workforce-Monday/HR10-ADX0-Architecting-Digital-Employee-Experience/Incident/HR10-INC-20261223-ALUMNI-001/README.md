# HR10-INC-20261223-ALUMNI-001 — Alumni portal sign-in rejected (AADSTS50020)

**Reported:** 23 December 2026 (IST) · **Status:** Open — diagnosis / portal owner validation pending  
**Domain:** HCM · HR10 — Architecting Digital Employee Experience (former employee / alumni self-service). Related: HR01 lifecycle/offboarding; HR12 identity integration.  
**Product:** Enterprise alumni portal; Microsoft Entra ID / external identity sign-in. Deployment: production indicated by screenshot; actual environment/version/entitlement not independently verified. Suggested priority P2 for affected user's access; no wider outage demonstrated. Roles: alumni service owner, identity administrator, service desk and QA. No named organization, tenant or user identity published.

## Observed symptom and impact
A former employee reports inability to access an enterprise alumni portal. Microsoft sign-in displays **AADSTS50020**: the selected external personal Microsoft account is not recognized in the resource tenant and cannot access the application. The error suggests external-user onboarding or trying an appropriate authorized account. This establishes sign-in failure for the reported attempt, not the exact cause or portal availability for other alumni. Alumni access to post-employment services is blocked for the reporter; the specific affected services and wider scope are unknown.

![Redacted screenshot showing AADSTS50020](https://raw.githubusercontent.com/nbnayak88/learning-township/main/01-HR-Human-Capital-Capability-Academy-Workforce-Monday/HR10-ADX0-Architecting-Digital-Employee-Experience/Incident/HR10-INC-20261223-ALUMNI-001/evidence.webp)

Screenshot is cropped and redacted to remove account, tenant, application identifiers, request/correlation details, corporate artwork and QR code. Original evidence remains private.

## Expected behavior
An eligible former employee can authenticate with the approved alumni identity, satisfy security policy and access only authorized alumni services. Ineligible or revoked users must be denied appropriately. An actionable help path should be offered without exposing tenant identifiers.

## Reproduction and diagnostic steps (not executed)
1. Confirm official portal invitation/onboarding instructions and the email/identity registered for alumni access.
2. Open the official portal in a private browser window, avoiding an existing corporate or personal account session. Select only the authorized alumni account; do not create an unrelated tenant.
3. If error recurs, privately share the error code, timestamp, request/correlation IDs and account used with the legitimate portal support team.
4. Authorized Entra administrator checks resource-tenant sign-in logs, identity/issuer, guest object and redemption state, app assignment and application's intended sign-in audience/tenant.
5. Compare with an approved synthetic guest account in a test environment. Confirm eligibility and access-policy requirements; never bypass MFA or Conditional Access.

## Hypotheses (not verified)
| Rank / hypothesis | Discriminating check | Proposed remediation |
|---|---|---|
| 1. Wrong account or cached sign-in session | Compare registered alumni identity with selected account; repeat private-window login | Use the intended registered identity |
| 2. Eligible guest not provisioned or invitation not redeemed for correct identity | IAM checks verified guest object, invitation status, issuer and lifecycle audit | Authorized owner provisions/reinvites eligible guest and validates redemption |
| 3. App assignment or entitlement missing | Verify application assignment, alumni group membership and access policy | Restore only explicitly approved least-privilege access |
| 4. Application routes to wrong tenant or unsupported account audience | Compare intended app configuration, endpoint, supported identity type and sign-in log | Correct routing/configuration only through reviewed change |
| 5. Stale guest identity after account recreation/offboarding | Compare immutable identity and lifecycle audit records | Approved reconciliation; avoid duplicate guest identities |

Microsoft reference: [Troubleshoot AADSTS50020](https://learn.microsoft.com/en-us/troubleshoot/entra/entra-id/app-integration/error-code-aadsts50020-user-account-identity-provider-does-not-exist). The official guidance lists wrong tenant/account, missing invitation and application assignment among possible causes. Root cause is not yet confirmed.

## Controlled resolution and workaround
End user: retry with correct invitation and registered account in a private window. If unsuccessful, contact official alumni support privately. Service owner verifies alumni eligibility; IAM reviews log evidence, then corrects guest invitation/identity or authorized application assignment only if evidenced. Test and obtain approval before any application-wide configuration change. Rollback any new assignment or guest invitation created incorrectly and restore previous approved settings; preserve audit logs. No tenant changes or vendor contact performed. Avoid weakening application audience, MFA, Conditional Access or role restrictions.

## QA matrix — all Not Run
| ID | Type | Preconditions and synthetic steps | Expected result |
|---|---|---|---|
| AL-01 | Configuration | Approved guest invited; check guest redemption and app assignment | Intended identity linked to approved entitlement |
| AL-02 | Functional | Eligible alumni sign in using approved identity | Portal opens and intended services visible |
| AL-03 | Integration | Reconcile offboarding record, alumni eligibility and identity mapping | Correct external identity and scoped access; no employee rights |
| AL-04 | Regression | Existing authorized alumni and employee users access their own services | Existing access and restrictions unaffected |
| AL-05 | Negative | Sign in using unrelated personal identity | Denied with actionable instructions |
| AL-06 | Security | Revoked/ineligible guest attempts access and direct protected URLs | Denied; no disclosure or privilege escalation |
| AL-07 | Security | Approved guest completes configured MFA/access policy | Policy enforced; no bypass |
| AL-08 | Lifecycle | Reinvite eligible guest after stale identity; verify uniqueness | Single correct identity, auditable entitlement |

Evidence: sanitized sign-in logs, invitation and assignment audit, user acceptance screenshot; QA and IAM owners to capture. Closure only after eligible user successfully accesses portal under approved identity, negative/regression tests pass and owner validates scope. 

## Proactive controls and measures
- Prevent: HR lifecycle owner verifies alumni eligibility and registered identity at offboarding; checklist and approved provisioning event; exceptions to service owner (AL-01/03).
- Detect: IAM monitors AADSTS50020 sign-in failures for alumni app, reviews recurring errors and routes to service desk (AL-05/08).
- Correct: Service desk performs controlled guest remediation with owner approval and retest; audit and approval trail (AL-02/06/07).
- Measures (baseline TBD; targets proposed): eligible sign-in success = successful eligible sign-ins / eligible attempts, weekly IAM, target ≥99%, investigate decline; onboarding coverage = linked approved identities / eligible alumni requiring access, weekly lifecycle owner, target 100%, reconcile gaps; median time to verified restoration, weekly service desk, target agreed SLA TBD, escalate overdue cases.

## Learning experiment
Use a synthetic decision table for four cases: eligible and invited, eligible but not invited, wrong identity, revoked alumni. Predict allow/deny and the most appropriate remediation without compromising security. Compare sign-in evidence and document the access lifecycle.

GitHub issue: https://github.com/nbnayak88/learning-township/issues/72

Learning page: https://nbnayak88.github.io/learning-township/01-HR-Human-Capital-Capability-Academy-Workforce-Monday/HR10-ADX0-Architecting-Digital-Employee-Experience/Incident/HR10-INC-20261223-ALUMNI-001/ (deployment to be verified).  
23 Dec 2026: initial report; no live testing, tenant access, root-cause confirmation or external ticket.