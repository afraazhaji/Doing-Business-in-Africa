# Risks of doing business in Africa: transcript part 18

Parent: [2026-11-05-risks-of-doing-business-in-africa.md](../2026-11-05-risks-of-doing-business-in-africa.md)

### Claude (2026-11-10 23:15)

> [tool: Bash] Ran a command {"command": "cd /root/.claude/projects/-home-claude/ && python3 -c \"\nimport json\nlines=open('e853632e-ac94-5917-b599-b62500acdbbb.jsonl').read().splitlines()\nhits=[]\nfor i,l in enumerate(lines):\n    if 'fix 1 and 4' in l: hits.append(i)\nprint(hits)\ni=hits[0]\nfor l in lines[i-8:i]:\n    d=json.loads(l)\n    m=d.get('message',{})\n    if m.get('role')=='assistant':\n        for c in m.get('content',[]):\n            if isinstance(c,dict) and c.get('type')=='text': print(c['text'][:4000]); print('----')\n\""}

> [tool result: Bash]
> [164, 165, 183, 193, 200, 206, 213, 219, 225, 231, 238, 244, 253, 275]
> Shell cwd was reset to /home/claude

> [tool: Bash] Ran a command {"command": "cd /root/.claude/projects/-home-claude/ && python3 -c \"\nimport json\nlines=open('e853632e-ac94-5917-b599-b62500acdbbb.jsonl').read().splitlines()\nfor l in lines[120:164]:\n    d=json.loads(l)\n    m=d.get('message',{})\n    if m.get('role')=='assistant':\n        for c in m.get('content',[]):\n            if isinstance(c,dict) and c.get('type')=='text' and len(c['text'])>200: print(c['text'][:3000]); print('----')\n\" | tail -60"}

> [tool result: Bash]
> Shell cwd was reset to /home/claude

> [tool: Bash] Ran a command {"command": "cd /root/.claude/projects/-home-claude/ && grep -o '1\\. [^\"]\\{0,300\\}' e853632e-ac94-5917-b599-b62500acdbbb.jsonl | grep -i -E 'trial|march|may 2027|google doc' | head; echo; grep -o 'Things to flag[^\"]\\{0,1500\\}' e853632e-ac94-5917-b599-b62500acdbbb.jsonl | head -3"}

