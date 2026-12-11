# Risks of doing business in Africa: transcript part 9

Parent: [2026-11-05-risks-of-doing-business-in-africa.md](../2026-11-05-risks-of-doing-business-in-africa.md)

### Claude (2026-11-08 20:11)

> [tool: Bash] Ran a command {"command": "cd /tmp && node -e \"\nconst pi=require('react-icons/pi');\n['PiScalesBold','PiGavelBold','PiPipeBold','PiUsersThreeBold','PiBankBold','PiShieldWarningBold','PiWarningDiamondBold','PiWarningBold'].forEach(n=>console.log(n,!!pi[n]));\n\"", "description": "Check Phosphor icon names for the risks slide"}

> [tool result: Bash]
> PiScalesBold true
> PiGavelBold true
> PiPipeBold true
> PiUsersThreeBold true
> PiBankBold true
> PiShieldWarningBold true
> PiWarningDiamondBold true
> PiWarningBold true
> Shell cwd was reset to /home/claude

> [tool: Write] Created a file {"content": "const path = require(\"path\");\nconst pptxgen = require(\"pptxgenjs\");\nconst React = require(\"react\");\nconst ReactDOMServer = require(\"react-dom/server\");\nconst sharp = require(\"sharp\");\nconst pi = require(\"react-icons/pi\");\nconst { applyTheme } = require(process.env.SKILL_DIR + \"/scripts/apply_theme.js\");\n\nconst OUT = path.join(__dirname, \"Shell_Risks_Slide.pptx\");\n\nconst HEX = {\n  ink: \"231F20\", paper: \"FBFAF8\", white: \"FFFFFF\", slate: \"55504C\",\n  red: \"B3121A\", card: \"EEEAE4\", tile: \"F6E4E2\", mist: \"B8B0A8\",\n  fog: \"D6D0C9\", grey: \"7

[truncated: 7166 more characters omitted]

> [tool result: Write]
> File created successfully at: /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/build_risks.js (file state is current in your context — no need to Read it back)

> [tool: Bash] Ran a command {"command": "S=/root/.claude/skills/synced/2fc563ca-eecb-4d1c-9b34-557b50a91d52_b2b5e710-7020-4d56-aeb8-a34e6a92d974/pptx; D=/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx; cd $D && SKILL_DIR=$S node build_risks.js && python $S/scripts/office/validate.py Shell_Risks_Slide.pptx && python $S/scripts/office/soffice.py --headless --convert-to pdf Shell_Risks_Slide.pptx >/dev/null 2>&1; rm -f risk-*.jpg; pdftoppm -jpeg -r 100 Shell_Risks_Slide.pdf risk; ls -1 \"$PWD\"/risk-*.jpg", "description": "Build the risks slide, validate and render"}

> [tool result: Bash]
> wrote /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/Shell_Risks_Slide.pptx
> All validations PASSED!
> /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/risk-1.jpg
> Shell cwd was reset to /home/claude

> [tool: Read] Read a file {"file_path": "/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/risk-1.jpg"}

> [tool result: Read]

A few things to fix: the driver and impact lines collide, "Operational risk" wraps, and the cards are too short. Giving the cards more height and tightening the labels.

> [tool: Bash] Ran a command {"command": "D=/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx; cd $D && python3 - <<'EOF'\nimport re\np='build_risks.js'; s=open(p).read()\nrep=[\n('const CARD_Y = 1.944, CARD_H = 3.82;','const CARD_Y = 1.944, CARD_H = 4.0;'),\n('const PAD = 0.26;','const PAD = 0.22;'),\n('const BAR_Y = 5.98, BAR_H = 0.6;','const BAR_Y = 6.12, BAR_H = 0.58;'),\n('name: \"Litigation risk\"','name: \"Litigation\"'),\n('name: \"Operational risk\"','name: \"Operational\"'),\n('name: \"Community risk\"','name: \"Community\"'),\n('name: \"Political risk\"','name: \"Political\"'),\n('

[truncated: 1553 more characters omitted]

> [tool result: Bash]
> Traceback (most recent call last):
>   File "<stdin>", line 21, in <module>
> AssertionError: driver: "The state is both regulator and Shell\u2019s largest partner"
> wrote /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/Shell_Risks_Slide.pptx
> All validations PASSED!
> /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/risk-1.jpg
> Shell cwd was reset to /home/claude

> [tool: Grep] Searched files {"output_mode": "content", "path": "/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/build_risks.js", "pattern": "largest partner"}

> [tool result: Grep]
> 65:    driver: "The state is both regulator and Shell’s largest partner",

> [tool: Bash] Ran a command {"command": "D=/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx; cd $D && python3 - <<'EOF'\np='build_risks.js'; s=open(p).read()\nrep=[\n('const CARD_Y = 1.944, CARD_H = 3.82;','const CARD_Y = 1.944, CARD_H = 4.0;'),\n('const PAD = 0.26;','const PAD = 0.22;'),\n('const BAR_Y = 5.98, BAR_H = 0.6;','const BAR_Y = 6.12, BAR_H = 0.58;'),\n('name: \"Litigation risk\"','name: \"Litigation\"'),\n('name: \"Operational risk\"','name: \"Operational\"'),\n('name: \"Community risk\"','name: \"Community\"'),\n('name: \"Political risk\"','name: \"Political\"'),\n('statLabel: 

[truncated: 1525 more characters omitted]

> [tool result: Bash]
> ok
> wrote /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/Shell_Risks_Slide.pptx
> All validations PASSED!
> /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/risk-1.jpg
> Shell cwd was reset to /home/claude

> [tool: Read] Read a file {"file_path": "/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/risk-1.jpg"}

> [tool result: Read]

Nearly there. The litigation driver runs to three lines and crowds the impact line, so I'm shortening it.

> [tool: Bash] Ran a command {"command": "D=/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx; cd $D && python3 - <<'EOF'\np='build_risks.js'; s=open(p).read()\na='driver: \"Weak local courts push claimants to sue abroad\"'; b='driver: \"Weak local courts push claimants abroad\"'\nassert a in s; s=s.replace(a,b); open(p,'w').write(s); print('ok')\nEOF\nS=/root/.claude/skills/synced/2fc563ca-eecb-4d1c-9b34-557b50a91d52_b2b5e710-7020-4d56-aeb8-a34e6a92d974/pptx; SKILL_DIR=$S node build_risks.js && python $S/scripts/office/validate.py Shell_Risks_Slide.pptx && python $S/scripts/office/soffice.py

[truncated: 228 more characters omitted]

> [tool result: Bash]
> ok
> wrote /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/Shell_Risks_Slide.pptx
> All validations PASSED!
> /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/risk-1.jpg
> Shell cwd was reset to /home/claude

> [tool: Read] Read a file {"file_path": "/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/risk-1.jpg"}

> [tool result: Read]

> [tool: SendUserFile] Shared files {"caption": "Slide 6 (business risks) redesigned in your style", "display": "attach", "files": ["/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/Shell_Risks_Slide.pptx"], "status": "normal"}

> [tool result: SendUserFile]
> 1 file delivered to user.
>   /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/Shell_Risks_Slide.pptx → file_uuid: 466ed620-353f-4b8f-9972-5a6f7198a9a1
> Each file shows as a card whose position relative to your text depends on the app the user is reading in, so refer to a file by its name, never as above or below.

Slide 6 is redesigned in Shell_Risks_Slide.pptx, as a separate local file. The shared deck isn't touched.

**How it matches your slides:**
- **The same header:** a blush icon tile (a shield with a warning mark), a red eyebrow and a large serif title.
- **Four warm-grey cards,** one per risk. Each has a red icon in a blush circle, a big red serif number, a bold one-line explanation of the number, then "Driver" and "Impact" lines.
- **The same charcoal takeaway bar** at the bottom, carrying Ethan's line: "Nigeria's weak institutions created each risk, but Shell carries the cost."
- **Same fonts and colours,** so it sits right after your three slides without a jump.

**Content changes to fit bigger text:** I kept all of Ethan's figures and points but tightened some wording. For example, "Litigation risk" became just "Litigation," since the title already says "risks." One driver became "Weak local courts push claimants abroad." The smallest text on the slide is now 14pt; his slide had about 9–10pt.

I didn't re-check Ethan's numbers (the ~14,000 claimants, 81% and 55%), so it's worth confirming those with him before it goes into the shared deck.

### Afraaz (2026-11-08 20:12)

theres no yellow anywhere on these. is that okay

### Claude (2026-11-08 20:12)

Yes, it's fine. Using one brand colour well looks more polished than squeezing in both. The red is clearly Shell's, and the Shell logo in the top corner of the team slides already carries the yellow, so the brand still comes through.

There's one inconsistency to sort out, though: your Slide 5 still has a small **yellow check icon on its charcoal bar**, while this slide's bar icon is blush. They should match. Two options:

- **Add a little yellow here:** make the warning icon on this slide's charcoal bar Shell yellow, to match Slide 5. Yellow on charcoal is one of the few places it looks sharp rather than cheap, and it gives a small nod to the logo.
- **Drop yellow everywhere:** switch Slide 5's check icon to blush, so the four slides are red and neutrals only.

I'd go with the first. It's a tiny touch and it doesn't bring back the fast-food look, because the yellow never sits next to the red. Want me to do that?

### Afraaz (2026-11-08 20:12)

i like that little yellow accent

### Claude (2026-11-08 20:13)

> [tool: Bash] Ran a command {"command": "D=/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx; cd $D && python3 - <<'EOF'\np='build_risks.js'; s=open(p).read()\na='const barIcon = await icon(pi.PiWarningBold, HEX.tile);'; b='const barIcon = await icon(pi.PiWarningBold, \"FBCE07\");'\nassert a in s; s=s.replace(a,b); open(p,'w').write(s); print('ok')\nEOF\nS=/root/.claude/skills/synced/2fc563ca-eecb-4d1c-9b34-557b50a91d52_b2b5e710-7020-4d56-aeb8-a34e6a92d974/pptx; SKILL_DIR=$S node build_risks.js && python $S/scripts/office/validate.py Shell_Risks_Slide.pptx && python $S/scripts/office/soffice

[truncated: 237 more characters omitted]

> [tool result: Bash]
> ok
> wrote /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/Shell_Risks_Slide.pptx
> All validations PASSED!
> /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/risk-1.jpg
> Shell cwd was reset to /home/claude

> [tool: Read] Read a file {"file_path": "/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/risk-1.jpg"}

> [tool result: Read]

> [tool: SendUserFile] Shared files {"files": ["/tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/Shell_Risks_Slide.pptx"], "status": "normal", "caption": "Risks slide with the yellow accent on the takeaway bar", "display": "attach"}

> [tool result: SendUserFile]
> 1 file delivered to user.
>   /tmp/claude-0/-home-claude/e853632e-ac94-5917-b599-b62500acdbbb/scratchpad/pptx/Shell_Risks_Slide.pptx → file_uuid: 9aed0a48-8dbe-4d42-9eff-53b80401ce91
> Each file shows as a card whose position relative to your text depends on the app the user is reading in, so refer to a file by its name, never as above or below.

I updated Shell_Risks_Slide.pptx: the warning icon on the charcoal takeaway bar is now Shell yellow. That matches the yellow check on your Slide 5, so every slide with a charcoal bar carries the same small yellow accent and the four slides read as one set.

### Afraaz (2026-11-08 20:16)

what feedback did you take from wisprflow

### Claude (2026-11-08 20:16)

The feedback came from your 20-minute meeting with the professor on November 5 about the Ghana project. These are the points I used for the slides:

**What I applied:**
- **Fonts were too small.** This was his biggest presentation point, and he raised it twice. He said small text makes people stop following, and he couldn't even find your group number on the cover. That's why your slides use 40pt titles, 24pt key lines, 18pt body text and nothing under 12pt, compared with roughly 9–10pt on the old slides.
- **Make the structure obvious.** He missed your agenda slide because its format made it easy to overlook. He wants the audience to see clearly "first point, second point." That's where the "Shell's defence 1 of 3" line and the three-step tracker came from.
- **Don't overload the slides.** He said your slides weren't overloaded, so I kept each one to one comparison or one set of cards, with short lines.

**Feedback that applies to the rest of the deck, which I haven't touched:**
- **Put an agenda or plan slide right after the cover,** laid out as a clear numbered list. He said this applies to the final submissions too.
- **Make the cover page stronger:** the Ivey and company logos, a group number big enough to read, and the semester written as "Fall (2026)" rather than a month or date.
- **Follow APA references properly:** the author first (not the outlet name), the year only (no month or day), then the title, journal, volume, issue and pages, with a link for web sources.
- **Bring more energy when presenting.** He called your communication clear but said there was "room for much more enthusiasm."

The agenda slide and the cover page are probably the two most worth raising with the group, since he flagged both specifically. The APA point matters for your report too.

### Afraaz (2026-11-08 20:17)

make the fix on the title slide on the team doc. should we add an agenda as well?
