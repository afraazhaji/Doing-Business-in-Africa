# Professor feedback slide revisions: transcript part 5

Parent: [2026-11-19-professor-feedback-slide-revisions.md](../2026-11-19-professor-feedback-slide-revisions.md)

### Claude (2026-11-19 02:07)

I'll pull the current versions of both files from SharePoint, then check the slides against the report, the professor's feedback and the assignment instructions.

The page-text tool stops at 50,000 characters, so I'll pull the file in 48,000-character chunks:

The fingerprints are ready. Now I'll compare them against the live files in the browser:

Simpler and cheaper: the browser returns its fingerprints and I compare them here.

The deck opened in edit mode, so I'll only move between slides using the thumbnail list and take zoomed screenshots. Nothing will be changed.

Slide 18 looks wrong here: the background photo stops short and "Questions?" is cut off on the left. Taking a full screenshot to check:

Most of the professor's feedback is now addressed in both files. A few things still need doing, starting with a deadline.

**Check first: the Learn deadline.** The assignment says the electronic copy goes on Learn 24 hours before class, with the printed copy handed in at the start of class. With the final draft due tomorrow, Nov 19, the Learn upload was due today. If your group hasn't uploaded the report and the slides, do it now. Each person also has to submit peer-contribution grades for the others.

**Must fix**
- **Report references:** some still list the news outlet where the author should be. That's the exact mistake he pointed out, and he used "Ghana Business News" as his example.
  - The ones to check: Ghana Business News (2026), Citi Newsroom (2026, the cedi article), TRT Afrika (2026), Graphic Online (2026, the levy article), Mining Technology (2025), and Reuters (2026a, 2026b).
  - Open each article. If it has a byline, put the author first, the way Addae, Otchere and Zurek already are. If there's genuinely no byline, the outlet name is fine.
  - Those sites are blocked from my side, so I couldn't check the bylines myself.
- **Slide 11 overlap:** in PowerPoint, the second title line ("profit repatriation") sits right on top of the black and yellow bar. Move the bar down slightly or shorten the title.
- **Small fonts, his direct complaint:** the smallest text is on slide 11, where the labels are 9.5–10pt. On slide 10, the five process steps are 10–11pt and the "Update" note is 10.5pt. I'd raise these to at least 12pt.

**Should fix**
- **Fonts that don't match the rest:** slide 11 uses Georgia, the cover subtitle uses Arial, and "Questions?" uses Montserrat. Everything else is Garamond.
- **Slides 4 and 5:** they use the same layout, but someone moved slide 4's content up, so the two no longer line up when you click between them.
- **Class readings on slide 15:** Amankwah-Amoah, Fernández Vidal and Lin/Beamish are cited on the slide but missing from the report's references. Adding them to the report fixes the mismatch and also helps with "application of class concepts" in the grading criteria.
- **Slide facts the report doesn't contain:** you chose to keep these, so just be ready to explain them if asked:
  - the ~57–60% state take (slides 11 and 15)
  - 80% land held by stools and families, and 13% unemployment (slide 7)
  - the 2 deep-water ports (slide 6)
  - "up from 2.9% in 2023", now credited to Zurek, which I couldn't verify (slide 5)
  - cultural distance "low", where the report says "low–moderate" (slide 6)
- **Report table of contents:** the page numbers are typed in by hand. My estimate matches them, but I couldn't see the real page breaks. Scroll through in Word once and confirm each heading is on the page listed.

**Already done**
- **Report:**
  - executive summary in prose with two subheadings
  - table of contents with dot leaders and page numbers
  - background on Ghana
  - PESTEL, then CAGE, then other components
  - Five Forces, then other components, with an overall "moderately unattractive" verdict
  - all tables moved to exhibits
  - no entry modes
  - recommendation with four reasons, then risks and mitigations
  - references show the year only
  - Ivey and Agnico logos on the title page
  - formatting meets the rules: Times New Roman 12, 1-inch margins, single spacing, about 11 pages of body text, under the 15-page limit
- **Slides:**
  - Ivey logo, readable "Group 6", "Fall 2026 (November 19, 2026)" and the university name on the cover
  - a clear agenda as slide 2
  - risk ratings and gold figures match the report
  - slide numbers are correct

