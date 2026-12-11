# Export notes

Raw capture (phase A), exported 2026-12-11; the agent-facing notes were added the same day (see README.md). Nothing was changed on Canvas, claude.ai, Wispr Flow or Messages; every call was a read.

## Course

- **Canvas course:** 4668-Doing Business in Africa (section 4668-1), HBA2 2026 Fall, Prof. Elie Chrysostome
- **Canvas course id:** 7155 (learn.ivey.ca). The student is Group 6 (Foster Deighton, Afraaz Haji, Ethan Sullivan, Daniel Chikezie, per the Canvas groups API).
- **claude.ai project:** "Doing Business In Africa" (uuid `01a08b2e-76dd-754d-bf9f-7a9ffb757306`, last updated 2026-10-08)
- **Session Summary tool:** external tool 731 (apps2.ivey.ca), same shape as the DataSci repo. Course Outline is external tool 763 (opened only via the syllabus PDF; the tool itself was not opened).

## Folder paths

| What | Path |
|---|---|
| Canvas API export (one object, one key per endpoint) | `context/canvas/_raw/canvas-export.json` |
| Canvas file manifest (id, name, folder, size, local path) | `context/canvas/_raw/file-manifest.json` |
| Session Summary tool snapshot (page text, 76 links, HTML) | `context/canvas/_raw/session-summary.json` |
| The 10 session detail pages (raw API objects) | `context/canvas/_raw/pages.json` |
| Same pages as HTML and plain text | `context/canvas/pages/<slug>.html` and `.txt` |
| Canvas files, by Canvas folder path | `context/canvas/files/<canvas folder>/<filename>` |
| Student submissions linked from assignments (Group 6 reports, slides) | `context/canvas/deliverables/` |
| PwC "Doing Business in Brazil" report linked from the syllabus page | `context/canvas/files/linked-from-syllabus/` |
| claude.ai project export | `context/claude-project/_raw/claude-project-export.json` |
| Wispr class recordings (full transcripts) | `context/recordings/` (see its README) |
| Group 6 iMessage chat | `context/messages/group-chat-raw.txt` |
| Local final project folder | `context/local/final-project/` |
| Other local files from ~/Downloads | `context/local/Downloads/` |
| Claude Code sessions (user and assistant text only) | `context/claude-code-sessions/` |

Every PDF, docx and pptx has a text sibling `<file>.<ext>.md`, with page or slide markers; texts over 30 KB are split into `<file>.<ext>.parts/NN-*.md`. Made by `python3 tools/extract.py` (69 siblings, 0 errors; the pptx reader was already in `tools/_formats.py`).

## Counts

### Canvas (`canvas-export.json` keys)

| Item | Count |
|---|---|
| course (with syllabus_body, term, total_scores) | 1 |
| tabs | 15 |
| front_page | none (404) |
| modules | 0 |
| pages list endpoint | 404, so `pages` in the export is empty. The 10 session detail pages were fetched one by one by slug (taken from the "Click here to open the full session page" links in Session Summary) and saved separately in `pages.json`. |
| assignments (with submission, overrides) | 5 |
| assignment_groups | 5 |
| rubrics endpoint | 403; no rubric data on the assignments |
| quizzes | 404 |
| announcements (since 2026-01-01) | 7 |
| discussion topics | 0 |
| calendar events | 12 (11 sessions plus the final exam) |
| assignment events | 5 |
| enrollment (self) | 1; no scores are visible to the student |
| groups in this course | 7 (Group 1 to Group 7), with members |
| folders | 17 |
| folder file listings and `/courses/7155/files` | 403 for all 17 folders and the course |
| external tools in nav tabs (name and URL) | 6: Session Summary, Course Evaluations, Office 365, NameCoach, Lucid (Whiteboard), Course Outline |
| external tools visible via API (`external_tools_available`) | 46 (account-level, name and URL only) |
| files linked from syllabus, assignments, calendar | 14 unique |
| files linked from the Session Summary tool | 27 unique |
| **total Canvas files in the manifest** | **41 downloaded, 0 failed, 0 skipped for size** (largest 10 MB; 31 non-text files in `files/` plus 10 in `deliverables/` and `linked-from-syllabus/`) |