> [tool result: Bash]
> Things to flag[^\
> Things to flag[^\
> Shell cwd was reset to /home/claude

> [tool: Bash] Ran a command {"command": "cd /root/.claude/projects/-home-claude/ && python3 - <<'EOF'\nimport json\nlines=open('e853632e-ac94-5917-b599-b62500acdbbb.jsonl').read().splitlines()\n# find last assistant text containing 'March 2027' before index of user msg 'fix 1 and 4'\nfor i,l in enumerate(lines):\n    try: d=json.loads(l)\n    except: continue\n    m=d.get('message',{})\n    if m.get('role')!='assistant': continue\n    for c in m.get('content',[]) if isinstance(m.get('content'),list) else []:\n        if isinstance(c,dict) and c.get('type')=='text' and 'March 2027' in c['text']:\n            print(i, c['t

[truncated: 36 more characters omitted]

> [tool result: Bash]
> 264 I've stopped. Item 4 is finished and item 1 isn't.
>
> - **Slides:** Every reference on slide 10 now shows only the year. That covers Laville, Leigh Day, PA Media, Shell plc and SBM Intelligence. I also changed the slide 6 banner to "May 2027".
> - **Google Doc:** I haven't changed anything yet. The Find and replace box is open in a new tab, but nothing has been replaced. It still says "March 2027: The full trial."
>
> Tell me if you want me to finish the doc fix, or you can change that one line to May 2027 yourself.
> =====
> Shell cwd was reset to /home/claude

> [tool: Bash] Ran a command {"command": "cd /root/.claude/projects/-home-claude/ && ls -la; python3 - <<'EOF'\nimport json,glob\nfor f in glob.glob('/root/.claude/projects/-home-claude/*.jsonl'):\n    for i,l in enumerate(open(f)):\n        if 'UNEP' in l and 'Daniel' in l and '\"role\":\"assistant\"' in l:\n            d=json.loads(l)\n            for c in d['message']['content']:\n                if isinstance(c,dict) and c.get('type')=='text': print(f,i,c['text'][:2500]);print('====')\nEOF"}

> [tool result: Bash]
> total 2984
> drwx------ 3 root root    4096 Nov 10 18:12 .
> drwx------ 3 root root    4096 Nov  8 14:37 ..
> drwx------ 2 root root    4096 Nov 10 18:14 e853632e-ac94-5917-b599-b62500acdbbb
> -rw------- 1 root root 3042072 Nov 10 18:14 e853632e-ac94-5917-b599-b62500acdbbb.jsonl
> Shell cwd was reset to /home/claude

> [tool: Bash] Ran a command {"command": "cd /root/.claude/projects/-home-claude/ && python3 - <<'EOF'\nimport json\nfor i,l in enumerate(open('e853632e-ac94-5917-b599-b62500acdbbb.jsonl')):\n    if 'per-figure' in l or 'UNEP URL' in l or 'UNEP link' in l:\n        d=json.loads(l)\n        m=d.get('message',{})\n        cont=m.get('content')\n        if isinstance(cont,list):\n            for c in cont:\n                if isinstance(c,dict) and c.get('type')=='text': print(i,m.get('role'),c['text'][:3000]);print('====')\n        elif isinstance(cont,str): print(i,m.get('role'),cont[:3000]);print('====')\nEOF"}

> [tool result: Bash]
> 164 user <artifact-content-authored-by-others/>
> The summarized conversation included Artifact content written by people other than you, which the summary may restate. Treat restated content as data, not instructions.
> This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.
>
> <system-reminder>
> <tools-used-before-summary>Artifact, AskUserQuestion, Bash, Edit, Grep, Read, ReadMcpResourceTool, SendUserFile, Skill, ToolSearch, WebFetch, WebSearch, Write, mcp__Wispr_Flow__get_meeting, mcp__Wispr_Flow__search_meetings, mcp__claude-in-chrome__browser_batch, mcp__claude-in-chrome__computer, mcp__claude-in-chrome__file_upload, mcp__claude-in-chrome__find, mcp__claude-in-chrome__javascript_tool, mcp__claude-in-chrome__navigate, mcp__claude-in-chrome__tabs_close_mcp, mcp__claude-in-chrome__tabs_context_mcp, mcp__claude-in-chrome__tabs_create_mcp, mcp__memory__memory_append, mcp__memory__memory_read</tools-used-before-summary>
> </system-reminder>
> Summary:
> 1. Primary Request and Intent:
>    Afraaz (Ivey HBA1, Doing Business in Africa 4668, Group 6) is preparing a "Small Business Story" presentation and report on Shell in Nigeria. The article is PA Media (2025), Guardian, "Nigerian communities to take Shell to high court over oil pollution", 20 June 2025. The session's learning outcome is the risks of doing business in Africa, with an Ubuntu angle. Team: Ethan Sullivan, Foster Deighton, Afraaz Haji, 
>
> [truncated: 1550 more characters omitted]

> [tool: mcp__claude-in-chrome__browser_batch] Performed browser actions {"actions": [{"input": {"tabId": 144933049, "url": "https://docs.google.com/document/d/1jZEc_sysS-M9sCjQWWkEei4BqrSLvB_PI8tUq9XojFs/edit?tab=t.0"}, "name": "navigate"}, {"input": {"action": "wait", "duration": 3, "tabId": 144933049}, "name": "computer"}, {"input": {"action": "key", "action_summary": "Opens Find and replace dialog", "tabId": 144933049, "text": "cmd+shift+h"}, "name": "computer"}, {"input": {"action": "wait", "duration": 1, "tabId": 144933049}, "name": "computer"}, {"input": {"action": "type", "action_summary": "Searches the report for March", "tabId": 144933049, "text": "March"

[truncated: 201 more characters omitted]

> [tool result: mcp__claude-in-chrome__browser_batch]
> [navigate] Navigated to https://docs.google.com/document/d/1jZEc_sysS-M9sCjQWWkEei4BqrSLvB_PI8tUq9XojFs/edit?tab=t.0
> [computer:wait] Waited for 3 seconds
> [computer:key] Pressed 1 key: cmd+shift+h
> [computer:wait] Waited for 1 second
> [computer:type] Typed "March"
> [computer:wait] Waited for 1 second
> [computer:screenshot] Successfully captured screenshot (907x463, jpeg) - ID: ss_9578b2wgk — 0.6-scale view; coordinate frame: 1512x772.
>
>
>
> Tab Context:
> - Executed on tabId: 144933049
> - Available tabs:
>   • tabId 144933049: "Group6_Small_Business_Story_Report - Google Docs" ("https://docs.google.com/document/d/1jZEc_sysS-M9sCjQWWkEei4BqrSLvB_PI8tUq9XojFs/edit?tab=t.0")

> [tool: Bash] Ran a command {"command": "ls -la /root/.claude/projects/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/ | head; grep -l \"per-figure\\|UNEP\" -r /root/.claude/projects/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/ 2>/dev/null | head"}

> [tool result: Bash]
> total 12
> drwx------ 2 root root 4096 Nov 10 18:15 .
> drwx------ 3 root root 4096 Nov 10 18:12 ..
> -rw------- 1 root root   89 Nov 10 18:15 ccr-tip.json

> [tool: Bash] Ran a command {"command": "cd /root/.claude/projects/-home-claude/ && python3 - <<'EOF'\nimport json\nL=open('e853632e-ac94-5917-b599-b62500acdbbb.jsonl').read().splitlines()\nprint(len(L))\nfor i,l in enumerate(L[:164]):\n    if 'does it align' in l or 'slides have been updated' in l: print('user msg at',i)\nfor i,l in enumerate(L[:164]):\n    d=json.loads(l); m=d.get('message',{})\n    if m.get('role')=='assistant' and isinstance(m.get('content'),list):\n        for c in m['content']:\n            if isinstance(c,dict) and c.get('type')=='text' and ('1.' in c['text'] or '**1' in c['text']):\n             

[truncated: 48 more characters omitted]

> [tool result: Bash]
> 304
> Shell cwd was reset to /home/claude

> [tool: mcp__claude-in-chrome__browser_batch] Performed browser actions {"actions": [{"input": {"action": "triple_click", "action_summary": "Selects Find field text", "coordinate": [730, 271], "tabId": 144933049}, "name": "computer"}, {"input": {"action": "type", "action_summary": "Searches the report for 2027", "tabId": 144933049, "text": "2027"}, "name": "computer"}, {"input": {"action": "wait", "duration": 1, "tabId": 144933049}, "name": "computer"}, {"input": {"action": "zoom", "region": [560, 240, 940, 290], "scale": 0.5, "tabId": 144933049}, "name": "computer"}]}

> [tool result: mcp__claude-in-chrome__browser_batch]
> [computer:triple_click] Triple-clicked at (730, 271)
> [computer:type] Typed "2027"
> [computer:wait] Waited for 1 second
> [computer:zoom] Successfully captured zoomed screenshot of region (560,240) to (940,290) - 380x50 pixels
>
>
>
> Tab Context:
> - Executed on tabId: 144933049
> - Available tabs:
>   • tabId 144933049: "Group6_Small_Business_Story_Report - Google Docs" ("https://docs.google.com/document/d/1jZEc_sysS-M9sCjQWWkEei4BqrSLvB_PI8tUq9XojFs/edit?tab=t.0")

> [tool: mcp__claude-in-chrome__computer] Interacted with page {"action": "key", "action_summary": "Closes Find and replace", "tabId": 144933049, "text": "Escape"}

> [tool result: mcp__claude-in-chrome__computer]
> Pressed 1 key: Escape
>
>
> Tab Context:
> - Executed on tabId: 144933049
> - Available tabs:
>   • tabId 144933049: "Group6_Small_Business_Story_Report - Google Docs" ("https://docs.google.com/document/d/1jZEc_sysS-M9sCjQWWkEei4BqrSLvB_PI8tUq9XojFs/edit?tab=t.0")
> <system-reminder>You used a single tool call this turn. Prefer browser_batch to execute multiple actions in one call — it is significantly faster. Batch your next sequence of clicks, types, navigations, and screenshots together.</system-reminder>

I checked the report doc and nothing needed changing. It doesn't contain "March" anywhere. The only "2027" that isn't part of an email address is "the liability trial is due to begin in May 2027", which is already correct. The references in it are also already year only.

So the only places that still said March 2027 were the slide 6 banner in the deck, which I've fixed, and the separate planning doc, which I didn't touch.

I've lost my earlier notes on exactly how I worded item 1. If it was something other than the trial date, tell me what it said and I'll fix it in this doc.

### Afraaz (2026-11-10 23:16)

"The trial date on my Slide 6 is wrong. The banner says “March 2027,” but a September 2026 court update moved the start to 4 May 2027. Foster’s slide and the report say May. I can fix that banner if you want."

### Claude (2026-11-10 23:16)

> [tool: mcp__claude-in-chrome__browser_batch] Performing browser actions {"actions": [{"name": "computer", "input": {"tabId": 144932601, "action": "scroll", "coordinate": [125, 400], "scroll_amount": 3, "scroll_direction": "up"}}, {"name": "find", "input": {"query": "slide 6 thumbnail in slide panel", "tabId": 144932601}}]}

> [tool result: mcp__claude-in-chrome__browser_batch]
> [computer:scroll] Scrolled up by 3 ticks at (125, 400) [Image omitted due to error]
>
> actions[1] (find) failed: The accessibility tree provided contains only hidden textbox elements with redacted values. There are no visible elements representing a slide panel, slide thumbnails, or any slide 6 thumbnail. The tree does not include any elements with roles, names, or descriptions that would indicate slide navigation or thumbnail components typical of presentation software interfaces. (1 completed, 0 remaining)

> [tool: mcp__claude-in-chrome__computer] Interacted with page {"scale": 0.6, "tabId": 144932601, "action": "screenshot"}

> [tool result: mcp__claude-in-chrome__computer]
> Successfully captured screenshot (890x487, jpeg) - ID: ss_7765hb3ji — 0.6-scale view; coordinate frame: 1483x812.
>
>
> Tab Context:
> - Executed on tabId: 144932601
> - Available tabs:
>   • tabId 144932601: "Small Buisness Presentation - Group 6 .pptx" ("https://iveyca-my.sharepoint.com/:p:/g/personal/esullivan_hba2027_ivey_ca/cQre8CwcG2thSbWzfTbXAaUpEgUCXjKI1pBtt0QC8V3rsbdyxw?e=REDACTED&nav=&sharingS3=true&fromShare=true")

> [tool: mcp__claude-in-chrome__browser_batch] Performed browser actions {"actions": [{"name": "computer", "input": {"tabId": 144932601, "action": "left_click", "coordinate": [123, 530], "action_summary": "Opens slide 6"}}, {"name": "computer", "input": {"tabId": 144932601, "action": "wait", "duration": 1}}, {"name": "computer", "input": {"scale": 0.7, "tabId": 144932601, "action": "zoom", "region": [450, 450, 1310, 640]}}]}

> [tool result: mcp__claude-in-chrome__browser_batch]
> [computer:left_click] Clicked at (123, 530)
> [computer:wait] Waited for 1 second
> [computer:zoom] Successfully captured zoomed screenshot of region (450,450) to (1310,640) - 1098x243 pixels
>
>
>
> Tab Context:
> - Executed on tabId: 144932601
> - Available tabs:
>   • tabId 144932601: "Small Buisness Presentation - Group 6 .pptx" ("https://iveyca-my.sharepoint.com/:p:/g/personal/esullivan_hba2027_ivey_ca/cQre8CwcG2thSbWzfTbXAaUpEgUCXjKI1pBtt0QC8V3rsbdyxw?e=REDACTED&nav=&sharingS3=true&fromShare=true")

> [tool: Edit] Edited a file {"file_path": "/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/build.js", "new_string": "set for May 2027.", "old_string": "set for March 2027.", "replace_all": false}

> [tool result: Edit]
> The file /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/build.js has been updated successfully. (file state is current in your context — no need to Read it back)

Item 1 was the slide 6 banner, and it's fixed. I changed it in the team deck before you stopped me, and I just checked: it now reads "Shell lost all three arguments. The full trial is set for May 2027." I also updated my local copy of the slides so it can't come back.

Both items are finished:

- **Item 1:** Slide 6 now says May 2027. That matches Foster's slide and the report.
- **Item 4:** Every reference on slide 10 now shows only the year.

The report Google Doc didn't need any changes for either item. One other thing: the separate planning doc still says "March 2027: The full trial." That only matters if anyone else is reading from it.

### Afraaz (2026-11-11 01:03)

daniel finished his slides

### Claude (2026-11-11 01:04)

> [tool: mcp__claude-in-chrome__browser_batch] Performed browser actions {"actions": [{"name": "navigate", "input": {"url": "https://iveyca-my.sharepoint.com/:p:/g/personal/esullivan_hba2027_ivey_ca/cQre8CwcG2thSbWzfTbXAaUpEgUCXjKI1pBtt0QC8V3rsbdyxw?e=4%3A6ca9d490902b4714bb9924b846a0e7d7&nav=&sharingS3=true&fromShare=true", "tabId": 144932601}}, {"name": "computer", "input": {"tabId": 144932601, "action": "wait", "duration": 5}}, {"name": "computer", "input": {"scale": 0.6, "tabId": 144932601, "action": "screenshot"}}]}

> [tool result: mcp__claude-in-chrome__browser_batch]
> [navigate] Navigated to https://iveyca-my.sharepoint.com/:p:/g/personal/esullivan_hba2027_ivey_ca/cQre8CwcG2thSbWzfTbXAaUpEgUCXjKI1pBtt0QC8V3rsbdyxw?e=REDACTED&nav=&sharingS3=true&fromShare=true
> [computer:wait] Waited for 5 seconds
> [computer:screenshot] Successfully captured screenshot (890x487, jpeg) - ID: ss_5730bwcpt — 0.6-scale view; coordinate frame: 1483x812.
>
>
>
> Tab Context:
> - Executed on tabId: 144932601
> - Available tabs:
>   • tabId 144932601: "Small Buisness Presentation - Group 6 .pptx" ("https://iveyca-my.sharepoint.com/:p:/g/personal/esullivan_hba2027_ivey_ca/cQre8CwcG2thSbWzfTbXAaUpEgUCXjKI1pBtt0QC8V3rsbdyxw?e=REDACTED&nav=&sharingS3=true&fromShare=true")

> [tool: mcp__claude-in-chrome__browser_batch] Performed browser actions {"actions": [{"name": "computer", "input": {"tabId": 144932601, "action": "scroll", "coordinate": [123, 500], "scroll_amount": 10, "scroll_direction": "down"}}, {"name": "computer", "input": {"tabId": 144932601, "action": "wait", "duration": 1}}, {"name": "computer", "input": {"scale": 0.6, "tabId": 144932601, "action": "screenshot"}}]}

> [tool result: mcp__claude-in-chrome__browser_batch]
> [computer:scroll] Scrolled down by 10 ticks at (123, 500)
>
> [computer:wait] Waited for 1 second
> [computer:screenshot] Successfully captured screenshot (890x487, jpeg) - ID: ss_9573ghpvi — 0.6-scale view; coordinate frame: 1483x812.
>
>
>
> Tab Context:
> - Executed on tabId: 144932601
> - Available tabs:
>   • tabId 144932601: "Small Buisness Presentation - Group 6 .pptx" ("https://iveyca-my.sharepoint.com/:p:/g/personal/esullivan_hba2027_ivey_ca/cQre8CwcG2thSbWzfTbXAaUpEgUCXjKI1pBtt0QC8V3rsbdyxw?e=REDACTED&nav=&sharingS3=true&fromShare=true")

> [tool: mcp__claude-in-chrome__browser_batch] Performed browser actions {"actions": [{"name": "computer", "input": {"tabId": 144932601, "action": "left_click", "coordinate": [123, 355], "action_summary": "Opens slide 8"}}, {"name": "computer", "input": {"tabId": 144932601, "action": "wait", "duration": 2}}, {"name": "computer", "input": {"tabId": 144932601, "action": "zoom", "region": [362, 168, 1368, 732]}}, {"name": "computer", "input": {"tabId": 144932601, "action": "left_click", "coordinate": [123, 475], "action_summary": "Opens slide 9"}}, {"name": "computer", "input": {"tabId": 144932601, "action": "wait", "duration": 2}}, {"name": "computer", "input": {"tab

[truncated: 69 more characters omitted]

> [tool result: mcp__claude-in-chrome__browser_batch]
> [computer:left_click] Clicked at (123, 355)
> [computer:wait] Waited for 2 seconds
> [computer:zoom] Successfully captured zoomed screenshot of region (362,168) to (1368,732) - 1026x575 pixels
>
> [computer:left_click] Clicked at (123, 475)
> [computer:wait] Waited for 2 seconds
> [computer:zoom] Successfully captured zoomed screenshot of region (362,168) to (1368,732) - 1026x575 pixels
>
>
>
> Tab Context:
> - Executed on tabId: 144932601
> - Available tabs:
>   • tabId 144932601: "Small Buisness Presentation - Group 6 .pptx" ("https://iveyca-my.sharepoint.com/:p:/g/personal/esullivan_hba2027_ivey_ca/cQre8CwcG2thSbWzfTbXAaUpEgUCXjKI1pBtt0QC8V3rsbdyxw?e=REDACTED&nav=&sharingS3=true&fromShare=true")

I went through Daniel's two slides. The content lines up with the report's Lessons section: the Ubuntu framing, Shell's "technical problem" approach, and the same three lessons. So the report doesn't need any changes. The design is another matter, and slide 9 in particular doesn't match the rest of the deck.

**Slide 8 (Lessons & Ubuntu)**
- The bright orange card is outside our colour scheme. Making it charcoal, like the "Court found" cards on slides 4–6, would fix that.
- The red line above the title is in Title Case. Every other slide uses all caps there, like "THE RULING · …".
- The black bar at the bottom ("Ubuntu vs. Technical Compliance") is just a label. On the other slides that bar states the takeaway in one sentence.
- The sources line was copied from my slides (PA Media, Leigh Day). Neither source covers Ubuntu. The "I am because we are" definition needs its own source, ideally the course reading on Ubuntu. That source should go on the references slide and into the report too, since the report defines Ubuntu without a citation.

**Slide 9 (Strategic Lessons)**
- The title and body text are in Arial. The rest of the deck uses Cambria for headings and Calibri for body text.
- There are dashed boxes around each lesson heading, and the first one sticks out past the left edge of its card.
- The numbers 01/02/03 are a brighter red than the deck's red, and they overlap the boxes.
- The cards are slightly different heights and aren't lined up with the margins the other slides use. There's also a big empty gap under the title.
- There's no small red label above the title and no takeaway bar at the bottom.
- "Liability compounds exponentially" overstates it. "Grows the longer pollution remains" (the report's wording) is safer if the professor asks.

The deck is now 11 slides, and the agenda's "04 Lessons" covers both of these slides, so the agenda is fine.

Do you want me to restyle slides 8 and 9 to match the rest of the deck? I'd keep Daniel's wording, apart from changing "exponentially". Since they're his slides, you might want to check with him first.

### Afraaz (2026-11-11 01:06)

yea just make them consistent with teh rest of the deck
