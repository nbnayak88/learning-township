# Pack contract

## Canonical content
Capture title, LMS title, YouTube title, session date and its provenance, processing date, source filename and SHA256, language, transcript coverage, topic/domain/module, optional sector, learning outcomes, summary bullets with evidence timestamps, key terms, procedures, chapters, exactly three quiz objects with answers/explanations/timestamps, explicit actions and owners only when stated, uncertainties, and artifact statuses/links.

## File names
Use `YYYY-MM-DD_topic-slug` as a base, sanitize path characters, and append a short source checksum if distinct sessions collide. Never combine different recordings merely because title and date match.

- `_learning-notes.docx` → native master Google Doc.
- `_presentation.pptx` → editable PowerPoint; native Slides companion if supported.
- `_learning-workbook.xlsx` → editable Excel; native Sheets companion if supported.
- `_github-post.md` → repository source.
- `_youtube-chapters.txt` → copy/paste timestamps.
- `_manifest.json` → verified outputs and partial failures.
- Original source `.vtt` → preserve exact bytes.

## Master document
Include metadata, learning outcomes, 6–12 summary bullets, key concepts, practical sequence when present, chapters, three quiz questions, separate answer key, explicit follow-up actions, uncertainties, and resource links. Avoid dense duplication.

## PowerPoint
Use about 8–12 slides, adapting to source length: title; outcomes; key concepts; workflow/demo lessons; practical takeaways; timestamped recap; quiz; answer key; next experiment/resources. Keep slides sparse. Include source timestamps in speaker notes. Add diagrams only where the transcript supports their relationships. Never invent screenshots.

## Excel
Include useful structured tabs, not prose dumped into cells:
- Overview: metadata, outcomes, verified resource links.
- Summary: item, takeaway, source timestamp, category.
- Chapters: start timestamp as text, numeric seconds, title, covered concepts.
- Quiz: question number, difficulty, question, answer, explanation, source timestamp; hide neither answers nor claim exam security.
- Actions: explicit action or labeled suggested experiment, owner if stated, status, learner notes.
- Transcript: cue start/end/text, one cue per row; split very long text to stay within Excel cell limits.
Freeze headers, wrap long text, set sensible widths, and add filters for tabular sheets. Store transcript-originated strings as text, including strings beginning with =, +, -, or @, to prevent formula interpretation. Validate the workbook opens without repair.

## GitHub and Notion
Publish the readable lesson summary with date, outcomes, bullets, chapters, quiz and answer key, actions, and verified resource links. Avoid exposing incidental learner identities. Link raw files only where access is appropriate. Preserve manual annotations during updates.

## Completion check
Verify both copy-ready LMS and YouTube topic titles appear in the final response and canonical content; verify transcript coverage; all summary claims grounded; chapters monotonic and within coverage except a documented opening; exactly three answerable questions; real editable Office files open; deck visually inspected; when requested and authorized, master Doc and destination writes read back and Drive folder contains requested assets; no duplicate rerun; manifest distinguishes created, verified, pending, and failed. Report partial completion honestly.