The `my_groups` key also lists the student's groups in other courses; ignore entries whose `course_id` is not 7155.

Files by Canvas folder: Session 1 (5 readings), Session 2 (1), Session 3 (3), Session 4 (1), Session 6 (3), Session 7 (3), Session 8 (3), Session 9 (1), Ivey Publishing (8: the casebook plus 7 separate case PDFs), the syllabus PDF, and the PwC Brazil report (two identical copies, ids 995835 and 995836). Session 5 and Session 10 have no readings, and Session 11 (Dec 3) has no detail page.

### Canvas assignments (all submission data as returned; no scores visible)

| Assignment | Due (UTC) | Submitted (UTC) |
|---|---|---|
| Submit Group Names | 2026-09-12 03:59 | shows unsubmitted in the API (the chat says the names were sent) |
| Group Project: 1st Draft (not graded, feedback only) | 2026-10-02 03:59 | 2026-10-02 03:52 |
| Small Business Story Presentation | 2026-11-12 04:59 | 2026-11-11 04:18 |
| Final Draft of Group Project | 2026-11-19 04:59 | 2026-11-19 04:14 |
| Learning Report and Presentation | 2026-11-26 04:59 | 2026-11-24 21:32 |

### Final exam (Canvas calendar)

- Calendar event "4668 Final Exam", id 1402153: 2026-12-16 18:00 to 21:00 UTC, which is **1:00 pm to 4:00 pm Eastern (Wednesday Dec 16)**. Description: "Room Assignments will be provided the day before the exam". No location field.
- The syllabus PDF (page 3 and page 27) says only "Date of Final Exam: To be determined by HBA2 Program Administration". Grade weights in the syllabus: class contribution 30%, small business story presentation 10%, final exam 30%, group project 25% (presentation 15 points, final report 10), learning report 5%.
- Format (from the Nov 26 recording, see `context/recordings/`): one new case written by the professor, six questions at 5 points each, closed book, typed.

### claude.ai project

| Item | Count |
|---|---|
| project metadata | 1; custom instructions (`prompt_template`) are empty |
| knowledge docs | 0 (so `context/claude-project/knowledge/` is not created) |
| uploaded project files | 0 |
| project memory | memory endpoint returned empty (the `/memory` path 404s, the fallback returned an empty memory object) |
| conversations (full message trees) | 13 (396 messages), Sep 10 to Nov 26 |

### Wispr Flow

Searched by query "Africa" and by a date sweep of 2026-09-01 to 2026-12-11 (22 meetings in the window; the rest are Datasci, Negotiations, MAC and pitch-deck meetings, ignored).

| Meeting | Status |
|---|---|
| 2026-11-12 Risks of Doing Business in Africa (Session 8) | captured, 99,403 characters |
| 2026-11-19 CSR in African Mining (Session 9) | captured, 96,372 characters |
| 2026-11-26 Exam briefing and learning reports (Session 10) | captured, 152,378 characters |
| 2026-11-05 "Ghana Market Entry Analysis" (id 39430ffd-d22f-49f2-b813-e7aeafb8a1f5, 11:12 to 11:32 Eastern) | **history-locked, content withheld.** Wispr's notice, word for word: "Older than the 30 days of history on your plan. A plan with full history unlocks it." |

Also history-locked and not course meetings: two Nov 3 meetings (a historic preservation talk and an untitled 8-minute one).

Excluded on purpose: the 2026-12-08 "Case Assignment Collaboration" meeting, which is about a different course's team case (transfer pricing).

Wispr has nothing for Sessions 1-7 or 11. Transcripts were assembled from `get_meeting` pages of 40,000 characters and joined unedited.

