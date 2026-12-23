# HR06-INC-20261223-TAGMANGO-001 — TagMango workshop recording layout

**Reported:** 23 December 2026 (IST) · **Status:** Open — vendor clarification / enhancement requested  
**Domain:** HR / HR06 — Architecting Continuous Learning & Mobility  
**Component:** TagMango Creator Portal → Workshop scheduling → Edit event → Auto-upload recordings to a course. Product version/meeting provider/plan not confirmed. Suggested priority P2 (learning-quality impact and manual rework; outage not established). Owner roles: learning operations, TagMango product/support, QA.

## Evidence and impact
The screenshot shows the auto-upload toggle enabled, a course selector, the warning “Automatic recording isn't enabled. Record manually for auto-upload.” and the layout note “Speaker view is used. The chapter title matches the session title.” It does not show a layout selector in this section. No actual replay was supplied or tested. The warning is distinct from the layout requirement.

![Cropped screenshot of auto-upload settings](https://raw.githubusercontent.com/nbnayak88/learning-township/main/01-HR-Human-Capital-Capability-Academy-Workforce-Monday/HR06-ALM6-Architecting-Continuous-Learning-Mobility/Incident/HR06-INC-20261223-TAGMANGO-001/evidence.webp)

**Required SuccessLabs standard:** Shared screen with speaker view only — the shared application/system screen must be readable and the coach remains visibly present in the same recording, without participant gallery clutter. Learners should see both the demonstration and the coach's explanation, just as during live instruction. Speaker-only replay can lose essential procedural context, necessitating manual recording selection/upload and QA.

## Reproduction (proposed)
1. In an authorized test workshop, edit/schedule the event and enable automatic upload to a synthetic course.
2. Inspect the layout hint and available configuration; enable recording or record manually as appropriate.
3. Conduct a short synthetic screen-share with camera/audio, stop/restart sharing, end the recording and inspect the uploaded chapter.
4. Compare actual course playback to the source recording and the required combined layout. Test recurring events separately.

## Hypotheses and diagnostics
| Hypothesis | Discriminating check | Candidate action |
|---|---|---|
| Upload pipeline selects a speaker-view recording variant by design | Ask vendor which recording variant is picked and compare available source artifacts | Provide selectable layout / prioritize shared-screen-with-speaker variant |
| Recording settings or provider entitlement affect available variants | Inspect authorized recording configuration and test source outputs | Enable supported combined layout, if available |
| Interface hint is generic but uploaded replay may already contain shared screen | Play a synthetic auto-uploaded chapter | Update help text and clarify behavior if replay meets requirement |

Root cause is unconfirmed. The official [TagMango recurring workshop API documentation](https://docs.tagmango.com/docs/api-reference/workshop/updateRecurringVideoCalls) documents automatic upload enablement and destination configuration; the reviewed public documentation does not establish combined-layout selection. Ask vendor to confirm support for one-time and recurring events, provider-specific settings, recording layout selection and fallback behavior.

## Proposed solution
Add a persistent “Recording layout for auto-upload” setting: Speaker view / Shared screen with speaker view / other supported variants. Permit per-event and recurring-series defaults, retain current course and chapter naming, preview the selected layout, and warn or hold publication if the requested file is unavailable rather than silently selecting an unsuitable recording. Preserve access restrictions and consent. No tenant changes performed.

**Controlled workaround:** if authorized, capture the combined format with an approved recorder, review it for sensitive screen content and consent, then upload it manually to the correct course. Avoid duplicate chapters; retain original evidence privately. If a future change fails, revert the layout setting and use reviewed manual upload.

## QA matrix (all Not Run)
| ID | Type | Synthetic steps | Expected |
|---|---|---|---|
| TM-01 | Configuration | Save and reopen combined layout | Selection persists |
| TM-02 | Functional | Record screen share with speaker camera/audio | One replay shows crisp shared screen and coach simultaneously |
| TM-03 | Integration | End session with chosen course | Exactly one matching chapter, correct recording variant |
| TM-04 | Regression | Repeat speaker-only and recurring event workflows | Existing options continue; intended series default persists |
| TM-05 | Negative | No screen share / camera off / target recording missing | Predictable documented fallback or hold with warning; no silent wrong upload |
| TM-06 | Security | Verify enrolled and unauthorized synthetic learner access | Only authorized learners can view; consent and sensitive screen review preserved |
| TM-07 | Playback | Check desktop/mobile and audio sync; stop/restart sharing | Screen legible, speaker visible during sharing, audio aligned |
| TM-08 | Reliability | Reprocess/retry upload | No duplicated chapter or incorrect course mapping |

## Acceptance and closure
Combined replay clearly shows coach + shared system simultaneously; no gallery clutter; the intended course contains exactly one correctly titled chapter; manual and automatic recording paths and recurring sessions behave as documented; access controls are preserved; QA and learning owner sign off. Close only after vendor clarification, validated test playback and evidence.

## Controls and metrics
- Prevent: Learning Ops confirms layout and destination before each workshop (TM-01); evidence: scheduling checklist; exceptions escalated to platform owner.
- Detect: QA checks first replay on desktop/mobile before learner release (TM-02/07); evidence: playback review.
- Correct: Learning Ops holds unsuitable replay and substitutes approved recording without duplicates (TM-03/08); evidence: upload log.
- Metrics (baseline TBD, proposed targets): combined-layout compliance = compliant applicable recordings / reviewed applicable recordings (100%, per workshop, QA, hold if missed); first-pass upload accuracy = correct single chapters / expected chapters (100%, weekly, Learning Ops, investigate mismatches); manual rework minutes per workshop (reduce toward zero, weekly, Learning Ops, review exceptions). 

## Learning experiment
Have learners compare a speaker-only replay with a combined replay of the same synthetic demo. Ask which allows them to reproduce each system step independently; score task completion and errors. Do not infer measured results.

GitHub issue: https://github.com/nbnayak88/learning-township/issues/71

Learning page: https://nbnayak88.github.io/learning-township/01-HR-Human-Capital-Capability-Academy-Workforce-Monday/HR06-ALM6-Architecting-Continuous-Learning-Mobility/Incident/HR06-INC-20261223-TAGMANGO-001/ (deployment to be verified).  
23 Dec 2026: initial report based on user screenshot; no vendor ticket submitted, no system test executed.