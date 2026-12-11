# Risks of doing business in Africa: transcript part 13

Parent: [2026-11-05-risks-of-doing-business-in-africa.md](../2026-11-05-risks-of-doing-business-in-africa.md)

### Claude (2026-11-08 20:35)

> [tool: mcp__claude-in-chrome__browser_batch] Performed browser actions {"actions": [{"name": "computer", "input": {"tabId": 144932601, "action": "triple_click", "coordinate": [335, 660], "action_summary": "Selects the Group 6 line"}}, {"name": "computer", "input": {"tabId": 144932601, "action": "left_click", "coordinate": [543, 90], "action_summary": "Opens the font colour menu"}}, {"name": "computer", "input": {"tabId": 144932601, "action": "wait", "duration": 1}}, {"name": "computer", "input": {"scale": 0.6, "tabId": 144932601, "action": "screenshot"}}]}

> [tool result: mcp__claude-in-chrome__browser_batch]
> [computer:triple_click] Triple-clicked at (335, 660)
> [computer:left_click] Clicked at (543, 90)
> [computer:wait] Waited for 1 second
> [computer:screenshot] Successfully captured screenshot (672x647, jpeg) - ID: ss_1960wen1u — 0.6-scale view; coordinate frame: 1120x1078.
>
>
>
> Tab Context:
> - Executed on tabId: 144932601
> - Available tabs:
>   • tabId 144932601: "Small Buisness Presentation - Group 6 .pptx" ("https://iveyca-my.sharepoint.com/:p:/g/personal/esullivan_hba2027_ivey_ca/cQre8CwcG2thSbWzfTbXAaUpEgUCXjKI1pBtt0QC8V3rsbdyxw?e=REDACTED&nav=&sharingS3=true&fromShare=true")

> [tool: mcp__claude-in-chrome__browser_batch] Performed browser actions {"actions": [{"name": "computer", "input": {"tabId": 144932601, "action": "hover", "coordinate": [543, 150]}}, {"name": "computer", "input": {"tabId": 144932601, "action": "wait", "duration": 1}}, {"name": "computer", "input": {"scale": 0.6, "tabId": 144932601, "action": "zoom", "region": [520, 130, 760, 200]}}]}

> [tool result: mcp__claude-in-chrome__browser_batch]
> [computer:hover] Hovered at (543, 150)
> [computer:wait] Waited for 1 second
> [computer:zoom] Successfully captured zoomed screenshot of region (520,130) to (760,200) - 164x48 pixels
>
>
>
> Tab Context:
> - Executed on tabId: 144932601
> - Available tabs:
>   • tabId 144932601: "Small Buisness Presentation - Group 6 .pptx" ("https://iveyca-my.sharepoint.com/:p:/g/personal/esullivan_hba2027_ivey_ca/cQre8CwcG2thSbWzfTbXAaUpEgUCXjKI1pBtt0QC8V3rsbdyxw?e=REDACTED&nav=&sharingS3=true&fromShare=true")

