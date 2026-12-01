---
name: "sla-case-story"
description: "Turn a case's source material into the Story section: persona conflict, stakes, decision points, plus the card text. Use for the Story card of a case page or /sla-case-story."
---

# sla-case-story: the Story engine

Writes the `story` section of `case.spec.json` and the Story card. It does not analyse the case: if no analysis exists, run `sl-case-analyzer` first and read its output.

## Inputs
- Case source (page, doc, notes) and `case.spec.json` meta. Use only the user's own material.
- Two or more named protagonists with opposing positions. Names come from the source. If the source has none, propose synthetic names and mark them Illustrative; ask which to use.
- If the source page already has a Story section, normalise it into the spec rather than rewriting it: keep its title, names, ids, figures and wording of positions.
- If the page cannot be fetched raw, work from the page text and record in `meta.source_coverage` what was read and what was not.

## What to produce
`story` in the spec:
- `setting`: company (Omni* family, synthetic), sector, trigger event, the number or deadline that creates pressure.
- `protagonists[]`: id (as on the page), name, role, what they want, what they fear, their evidence. Write 'Not stated' for anything the source does not say. Never invent motives, fears or stakes; list each gap under `design_checks` and offer Illustrative text only if the user asks.
- A conflict may have more than two parties, and a candidate or end user can be a protagonist. Do not force it into two sides.
- `conflict`: one sentence naming every party and what each pushes for. The card teaser is separate: use the page's own card line when it exists, otherwise 'A and B disagree about X' naming the two parties that set the central tension.
- `stakes`: what is lost either way, with figures from the source only.
- `decision_points[]`: 3 to 5 moments where the story forks, each tied to a requirement area, an Architecture decision or a Fit-Gap tabletop test (T1, T2, T3), via `resolved_in`.
- `evidence_reveals[]`: the facts the page shows as the design answer, kept in the source's words.
- `caveats[]`: the source's disclaimers, copied faithfully (fictional baselines, synthetic ids, not a tested tenant).
- `open_decision`: the question the rest of the pack answers. Never answer it in the story.

## Rules
- Both sides get their best argument and real evidence. No villain, no straw man.
- The story ends on the open decision; the architecture, Fit-Gap and requirements resolve it.
- Keep figures, dates and caveats exactly as the source gives them. Contradictions become a Design Check shown beside the passage.
- Long form is at most 900 words and is bounded by the source: when the source is thin, a shorter story (around 500 words) is correct. Never pad with invented detail to reach a length.
- One tight paragraph for the card page intro.

## Outputs
1. `story` section in the spec.
2. `cases/<slug>/story.md` (long form, Title Case headings).
3. Card record in the manifest: tag `STORY`, title of 2 to 6 words in Title Case (a tension, e.g. a trade-off), teaser of at most 25 words naming both protagonists, link `story/`.

## Check
- Teaser names the central parties and the disagreement, at most 25 words.
- Every number in story.md appears in the source figures (script check).
- Every decision point links to something later in the pack.
- No invented numbers; every figure traces to the source.
- Spec check from `sla-engines` passes.