**For the presentation**
- **Timing:** you have 18 content slides for 10 minutes, about 35 seconds each, so time a full run-through.
- **Speaker notes:** only slide 1 has them.
- **Logistics:** two presenters, professional attire.

I can fix slide 11's overlap, the small fonts and the mismatched fonts in a copy of the deck for you to upload, without touching anything else.

> [tools used: TaskCreate x3, TaskUpdate x5, mcp__claude-in-chrome__navigate x3, mcp__claude-in-chrome__javascript_tool x12, mcp__claude-in-chrome__get_page_text x6, Bash x5, Read, ToolSearch x2, mcp__remote-devices__get_device_info, mcp__remote-devices__device_list_dir, mcp__claude-in-chrome__browser_batch x6, mcp__claude-in-chrome__tabs_close_mcp x2, WebFetch x7]

### Afraaz (2026-11-19 02:18)

i fixed teh overlap on slide 11. you fix the font sizes. dont worry about sldie 4 and 5. add the reading from class. you should be able to physically see the page numbers, and the page breaks. fix the toc if needed. fix the report references using the instructions you gave.

### Claude (2026-11-19 02:25)

I'll do all four. Here's the plan:

- **Slides:** raise the small font sizes.
- **References:** look up the real bylines for the outlet-only references and fix them.
- **Class readings:** add them to the report, with one in-text citation so they aren't orphaned in the reference list.
- **Table of contents:** render the report to check the actual page breaks, and correct the TOC if anything has moved.

I'll edit the live files on SharePoint directly. SharePoint keeps version history, so the current versions stay recoverable.

Citi Newsroom: the article is by **Nii Larte Lartey**.

TRT Afrika is ambiguous so far: the page shows both "TRT Afrika and agencies" and "By Zeynep Conkar", and the second may belong to a related story. I'll come back to it.

Mining Technology: the article is by **Robert Sailo**.

Engineering News credits the article to Reuters with no individual reporter; Sheila Barradas is the site's editor. So "Reuters (2026b)" is already correct as the author.

Ghana Business News: the article is by **Emmanuel K. Dogbevi**. Last one, Graphic Online:

Graphic Online: the article is by **Nana Konadu Agyeman**. Finally, the class article's issue number, since the professor wants volume, issue and pages:

Wrong guess on the trigger: what forces the save is text over 50,000 characters, not the escaping. I'll put the padding after the data, so the truncation at 50,000 only cuts padding:

Saved to a file this time. Pulling the remaining chunks the same way:

The last chunk was shorter, so it fell under the limit and came back inline. I'll re-send it with extra padding so it saves to a file:

Got the report intact: 116,099 bytes, every internal file passes its checksum. Now I'll read the review comments and render it to see the real page breaks:

> [tools used: TaskCreate x3, TaskUpdate x3, mcp__claude-in-chrome__navigate x11, Bash x7, mcp__claude-in-chrome__browser_batch, mcp__claude-in-chrome__javascript_tool x18, mcp__claude-in-chrome__tabs_close_mcp, WebSearch, mcp__claude-in-chrome__get_page_text x7, Read x2]

### Afraaz (2026-11-19 02:25)

i gave you the report and slides in the other tabs

### Claude (2026-11-19 02:42)

You've opened them in Chrome for me. I'll check which tabs I can see.

Word says "Page 1 of 14", but my render has 22 pages. Word Online may still be laying out the document, so I'll jump to the end and check again:

Uploaded as a separate copy. Opening it in Word Online to check the real page breaks:

Saved. Now I'll reopen it to check the TOC and page numbers:

> [tools used: mcp__claude-in-chrome__tabs_context_mcp, mcp__claude-in-chrome__computer x4, mcp__claude-in-chrome__browser_batch x14, Bash x18, mcp__claude_ai__conversation_search, ToolSearch, mcp__claude-in-chrome__javascript_tool x8, Read, mcp__claude-in-chrome__tabs_create_mcp x2, mcp__claude-in-chrome__navigate x2, mcp__claude-in-chrome__tabs_close_mcp]

### Afraaz (2026-11-19 02:42)

What’s going on
