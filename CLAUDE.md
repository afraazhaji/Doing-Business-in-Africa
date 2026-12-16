# Doing Business in Africa: BUS 4668 Course Repo

Ivey HBA2, Fall 2026, section 4668-1, Prof. Elie Chrysostome. Case-method course on doing business in weak-institution Africa: 11 Thursday sessions, 7 casebook cases, a group project (Group 6: Agnico Eagle in Ghana) and a closed-book final case exam.
Grading: contribution 30%, small business story 10%, final exam 30%, project 25%, learning report 5%. Dates, grades and next steps live **only** in [STATUS.md](STATUS.md).

Everything an agent can help with is in scope: exam prep, quizzing me, explaining concepts and cases, drafting practice answers, keeping the repo current. This file is a starting point; change it when the way I work changes.

## How to find things (read order)

1. [STATUS.md](STATUS.md): the exam, what is submitted, gaps.
2. The folder's `INDEX.md`: one line per file with a summary.
3. The one file you need. Notes can be as long as they need to be.

| Looking for | Go to |
|---|---|
| The final exam: format, strategy, practice, framework, keywords, recall log | [exam/](exam/INDEX.md) |
| Study docs per session (keywords, my takeaways) | [course/study/](course/study/INDEX.md) |
| Interactive course mind map (rebuild: `python3 mindmap/src/build.py`) | [mindmap/index.html](mindmap/index.html) |
| A session (agenda, readings, key ideas) | [course/sessions/](course/sessions/INDEX.md) |
| A case (facts, lesson, exam use) | [cases/](cases/INDEX.md) |
| A reading, or the casebook page map | [readings/](readings/INDEX.md) |
| An idea (what it is, exam pattern, self-test) | [concepts/](concepts/INDEX.md) |
| A country used in class | [countries/](countries/INDEX.md) |
| The Ghana project, Shell story, learning report | [project/](project/INDEX.md) |
| What I wrote in class myself (Sessions 2, 3, 4, 6) | [course/my-class-notes.md](course/my-class-notes.md) |
| Syllabus rules, weights, assignments | [course/syllabus.md](course/syllabus.md), [course/assignments/](course/assignments/INDEX.md) |
| Past Claude chats and Claude Code sessions | [chats/](chats/INDEX.md) |
| Where every raw source is and what is missing | [context/README.md](context/README.md), [EXPORT-NOTES.md](EXPORT-NOTES.md) |
| Every file, machine-readable | `manifest.json` |

Fastest search: `grep -ril "<term>" course cases readings concepts countries project exam chats`. Search originals through their text siblings in `context/`.

## Layers

- **Notes** (`course/ cases/ readings/ concepts/ countries/ project/ exam/ chats/`): written for agents; edit freely.
- **Sources** (`context/`): raw captures; **never edit them** (except `context/README.md`); put corrections in a note. Every PDF, docx and pptx has a text sibling `<file>.<ext>.md` with `<!-- p.N -->` or slide markers; big texts are split into `<file>.parts/NN-*.md`.
  - `canvas/_raw/`, `claude-project/_raw/` hold the JSON exports. Recordings (`recordings/`) are auto-transcribed: speaker labels and names are unreliable ("Varric" is Barrick, "Trillion" is Trillian).
- **Tools** (`tools/`): `extract.py`, `lint.py`, `build_manifest.py`, `chats_to_md.py` (stdlib).

## Conventions

- Frontmatter on every note: `type` (session, assignment, case, reading, concept, country, project, exam, chat or index), `title`, `summary` (25 words or fewer), `session`, `source`, `updated`.
- Relative markdown links only (no `[[wikilinks]]`); encode spaces as `%20`. Kebab-case file names.
- Dates and grades go in STATUS.md; other files link to it. Mark inferences "(inferred)". Cite a reading or case for every claim in an exam answer.
- Own words, quotes under 15 words. The casebook is licensed for this course: keep the repo private.
- Names only for teammates and their project roles. No phone numbers, emails, tokens or share links (`REDACTED`).

## Workflows

- **Exam prep:** start from [exam/INDEX](exam/INDEX.md). When quizzing, restate the question, answer in lettered points A to D, 4 to 6 lines each, justify, name a reading or case, as the professor asked ([format-and-strategy](exam/format-and-strategy.md)). Practice scenarios are invented; the real case is new.
- **New material** (a reading, slide or recording): put the original under `context/`, run `python3 tools/extract.py`, then write or update the note and concept links, then `python3 tools/lint.py && python3 tools/build_manifest.py`.
- **After class or the exam:** update the session note and [STATUS](STATUS.md).
- **Claude chats:** re-export, then `python3 tools/chats_to_md.py` (summaries live in `tools/chats_meta.json`; Claude Code session notes are hand-written).
- **Before committing:** `lint.py` must report 0 errors. Small plain-English commits; no files over 50 MB; do not push without asking.

## How I like to be helped (learned Dec 2026)

- Content only: no push reminders or filler. Ask before pushing. Quiz with application questions, not reading trivia. Keyword lists flat, my own words first. "Full session N" means print the whole study doc. On a voice call, put the full content in the final message.
- The framework ([cheatsheet](exam/case-analysis-cheatsheet.md)) is updated as sessions are covered; session history in [the Dec 2026 chat note](chats/2026-12-16-claude-code-exam-prep-study-docs-and-mindmap.md).

## Care with the material

- Sessions 1 to 7 (and 11) have no recordings or slides (Sessions 8 to 10 have recordings); those notes come from the Canvas page, readings, cases and chats and say so. Do not invent what the professor said.
- The professor's wording on the exam is in [context/recordings](context/recordings/README.md) (Nov 26). The Nov 5 feedback recording is locked; only the Nov 8 chat records it.
- AI chats in `chats/` are secondary: they contain AI inferences (flagged inside). Verify case facts against the case text.
