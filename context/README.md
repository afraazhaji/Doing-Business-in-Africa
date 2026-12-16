# Context: source map and gaps

Raw captures from 2026-12-11 (read-only; see [EXPORT-NOTES](../EXPORT-NOTES.md) for how and counts). Every PDF, docx and pptx has a text sibling `<file>.<ext>.md`; large ones are split into `.parts/`. Never edit files here except this README.

## Source map

| Path | What | Used by |
|---|---|---|
| `canvas/_raw/canvas-export.json` | course, tabs, assignments, announcements (7), calendar (11 sessions plus exam), groups | [STATUS](../STATUS.md), [assignments](../course/assignments/INDEX.md) |
| `canvas/_raw/session-summary.json`, `pages.json`, `canvas/pages/` | Session Summary tool snapshot; the 10 session pages (html and txt) | [sessions](../course/sessions/INDEX.md) |
| `canvas/files/course files/SYLLABUS ...pdf` | syllabus (Nov 12 version, 27 pages) | [syllabus](../course/syllabus.md) |
| `canvas/files/course files/Session N/` | per-session readings (Sessions 1, 2, 3, 4, 6, 7, 8, 9) | [readings](../readings/INDEX.md) |
| `my-notes/` | my handwritten class notes (Goodnotes PDF, 5 pages) for Sessions 2, 3, 4 and 6, with a hand-checked transcription | [my class notes](../course/my-class-notes.md) |
| `canvas/files/course files/Ivey Publishing/` | casebook (97 pp.) and 7 separate case PDFs | [cases](../cases/INDEX.md) |
| `canvas/files/linked-from-syllabus/` | PwC "Doing Business in Brazil" (2 identical copies, 173 pages) | [final draft note](../course/assignments/group-project-final-draft.md) |
| `canvas/deliverables/` | Group 6 submissions: reports, slides, small business story, learning report | [project](../project/INDEX.md) |
| `recordings/` | Wispr class recordings of Nov 12, 19, 26 | [sessions 8-10](../course/sessions/INDEX.md), [exam](../exam/INDEX.md) |
| `messages/group-chat-raw.txt` | Group 6 iMessage chat, Sep 10 to Nov 27 (names, no phone numbers) | [peer-takeaways](../exam/peer-takeaways.md) |
| `claude-project/_raw/claude-project-export.json` | claude.ai project, 13 conversations | [chats](../chats/INDEX.md) |
| `claude-code-sessions/` | two Oct 1 sessions and the Dec 2026 exam-prep session (text only) | [chats](../chats/INDEX.md) |
| `local/final-project/`, `local/Downloads/` | working files (HANDOFF, research notes, report and deck versions) | [project](../project/INDEX.md) |

## Gaps (what does not exist or could not be read)

- **No recordings** for Sessions 1 to 7 (Sep 10 to Nov 5) or Session 11 (Dec 3). Wispr's 30-day history limit may explain some. **Nov 5 recording** (11:12 to 11:32 am, "Ghana Market Entry Analysis"; id in [recordings/README](recordings/README.md)) is locked ("Older than the 30 days of history on your plan"). It is probably the professor's feedback to Group 6, per a Nov 8 chat.
- **No slides or lecture notes** exist for any session: no class slides were on Canvas.
- **No grades** are visible on Canvas; class contribution value not captured.
- **Canvas blocks** the files API (403) and pages list (404); files were resolved one by one from links. Rubrics 403, quizzes 404.
- **Not captured readings:** Stanford Seed interview (Session 1), McKinsey "How to Win in Africa" and Workforce Africa guide (Session 7), Henisz Wharton piece (Session 8), the Session 1 video.
- **Group chat** has no attachments (only link previews); linked Google and OneDrive documents were not fetched.
- **Syllabus** says the final exam date is set by administration; the date comes from the Canvas calendar event.
- **Recording quality:** speaker labels and names are wrong in places; the professor is mostly "Speaker 1" but not always.

Transcript tools: `tools/extract.py` (text siblings), `tools/chats_to_md.py` (claude.ai export).