> [tool: mcp__claude-in-chrome__browser_batch] Performed browser actions {"actions": [{"name": "computer", "input": {"tabId": 144932601, "action": "left_click", "coordinate": [543, 150], "action_summary": "Sets Group 6 text to white"}}, {"name": "computer", "input": {"tabId": 144932601, "action": "wait", "duration": 1}}, {"name": "computer", "input": {"tabId": 144932601, "action": "left_click", "coordinate": [670, 900], "action_summary": "Clicks empty canvas to deselect"}}, {"name": "computer", "input": {"tabId": 144932601, "action": "wait", "duration": 1}}, {"name": "computer", "input": {"scale": 0.7, "tabId": 144932601, "action": "zoom", "region": [250, 620, 1092

[truncated: 10 more characters omitted]

> [tool result: mcp__claude-in-chrome__browser_batch]
> [computer:left_click] Clicked at (543, 150)
> [computer:wait] Waited for 1 second
> [computer:left_click] Clicked at (670, 900)
> [computer:wait] Waited for 1 second
> [computer:zoom] Successfully captured zoomed screenshot of region (250,620) to (1092,773) - 674x122 pixels
>
>
>
> Tab Context:
> - Executed on tabId: 144932601
> - Available tabs:
>   • tabId 144932601: "Small Buisness Presentation - Group 6 .pptx" ("https://iveyca-my.sharepoint.com/:p:/g/personal/esullivan_hba2027_ivey_ca/cQre8CwcG2thSbWzfTbXAaUpEgUCXjKI1pBtt0QC8V3rsbdyxw?e=REDACTED&nav=&sharingS3=true&fromShare=true")

"Group 6" is back to white. It still stands out on its size and bold weight (22pt, bold), so the group number stays easy to find without a colour accent. Everything else on the cover is unchanged.

### Afraaz (2026-11-08 20:35)

is that order of the lines good? should they be reordered

### Claude (2026-11-08 20:36)

The current order works. It reads in the order the audience needs it:

1. **What it's about:** Shell in Nigeria, then the subtitle.
2. **Who's presenting:** Group 6, then the names.
3. **Where and when:** the course, semester and date.

That's also the order of importance, which is why the sizes step down line by line. Reordering wouldn't improve it much.

**One optional tweak:** some decks put the course as a small line above the title, like "Doing Business in Africa (4668) · Small Business Story," so the context comes first. The bottom block would then be just Group 6, the names, and "Fall (2026) · November 12, 2026." It's slightly more polished, but it puts another line next to the Shell logo, so I'd only do it if you want the bottom block shorter.

**One thing that's now missing:** "Small Business Story" (the assignment name) isn't on the cover anymore. It's worth adding back to the course line ("Doing Business in Africa (4668) · Small Business Story · Fall (2026) · November 12, 2026") so the professor knows instantly which assignment this is. It still fits on one line at 14pt.

### Afraaz (2026-11-08 20:38)

design an agenda here, then build it there

### Claude (2026-11-08 20:39)

I'll design the agenda in your style as a local file first, show you, then put it into the shared deck after the cover.

> [tool: Write] Created a file {"content": "const path = require(\"path\");\nconst pptxgen = require(\"pptxgenjs\");\nconst React = require(\"react\");\nconst ReactDOMServer = require(\"react-dom/server\");\nconst sharp = require(\"sharp\");\nconst pi = require(\"react-icons/pi\");\nconst { applyTheme } = require(process.env.SKILL_DIR + \"/scripts/apply_theme.js\");\n\nconst OUT = path.join(__dirname, \"Shell_Agenda_Slide.pptx\");\n\nconst HEX = {\n  ink: \"231F20\", paper: \"FBFAF8\", white: \"FFFFFF\", slate: \"55504C\",\n  red: \"B3121A\", card: \"EEEAE4\", tile: \"F6E4E2\", mist: \"B8B0A8\",\n  fog: \"D6D0C9\", grey: \"

[truncated: 4464 more characters omitted]

> [tool result: Write]
> File created successfully at: /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/build_agenda.js (file state is current in your context — no need to Read it back)

> [tool: Bash] Ran a command {"command": "cd /tmp && node -e \"const pi=require('react-icons/pi');['PiListNumbersBold','PiUserBold','PiUsersThreeBold'].forEach(n=>console.log(n,!!pi[n]))\"; S=/root/.claude/skills/synced/2fc563ca-eecb-4d1c-9b34-557b50a91d52_b2b5e710-7020-4d56-aeb8-a34e6a92d974/pptx; D=/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx; cd $D && SKILL_DIR=$S node build_agenda.js && python $S/scripts/office/validate.py Shell_Agenda_Slide.pptx && python $S/scripts/office/soffice.py --headless --convert-to pdf Shell_Agenda_Slide.pptx >/dev/null 2>&1; rm -f agenda-*.jpg; pdftoppm -j

[truncated: 133 more characters omitted]

> [tool result: Bash]
> PiListNumbersBold true
> PiUserBold true
> PiUsersThreeBold true
> wrote /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/Shell_Agenda_Slide.pptx
> All validations PASSED!
> /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/agenda-1.jpg
> Shell cwd was reset to /home/claude

> [tool: Read] Read a file {"file_path": "/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/agenda-1.jpg"}

> [tool result: Read]

Two descriptions wrap to a second line. Shortening them and giving the rows a bit more room to fill the slide.

> [tool: Bash] Ran a command {"command": "D=/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx; cd $D && python3 - <<'EOF'\np='build_agenda.js'; s=open(p).read()\nrep=[('const ROW_Y = 2.0, ROW_H = 0.8, ROW_GAP = 0.13;','const ROW_Y = 2.0, ROW_H = 0.86, ROW_GAP = 0.15;'),\n('desc: \"How a decade-long pollution dispute reached the UK courts\"','desc: \"How a decade-long dispute reached the UK courts\"'),\n('desc: \"Four risks the case exposes for firms operating in Africa\"','desc: \"Four risks the case exposes for firms in Africa\"')]\nfor a,b in rep:\n    assert a in s, a; s=s.replace(a,b)\nop

[truncated: 529 more characters omitted]

> [tool result: Bash]
> ok
> wrote /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/Shell_Agenda_Slide.pptx
> All validations PASSED!
> /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/agenda-1.jpg
> Shell cwd was reset to /home/claude

> [tool: Read] Read a file {"file_path": "/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/agenda-1.jpg"}

> [tool result: Read]

> [tool: SendUserFile] Shared files {"caption": "Agenda slide: preview and PowerPoint file", "files": ["/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/agenda-1.jpg", "/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/Shell_Agenda_Slide.pptx"], "status": "normal"}

> [tool result: SendUserFile]
> 2 files delivered to user.
>   /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/agenda-1.jpg → file_uuid: 35423566-fd97-4a6a-a4b0-26cf7e2a2f8a
>   /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/Shell_Agenda_Slide.pptx → file_uuid: 4533b9ef-cf83-46f7-aff0-49d76e3a31d3
> Each file shows as a card whose position relative to your text depends on the app the user is reading in, so refer to a file by its name, never as above or below.

The agenda is designed (agenda-1.jpg is the preview). It's built the way the professor asked: a clearly numbered list the audience can't miss.

- **The same header as your slides:** a blush tile with a numbered-list icon, a red "AGENDA" eyebrow and "What we'll cover" in Cambria.
- **Five warm-grey rows,** each with a big red serif number (01–05), the section name in bold, a one-line description, and the presenter's name on the right.
- **It follows the deck's order:** Foster's context, your ruling slides, Ethan's risks, Daniel's lessons and Ubuntu, then Questions for everyone.
- **Large text:** 22pt section names and 16pt descriptions.

**To put it in the shared deck,** I need the same upload step as last time. Drag Shell_Agenda_Slide.pptx into your OneDrive "My files" and reply "done." I'll then copy it in as Slide 2, right after the cover, keeping its formatting.

The "Lessons and Ubuntu" description is my guess at Daniel's section, since that slide is still empty in the deck, so check the wording with him.

### Afraaz (2026-11-08 20:42)

remove the names because foster and i are going to be presenting. remove "what well cover". remove the descriptions as well

### Claude (2026-11-08 20:43)

> [tool: Read] Read a file {"file_path": "/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/build_agenda.js", "limit": 60, "offset": 50}

> [tool result: Read]
> 50	  pres.title = "Shell in Nigeria: Agenda";
> 51	  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
> 52	  const C = pres.SchemeColor;
> 53	
> 54	  pres.defineSlideMaster({
> 55	    title: "Agenda",
> 56	    background: { color: C.background2 },
> 57	    objects: [
> 58	      { placeholder: { options: { name: "eyebrow", type: "body", x: 1.889, y: 0.80, w: 9.5, h: 0.34,
> 59	          fontSize: 15, bold: true, color: C.accent1, charSpacing: 1.5, margin: 0, valign: "bottom", align: "left" }, text: "" } },
> 60	      { placeholder: { options: { name: "title", type: "title", x: 1.889, y: 1.14, w: 10.5, h: 0.62,
> 61	          fontSize: 40, bold: true, color: C.text1, margin: 0, valign: "top", align: "left" }, text: "" } },
> 62	    ],
> 63	  });
> 64	
> 65	  const headIcon = await icon(pi.PiListNumbersBold, HEX.red);
> 66	  const personIcon = await icon(pi.PiUserBold, HEX.grey);
> 67	  const groupIcon = await icon(pi.PiUsersThreeBold, HEX.grey);
> 68	
> 69	  pres.addSection({ title: "Agenda" });
> 70	  const slide = pres.addSlide({ masterName: "Agenda", sectionTitle: "Agenda" });
> 71	  slide.addText("AGENDA", { placeholder: "eyebrow" });
> 72	  slide.addText("What we’ll cover", { placeholder: "title" });
> 73	
> 74	  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: L, y: 0.833, w: 0.86, h: 0.86,
> 75	    fill: { color: C.accent3 }, line: { type: "none" }, rectRadius: 0.18, objectName: "Topic tile" });
> 76	  slide.addImage({ data: headIcon, x: L + 0.18, y: 0.833 + 0.18, w: 0.5, h: 0.5,
> 77	 
>
> [truncated: 1483 more characters omitted]

> [tool: Edit] Edited a file {"file_path": "/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/build_agenda.js", "new_string": "      { placeholder: { options: { name: \"title\", type: \"title\", x: 1.889, y: 0.833, w: 10.5, h: 0.86,\n          fontSize: 40, bold: true, color: C.text1, margin: 0, valign: \"middle\", align: \"left\" }, text: \"\" } },\n    ],\n  });\n\n  const headIcon = await icon(pi.PiListNumbersBold, HEX.red);\n\n  pres.addSection({ title: \"Agenda\" });\n  const slide = pres.addSlide({ masterName: \"Agenda\", sectionTitle: \"Agenda\" });\n  slide.addText(\"Agenda\", { place

[truncated: 990 more characters omitted]

> [tool result: Edit]
> The file /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/build_agenda.js has been updated successfully.

> [tool: Edit] Edited a file {"file_path": "/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/build_agenda.js", "new_string": "    slide.addText(it.title, { x: L + 1.25, y, w: W - 1.5, h: ROW_H,\n      fontSize: 26, bold: true, color: C.text1, margin: 0, valign: \"middle\", isTextBox: true });\n  });", "old_string": "    slide.addText(it.title, { x: L + 1.25, y, w: 3.6, h: ROW_H,\n      fontSize: 22, bold: true, color: C.text1, margin: 0, valign: \"middle\", isTextBox: true });\n\n    // Description\n    slide.addText(it.desc, { x: L + 4.9, y, w: 4.6, h: ROW_H,\n      fontSize: 16, color: C.t

[truncated: 470 more characters omitted]

> [tool result: Edit]
> The file /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/build_agenda.js has been updated successfully.

> [tool: Bash] Ran a command {"command": "S=/root/.claude/skills/synced/2fc563ca-eecb-4d1c-9b34-557b50a91d52_b2b5e710-7020-4d56-aeb8-a34e6a92d974/pptx; D=/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx; cd $D && SKILL_DIR=$S node build_agenda.js && python $S/scripts/office/validate.py Shell_Agenda_Slide.pptx && python $S/scripts/office/soffice.py --headless --convert-to pdf Shell_Agenda_Slide.pptx >/dev/null 2>&1; rm -f agenda-*.jpg; pdftoppm -jpeg -r 100 Shell_Agenda_Slide.pdf agenda; ls -1 \"$PWD\"/agenda-*.jpg", "description": "Rebuild the simplified agenda and render"}

> [tool result: Bash]
> wrote /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/Shell_Agenda_Slide.pptx
> All validations PASSED!
> /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/agenda-1.jpg
> Shell cwd was reset to /home/claude

> [tool: Read] Read a file {"file_path": "/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/agenda-1.jpg"}

> [tool result: Read]

> [tool: SendUserFile] Shared files {"caption": "Simplified agenda: preview and PowerPoint file", "files": ["/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/agenda-1.jpg", "/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/Shell_Agenda_Slide.pptx"], "status": "normal"}

> [tool result: SendUserFile]
> 2 files delivered to user.
>   /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/agenda-1.jpg → file_uuid: 72f7e233-f4bc-440f-b5e9-ff85d0f11e95
>   /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/Shell_Agenda_Slide.pptx → file_uuid: d2cae51f-a10a-406a-aadf-bd28d4e6e637
> Each file shows as a card whose position relative to your text depends on the app the user is reading in, so refer to a file by its name, never as above or below.

I stripped the agenda back to just the essentials. The title is simply "Agenda," next to the blush icon tile, and each of the five rows has only its red number and the section name, now larger at 26pt. The names, the descriptions and "What we'll cover" are all gone.

It's now a plain numbered list that reads at a glance, which is exactly the format the professor described.

To add it to the shared deck as Slide 2, drag the updated Shell_Agenda_Slide.pptx into your OneDrive "My files" and reply "done." If the earlier version is still there, replace it.

### Afraaz (2026-11-08 20:44)

is there anything we can add on the right end?

### Claude (2026-11-08 20:44)

Yes. The cleanest option is a **section icon on the right of each row**, in the same blush circle and red as the icons on your other slides, so each row previews the slide it points to. I'll add those and show you.

> [tool: Bash] Ran a command {"command": "cd /tmp && node -e \"const pi=require('react-icons/pi');['PiClockCounterClockwiseBold','PiGavelBold','PiShieldWarningBold','PiHandshakeBold','PiChatsCircleBold'].forEach(n=>console.log(n,!!pi[n]))\"", "description": "Check section icon names exist"}

> [tool result: Bash]
> PiClockCounterClockwiseBold true
> PiGavelBold true
> PiShieldWarningBold true
> PiHandshakeBold true
> PiChatsCircleBold true
> Shell cwd was reset to /home/claude

> [tool: Bash] Ran a command {"command": "D=/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx; cd $D && python3 - <<'EOF'\np='build_agenda.js'; s=open(p).read()\nrep=[\n('{ title: \"Context and timeline\",','{ icon: \"PiClockCounterClockwiseBold\", title: \"Context and timeline\",'),\n('{ title: \"The ruling\",','{ icon: \"PiGavelBold\", title: \"The ruling\",'),\n('{ title: \"Business risks\",','{ icon: \"PiShieldWarningBold\", title: \"Business risks\",'),\n('{ title: \"Lessons and Ubuntu\",','{ icon: \"PiHandshakeBold\", title: \"Lessons and Ubuntu\",'),\n('{ title: \"Questions\",','{ icon

[truncated: 1583 more characters omitted]

> [tool result: Bash]
> ok
> wrote /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/Shell_Agenda_Slide.pptx
> All validations PASSED!
> /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/agenda-1.jpg
> Shell cwd was reset to /home/claude

> [tool: Read] Read a file {"file_path": "/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/agenda-1.jpg"}

> [tool result: Read]

> [tool: SendUserFile] Shared files {"files": ["/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/agenda-1.jpg", "/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/Shell_Agenda_Slide.pptx"], "status": "normal", "caption": "Agenda with section icons on the right"}

> [tool result: SendUserFile]
> 2 files delivered to user.
>   /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/agenda-1.jpg → file_uuid: a46513af-acc6-4d7d-8d2f-060cc6551e23
>   /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/Shell_Agenda_Slide.pptx → file_uuid: de9af707-32fc-4f1a-bf6f-031f34488e94
> Each file shows as a card whose position relative to your text depends on the app the user is reading in, so refer to a file by its name, never as above or below.

Each row now ends with a red icon in a blush circle, the same style as your other slides. That fills the empty right side and previews what each section covers:

- **Context and timeline:** a clock with a rewind arrow, for history and timeline.
- **The ruling:** a gavel, which matches "The court found" on your ruling slides.
- **Business risks:** a shield with a warning mark, which matches the icon at the top of the risks slide.
- **Lessons and Ubuntu:** a handshake, for community and partnership.
- **Questions:** speech bubbles.

The other option was slide numbers on the right ("Slide 3," "Slides 4–6"), but icons look cleaner and won't go out of date if the deck changes.

To put it into the shared deck, drag the updated Shell_Agenda_Slide.pptx into your OneDrive "My files" and reply "done."

### Afraaz (2026-11-08 20:46)

can you build this in the team powerpoint
