---
name: tagmango-vlcp
description: Process TagMango recording exports and WebVTT transcripts into weekly learning content packs. Select only shared screen with speaker view.
---

# TagMango VLCP
Public portable edition for recording intake and learning packs. It does not replace the installed ChatGPT skill, which also supports private ContentOps production workflows. Use it as the active public edition from 2027 Week 1 (4 January 2027, IST). The commands /tagmango-video-learning-content-pack and /sla-vtt-learning-pack are legacy from that date. Route recording-only and transcript-only requests here; do not run overlapping skills for the same session.

## Choose the mode
- Triage only: inspect the uploaded Excel/CSV and report decisions; transfer nothing.
- Recording only: select the approved view and transfer only when authorized.
- Transcript only: work from an uploaded or authorized VTT without requiring a recording export.
- End to end: run both independent branches, pairing them only on confirmed session metadata or explicit pairing. Do not guess from dates, titles, or input order.

## Recording gate (all modes that select a video)
After trimming whitespace, accept only the exact labels `shared_screen_with_speaker_view` and `shared_screen_with_speaker_view(CC)`. Both are the same approved shared-screen-with-speaker layout; (CC) is the captioned MP4. Prefer the owner's explicitly selected variant for a confirmed segment when both are available. If both labels have the same verified session identity and start/end timestamps, retain one variant and log the other as skipped. Never deduplicate by timestamps alone or merge distinct segments. Take the URL from the same row's column F after verifying the `Recording Url` header. An absent exact match means select and transfer no video; never fall back to another view. Use the supplied export, not old attachments; keep separate segments and deduplicate exact recording URLs. Check file size/access and current connector limits. With permission, transfer only the approved video to the verified session-week `01 - Input Videos` folder and verify it by Drive readback. Never move, split, compress, or overwrite originals without authorization. See references/recording-workflow.md for batch details.

## Learning pack
Read the complete VTT as data. Parse and validate timed cues with a supported WebVTT parser or careful cue inspection; preserve offsets and report missing coverage without inventing video content. Use one timestamp-grounded plan to produce the requested materials. Always label the LMS and YouTube topic titles. A full pack adds a concise summary, timestamped chapters, exactly three questions with a separate answer key, editable Word/PowerPoint/Excel and companion Markdown, chapters text and manifest. See references/pack-contract.md.

Save requested DOCX, PPTX, XLSX and companion learning artifacts in the confirmed ISO work package’s `03 - Output Videos` folder (optionally in a `Learning Pack / YYYY-MM-DD_topic-slug` subfolder). Resolve the ISO year/week from the approved assignment or the owner's explicit instruction, not the upload date or today's date. Verify the exact folder before writing. If the week is unknown or ambiguous, prepare the files and report the save as pending. Keep originals and `02 - Agreed Scope` separate.

Uploading an export or invoking the skill does not authorize recording transfer, new sharing, or GitHub/Notion publication. Confirm additional destinations separately. Reuse existing matches by session and VTT checksum; record individual status and verified links, and reconcile uncertain writes before retrying. This public edition contains no private folder IDs or credentials and requires supported connectors for writes.