### iMessage

- Chat "Business in Africa" (Messages chat ROWID 371), 532 timestamped messages, 2026-09-10 to 2026-11-27 (the file has more lines because some messages span lines).
- The three phone numbers were replaced with names (Ethan Sullivan, Daniel Chikezie, Foster Deighton). The only other change: two Microsoft sharing tokens (`share=`) in OneDrive links were replaced with REDACTED.
- Attachments: 16 listed in-line, all link-preview payloads (13) or screenshots (3 PNG). No decks or documents were attached, so nothing was copied to `context/messages/attachments/` (folder not created). Links to Google Docs and OneDrive are kept as text only; their content was not fetched.
- The second chat (ROWID 384, 1 message) was ignored, as planned.

### Local files

- `context/local/final-project/` (copy of `~/Documents/HBA2/Doing Business in Africa/Final Project/`, minus `.claude/settings.local.json`): HANDOFF.md, research_notes.md, sections_2-4_draft.md, sections_2-4_draft_my-voice.md, report.docx and previews, presentation.pptx and preview, Slides_Final, Suggested_Changes, slides, the 1st-draft PDFs.
- `context/local/Downloads/` (9 files from `~/Downloads`, not already in Canvas): Agnico Eagle in Ghana.pptx, Agnico_Eagle_Ghana_Group6_1.pptx, _Main.pptx, _V3_1.pptx and .pdf, _Report_Tracked_Changes.docx, "Group 6 - Learning Report.pdf", "Group 6 - Learning Report Presentation.pdf" (the Nov 26 versions, which differ in size from the Canvas copies), "Small Buisness Presentation - Group 6 .pdf".
- Not copied because identical (same checksum) to a Canvas or final-project file: Agnico_Eagle_Ghana_Group6_slides.pptx, _Slides_Suggested_Changes.pptx, Group6_Small_Business_Story_Report.pdf, and the Session 1/3/4 readings, JTD and McKinsey case PDFs.
- Not copied because they belong to other courses: "Final Group Report.pdf" (BUS 4624 Transfer Pricing at Timken), "Class Slides 1 - Aids in Africa.pdf" and "IP_702049 Life Death and Property Rights...AIDS in Africa" (Africa in the title, but not on any Session page; likely another course), "Interim Feedback-student view.docx" (a generic Learn guide, no mention of this course), and every other `IP_*` case.
- Nothing relevant was found on `~/Desktop`.

### Claude Code sessions (2)

`context/claude-code-sessions/2026-10-01-group-project-first-draft-feedback.md` (85 messages) and `2026-10-01-sections-2-4-in-my-voice.md` (53 messages). Text turns only.

## Failed / skipped

| Item | Why |
|---|---|
| Canvas files API, folder listings, rubrics | 403 (as in DataSci); files were resolved one by one from links instead |
| Canvas pages list, front page, quizzes | 404 |
| Wispr Nov 5 meeting | history-locked, see above |
| Recordings for Sessions 1-7 and 11 | do not exist in Wispr |
| Session 11 (Dec 3) | no Session Summary page and no recording; the calendar lists the session |
| Course Outline external tool 763 | not opened; the syllabus PDF (Nov 12 version) was captured instead |
| PwC Brazil PDFs: OCR | skipped by extract.py (173 pages each, over its 150-page OCR limit); they have a text layer, so the text siblings exist |
| Claude project knowledge and files | none exist |
| Downloads from `apps2.ivey.ca` | the browser would not save Blob downloads on that host; the Session Summary snapshot was passed through `window.name` to a learn.ivey.ca tab and saved from there |
| Files over 50 MB | none |

## Redaction

`verifier=` and similar tokens: 58 occurrences replaced with `verifier=REDACTED` (Canvas file URLs also end in `?REDACTED` in the manifest); two OneDrive `share=` tokens replaced with REDACTED; no phone numbers remain in the repo.
