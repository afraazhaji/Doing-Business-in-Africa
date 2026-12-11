# Professor feedback slide revisions: transcript part 6

Parent: [2026-11-19-professor-feedback-slide-revisions.md](../2026-11-19-professor-feedback-slide-revisions.md)

### Claude (2026-11-19 01:10)

I'll restore the deck to how it was right before that consistency pass (after the slide 6 respacing). I didn't keep a separate copy of that version, so I'll rebuild it from your suggested-changes deck by replaying every edit up to that point. Then I'll confirm the rebuild is exact.

> [tool: Bash] Ran a command {"command": "cd /home/claude/work && rm -rf u2 && mkdir u2 && python3 -c \"import zipfile;zipfile.ZipFile('sugg.pptx').extractall('u2')\" && cat > replay.py <<'E'\nimport re,sys,openpyxl\nR=sys.argv[1]; S=R+'/ppt/slides/'; C=R+'/ppt/charts/'\nE_=914400\ndef rd(p): return open(p,encoding='utf-8').read()\ndef wr(p,x): open(p,'w',encoding='utf-8').write(x)\ndef shapes(f,fn,tag='sp'):\n    x=rd(S+f); x=re.sub(rf'<p:{tag}>.*?</p:{tag}>',lambda m: fn(re.search(r'name=\"([^\"]*)\"',m.group(0)).group(1),m.group(0)),x,flags=re.S); wr(S+f,x)\ndef setsz(mapping):\n    def fn(name,sp):\n        if name in

[truncated: 6216 more characters omitted]

> [tool result: Bash]
> replayed

Now the proof: I'll replay the consistency pass on top of this rebuild. If the result matches the current deck byte for byte, the rebuild is exactly the earlier version.

> [tool: Bash] Ran a command {"command": "cd /home/claude/work && rm -rf u3 && cp -r u2 u3 && sed \"s#'u/ppt/#'u3/ppt/#g\" consistency.py > cons3.py && python3 cons3.py >/dev/null && python3 - <<'E'\nsrc=open('cons3.py').read().split('log=[]')[0]\nexec(src)\napply('slide9.xml',[(N('Shape 4','Shape 5'), lambda sp: setg(sp,y=1.02,h=0.86)),(N('Text 6'), lambda sp: setg(sp,y=1.07)),(N('Text 7'), lambda sp: setg(sp,y=1.27)),(N('Text 8'), lambda sp: setg(sp,y=1.64)),(N('Text 9'), lambda sp: setg(sp,y=1.17)),(N('Text 10'), lambda sp: setg(sp,y=1.4)),(N('Shape 41'), lambda sp: setg(sp,y=1.88,h=0.48))])\nfor f in ['slide2.xml','sl

[truncated: 523 more characters omitted]

> [tool result: Bash]
> Files u/ppt/embeddings/Microsoft_Excel_Worksheet3.xlsx and u3/ppt/embeddings/Microsoft_Excel_Worksheet3.xlsx differ
> u/ppt/embeddings/Microsoft_Excel_Worksheet3.xlsx

Every slide, chart and layout file matches exactly. The only difference is the chart's embedded spreadsheet, and that comes down to file timestamps from re-saving it. Checking its values to be sure:

> [tool: Bash] Ran a command {"command": "cd /home/claude/work && python3 -c \"\nimport openpyxl\nfor d in ['u','u3']:\n    ws=openpyxl.load_workbook(d+'/ppt/embeddings/Microsoft_Excel_Worksheet3.xlsx').active\n    print(d,[[c.value for c in r] for r in ws.iter_rows()])\"\nrm -rf u && mv u2 u && rm -f final.pptx && (cd u && zip -qXrDy ../final.pptx .) && S=/root/.claude/skills/synced/2fc563ca-eecb-4d1c-9b34-557b50a91d52_b2b5e710-7020-4d56-aeb8-a34e6a92d974/pptx && python $S/scripts/office/validate.py final.pptx --original sugg.pptx | tail -1 && cp final.pptx /mnt/user-data/outputs/Agnico_Eagle_Ghana_Group6_Slides_Final.pp

[truncated: 395 more characters omitted]

> [tool result: Bash]
> u [[None, 'Output (Moz)'], ['Large-scale mining', 2.83], ['Artisanal & small-scale', 3.11]]
> u3 [[None, 'Output (Moz)'], ['Large-scale mining', 2.83], ['Artisanal & small-scale', 3.11]]
> All validations PASSED!
>   Text 11                (0.79, 2.11, 1.91, 0.19) sz=[11.0] none_sz=0 faces=['Georgia'] | Key components of state take
>   Text 15                (0.85, 3.08, 1.12, 0.26) sz=[15.75] none_sz=0 faces=['Georgia'] | 35%
>   Text 16                (0.88, 3.4, 1.06, 0.38) sz=[10.0] none_sz=0 faces=['Georgia'] | Corporate|income tax

> [tool: SendUserFile] Shared files {"caption": "Restored to the version right before the consistency pass", "display": "attach", "files": ["/mnt/user-data/outputs/Agnico_Eagle_Ghana_Group6_Slides_Final.pptx"], "status": "normal"}

> [tool result: SendUserFile]
> 1 file delivered to user.
>   /mnt/user-data/outputs/Agnico_Eagle_Ghana_Group6_Slides_Final.pptx → file_uuid: 8fd73a84-36a6-46b6-95dc-02389a39feb9
> Each file shows as a card whose position relative to your text depends on the app the user is reading in, so refer to a file by its name, never as above or below.

I've undone the whole consistency pass, so the deck is back to the version right after the slide 6 respacing.

**Back to how they were before the pass:**
- **Fonts:** slide 11 is in Georgia again, the cover subtitle in Arial, and "Questions?" in Montserrat.
- **Text sizes:** headline numbers, labels, box headers, body text and chart text are back to their earlier sizes.
- **Layout:**
  - On slides 3–5, the number blocks are back where they were.
  - On slide 11, the bar and labels moved back up.
  - The "Overall" box on slide 12 is its earlier size.
  - The black-box text on slides 3 and 16 is top-aligned again.

**Everything from before the pass is still in place:**
- the content and source fixes
- the risk-table ratings
- 20pt titles
- the earlier visual fixes
- the slide 6 respacing

I didn't keep a separate copy of the earlier version, so I rebuilt it by replaying each edit in order. To check it, I ran the consistency pass on the rebuild: the result matched the deck I'd just undone, file for file. The only difference was the chart's embedded spreadsheet, whose values were identical — the file just had a different save timestamp.

The two overlap causes I found in that pass are back too: the Georgia labels in tight boxes on slide 11, and the undersized number boxes on slides 3–5. If they show up in your preview, I can fix just those two without touching anything else.

### Afraaz (2026-11-19 01:11)

for this version, what was changed from the original slides

### Claude (2026-11-19 01:12)

> [tool: Bash] Ran a command {"command": "cd /home/claude/work && S=/root/.claude/skills/synced/2fc563ca-eecb-4d1c-9b34-557b50a91d52_b2b5e710-7020-4d56-aeb8-a34e6a92d974/pptx && python -I $S/scripts/slide_text.py final.pptx > cur.md && diff sugg.md cur.md", "description": "Diff current deck text against suggested-changes deck"}

> [tool result: Bash]
> 81c81
> < Sources: U.S. Department of State (2026); Bloomberg (2026); Ghana Business News (2026).
> ---
> > Sources: U.S. Department of State (2026); Zurek (2026); Ghana Business News (2026).
> 101c101
> < Sources: U.S. Department of State (2026); Bloomberg (2026); Ghana Business News (2026).
> ---
> > Sources: U.S. Department of State (2026); Zurek (2026); Citi Newsroom (2026); Global Affairs Canada (2023).
> 220c220
> < Other relevant fiscal terms
> ---
> > Other fiscal terms
> 253c253
> < # Industry Analysis: record output of 6.0 Moz in 2025
> ---
> > # Industry Analysis: record output of 5.94 Moz in 2025
> 255c255
> < ### Chart: Ghana gold production, 2025 (Moz): 6.0 total
> ---
> > ### Chart: Ghana gold production, 2025 (Moz) 5.94 total
> 259,260c259,260
> < | Large-scale mining | 2.9 |
> < | Artisanal & small-scale | 3.1 |
> ---
> > | Large-scale mining | 2.83 |
> > | Artisanal & small-scale | 3.11 |
> 268c268
> < Sources: MINING.COM (2026); Galiano Gold Inc. (2026); group analysis.
> ---
> > Sources: TRT Afrika (2026); Galiano Gold Inc. (2026); group analysis.
> 276c276
> < | Newmont Gold Fields AngloGold Ashanti | Zijin Mining Shandong Gold | Perseus Mining Asante Gold | 52% of 2025 output (3.1 Moz) |
> ---
> > | Newmont Gold Fields AngloGold Ashanti | Zijin Mining Shandong Gold | Perseus Mining Asante Gold | 52% of 2025 output (3.11 Moz) |
> 279c279
> < Sources: Company filings; MINING.COM (2026); group analysis.
> ---
> > Sources: Company filings; TRT Afrika (2026); group analysis.
> 287c287
> < Record 6.0 Moz output
> ---
> > Record 5.94 Moz out
>
> [truncated: 746 more characters omitted]

Here's everything I changed compared with your suggested-changes deck (Agnico_Eagle_Ghana_Group6_Slides_Suggested_Changes.pptx), which is what I started from.

**Content and sources**

| Slide | Before | Now |
|---|---|---|
| 5 | Source: Bloomberg (2026) | Zurek (2026) |
| 6 | Source: Bloomberg (2026) | Zurek (2026); Citi Newsroom (2026); Global Affairs Canada (2023) |
| 13 | Title "record output of 6.0 Moz" | "5.94 Moz" |
| 13 | Chart: 6.0 total, 2.9 / 3.1 | 5.94 total, 2.83 / 3.11. The chart title is now two lines, with "5.94 total" on the second |
| 13 | Source: MINING.COM (2026) | TRT Afrika (2026) |
| 14 | "52% of 2025 output (3.1 Moz)" | "(3.11 Moz)" |
| 14 | Source: MINING.COM (2026) | TRT Afrika (2026) |
| 15 | "Record 6.0 Moz output" | "Record 5.94 Moz output" |
| 17 | Tax increases: Medium / High | Medium-high / High |
| 17 | Galamsey and community: Medium / High | Medium-high / Medium |
| 11 | "Other relevant fiscal terms" | "Other fiscal terms", so it fits on one line |
| 19 | Bloomberg reference ("[Article title to confirm]") | Removed |
| 20 | MINING.COM reference | Removed |

**Font sizes**
- **Titles:** all slide titles are now 20pt. Slides 2, 4, 10, 16, 17 and 20 were 18pt, and slide 11 was 17pt.
- **Slide 6:** the grey lines under the labels went from 11pt to 12pt, and "CAGE distance, Canada to Ghana" from 10.5pt to 12pt.
- **Slide 7:** "L.I. 2431" and its label now match the "13%" column next to it (34pt and 12.5pt).
- **Slide 11:** the tiny labels went from about 7–8.5pt up to about 9.5–11pt. The title no longer auto-shrinks to fit.

**Layout**
- **Slide 6:** respaced the number blocks and the CAGE row so the text has room.
- **Slide 10:**
  - The title is now left-aligned like the other slides, narrowed so "long-term" doesn't split across lines.
  - The chart caption is now in Garamond like the rest of the deck, on one line.
- **Slides 11, 14 and 15:** titles moved to the same position as the other slides.
- **Slide 12:** removed the faint outline of the empty box in the bottom-right corner.
- **Slide 15:** the "Key risks" bullet spacing now matches the "Key opportunities" column.

Everything else is exactly as in your suggested-changes deck, including the "Insert Ivey logo" box on the cover.

If by "original slides" you meant the October deck, most of the differences from that one came from your group's suggested changes, not from me. Those include the agenda, removing the entry-mode slides, and the new Ghana background, recommendation and risk slides. I can list those too if you want.

### Afraaz (2026-11-19 01:15)

no i want to compare to the original slides

### Claude (2026-11-19 01:16)

> [tool: Bash] Ran a command {"command": "cd /home/claude/work && cat orig.md | grep -v '^$' | head -400", "description": "Show original October deck text"}

> [tool result: Bash]
> <!-- Slide number: 1 -->
> ![Open-pit gold mine, dimmed](Image 0)
> ![Agnico Eagle logo](Picture 17)
> Agnico Eagle in Ghana
> Volta Advisory Partners   -   October 8, 2026
> Group #6: Ethan Sullivan, Foster Deighton, Afraaz Haji, Daniel Chikezie
> ### Notes:
> PRESENTER A | 0:10 Good morning. We are Volta Advisory Partners. Agnico Eagle asked us whether Ghana should be its first African investment, and how to enter if so.
> <!-- Slide number: 2 -->
> # Ghana would be Agnico Eagle's first African mine
> 2nd
> 11th
> 22nd
> 53rd
> Ontario
> Finland
> Quebec
> Ghana
> Agenda
> Business Environment
> Investment & Trade Policy
> Starting in Ghana
> Industry & Competition
> Conclusion & Recommendation
> Our answer: enter, with a Ghanaian partner, by acquisition.
> Sources: Agnico Eagle Mines Limited (n.d.); Fraser Institute (2026).
> 2
> <!-- Slide number: 3 -->
> # Business Environment: A stable democracy with a recovering economy 
> ![](Graphic 15)
> ![](Graphic 10)
> ![](Graphic 14)
> Social/Labour
> Political
> Economic
> 6%
> 9th
> 32.4%
> Real GDP growth, 2025
> Consecutive Credible Election
> Youth Unemployment
> Up from 2.9% in 2023
> December 2024
> Drives illegal mining
> 3
> Sources: U.S. Department of State (2026); Bloomberg (2026); Ghana Business News (2026).
> <!-- Slide number: 4 -->
> # Business Environment: infrastructure, currency and regional position
> ![](Graphic 18)
> ![](Graphic 22)
> ![](Graphic 20)
> 2
> 5.0%
> -9.5%
> Deep-water ports: Tema, Takoradi
> Inflation, August 2026
> Cedi against the dollar, 2026
> Rising power tariffs; unreliable supply
> Down from 54% in De
>
> [truncated: 7125 more characters omitted]

> [tool: Bash] Ran a command {"command": "cd /home/claude/work && rm -rf o0 && mkdir o0 && python3 -c \"import zipfile;zipfile.ZipFile('orig.pptx').extractall('o0')\" && python3 audit.py o0 | grep -E \"=====|Title 1|TextBox 1[13]|Group|Text 1 \" | sed 's/  */ /g' | cut -c1-120", "description": "Check original deck title sizes and cover text"}

> [tool result: Bash]
> ===== 1 slide1.xml
>  TextBox 11 (0.56, 2.7, 8.8, 0.5) sz=[30.0] none_sz=0 faces=['Garamond'] | Agnico Eagle in Ghana
>  TextBox 13 (0.56, 3.29, 8.8, 0.19) sz=[11.0] none_sz=0 faces=['(inherit)', 'Arial'] | Volta Advisory Partners - October
>  TextBox 15 (0.56, 4.81, 8.8, 0.17) sz=[10.0] none_sz=0 faces=['(inherit)', 'Arial'] | Group #6: Ethan Sullivan, Foster 
> ===== 2 slide2.xml
>  Title 1 (0.76, 0.32, 8.11, 0.8) sz=[18.0] none_sz=0 faces=['Garamond'] | Ghana would be Agnico Eagle's first African mi
> ===== 3 slide3.xml
>  Title 1 (0.76, 0.32, 7.7, 0.8) sz=[18.0] none_sz=0 faces=['Garamond'] | Business Environment: A stable democracy with a
> ===== 4 slide4.xml
>  Title 1 (0.76, 0.32, 7.7, 0.8) sz=[18.0] none_sz=0 faces=['Garamond'] | Business Environment: infrastructure, currency 
> ===== 5 slide5.xml
>  Title 1 (0.76, 0.32, 7.7, 0.8) sz=[18.0] none_sz=0 faces=['(inherit)'] | Business Practices: land, labour and community
> ===== 6 slide6.xml
>  Title 1 (0.76, 0.32, 7.7, 0.8) sz=[18.0] none_sz=0 faces=['Garamond'] | Investment Policy: Open to investors, but prote
> ===== 7 slide7.xml
>  Title 1 (0.76, 0.32, 7.7, 0.8) sz=[18.0] none_sz=0 faces=['(inherit)'] | Trade Policy: treaty gaps, import duties and s
> ===== 8 slide8.xml
>  Title 1 (1.55, 0.3, 6.91, 0.64) sz=[18.0] none_sz=0 faces=['Garamond'] | Mining entry requires five sequential approval
> ===== 9 slide9.xml
>  Title 1 (0.8, 0.15, 7.66, 0.62) sz=[17.0] none_sz=0 faces=['Garamond'] | Ghana captures ~57–60% of mining economics, 
> ===== 10 slide10.xml
>  Ti
>
> [truncated: 1458 more characters omitted]

Your original October deck had 17 slides; this version has 20. Here's every difference, slide by slide in the current order.

**Changes on every slide**
- **Titles:** all 20pt, up from 18pt (slide 11's was 17pt).
- **Sources line:** 8.5pt on every slide. On four slides (Porter, Conclusion and the two entry-mode slides) it used to be 7.5pt.

**Slide by slide**

| Now | Was | What changed |
|---|---|---|
| 1. Cover | 1 | "October 8, 2026" became "Fall 2026 (November 19, 2026)". "Group 6" got its own large line, with names below and a new course and school line (Doing Business in Africa, Ivey/Western). The text is bigger (11pt and 10pt became 14, 22, 15 and 13pt), and there's a new "Insert Ivey logo" box. Speaker note: dropped "and how to enter if so". |
| 2. Agenda | (new) | New numbered agenda slide. It replaces the small chevron agenda strip that was on old slide 2. |
| 3. First African mine | 2 | Chevron agenda strip removed. "Our answer: enter, with a Ghanaian partner, by acquisition" became "Agnico Eagle should enter Ghana, on terms that protect its low-risk model." |
| 4. Ghana at a glance | (new) | New slide covering gold, history and people, plus location and main exports. |
| 5. PESTEL | 3 | Title now says "(PESTEL)". Source changed from Bloomberg to Zurek (2026). |
| 6. PESTEL and CAGE | 4 | Title now says "(PESTEL and CAGE)". Sources changed from Bloomberg and Ghana Business News to Zurek, Citi Newsroom and Global Affairs Canada. Grey lines and the CAGE label are slightly bigger, and the slide is respaced. |
| 7. Business practices | 5 | "L.I. 2431" and its label resized to match the "13%" column. |
| 8. Investment policy | 6 | Source changed from Reuters (2026c) to Reuters (2026a). |
| 9. Trade policy | 7 | Sources renamed: Newmont became Newmont Corporation, Graphic Online (2026b) became Addae (2026), and Reuters (2026c) became (2026a). |
| 10. Mining entry | 8 | New note: "Update: revised bill expected to restore the 20-year cap (Reuters, 2026b)". Sources: Citi Newsroom (2026b) became Otchere (2026), and Reuters became (2026a, 2026b). The title is left-aligned instead of centered, and the chart caption is now in Garamond. |
| 11. Fiscal | 9 | "Other relevant fiscal terms" became "Other fiscal terms". Small labels enlarged. Sources: Minerals Commission now has "(n.d.)", and Graphic Online became Addae. |
| 12. Porter's Five Forces | 12 (moved earlier) | New title, "Industry Analysis: Porter's Five Forces". Ratings changed: new entrants from low–moderate to **medium**, suppliers from moderate to **high**, rivalry from moderate–high to **high (for assets)**, buyers from "rising on terms" to **medium**. New "Overall: moderately unattractive" box. Source changed from Graphic Online to Addae. |
| 13. Gold output | 10 | Title changed from "Industry Structure … 6.0 Moz" to "Industry Analysis … 5.94 Moz". Chart changed from 6.0, 2.9 and 3.1 to 5.94, 2.83 and 3.11. Source changed from MINING.COM to TRT Afrika. |
| 14. Who competes | 11 | Title changed from "Competition: the competitive landscape in Ghanaian gold" to "Industry Analysis: who competes in Ghana". 3.1 Moz became 3.11 Moz, and the source changed to TRT Afrika. Title moved up to the standard position. |
| 15. Conclusion | 13 | "Record 6.0 Moz" became "5.94 Moz". "Acquisition routes opening" became "Assets changing hands now". Bullet spacing evened out, and the title moved up. |
| 16. Recommendation | (new) | Replaces old slide 14 (entry-mode evaluation). It recommends entering, with four reasons and a "what would change our view" line. |
| 17. Risks and mitigations | (new) | Replaces old slide 15 (partnered acquisition in three phases). Table of five risks with likelihood, impact and how to mitigate each. |
| 18. Questions | 16 | No change. |
| 19–20. References | 17 | One short "Appendix" list became two pages of full APA references. Removed: Bloomberg, MINING.COM, Barrick, Mining Technology, and the Graphic Online and Citi entries, which were renamed to the actual authors. Added: Addae, Asante, Ghana's population (GhanaWeb), Maier, Act 703, L.I. 2431, Otchere, Reuters a and b, TRT Afrika and Zurek. New footnote: "Full references with links are in the report." |

**Removed entirely**
- Old slide 14, "Recommendation: evaluation of entry modes"
- Old slide 15, "Recommendation: a partnered acquisition in three phases"

**Same as the original**

These are content items, all on slides that otherwise changed:
- "Up from 2.9% in 2023"
- CAGE cultural "low"
- 2 deep-water ports
- 80% land held by stools and families
- 13% unemployment
- the ~57–60% state take
- the three class readings on the Conclusion slide

### Afraaz (2026-11-19 01:41)

why did you add the update note on slide 10. why did you add overall for proters slide?

### Claude (2026-11-19 01:41)

I didn't add either of them. Both were already in your suggested-changes deck, the one I started from. My table above compared the current deck with the October original, so it showed changes from both rounds of editing without saying which came from your group's suggested changes and which came from me. That's why it looked like I'd added them.

Here's why they're probably there and how they line up with the report and the professor's feedback:

- **Slide 10, the "Update" note** ("revised bill expected to restore the 20-year cap, Reuters 2026b"): the final report says the same thing. In October 2026, officials said the draft mining bill would be replaced with a revised one that restores the 20-year lease maximum. The chart beside it still shows the 15-year draft figure, so the note stops the slide from looking out of date. It's also why Reuters (2026b) is in the references.
- **Slide 12, the "Overall: moderately unattractive" box:** this follows the professor's feedback directly. He said he was pleased you concluded the industry is moderately unattractive, that many groups skip the conclusion, and that the conclusion is the one thing he wants to see. The original Porter slide showed the five ratings but never stated an overall verdict. The box matches the report's Five Forces conclusion word for word.

My only change to slide 12 was removing the faint outline from the empty box in the bottom-right corner. On slide 10, I left-aligned the title and changed the chart caption's font.

I'd keep both, but I can remove either one if you'd rather.

### Afraaz (2026-11-19 01:47)

should we keep those or remove them. do they follow his feedback

### Claude (2026-11-19 01:47)

Keep both. Neither goes against his feedback, and the Porter box responds to it directly.

**"Overall: moderately unattractive" (slide 12): keep it.** This is the most direct response to his feedback in the deck. He praised the report for concluding that the industry is moderately unattractive. He said many groups present Porter's without a conclusion, and that the conclusion is the only thing he actually wants to know. He also corrected the wording: the *industry*, not the structure, is moderately unattractive, and the box says "Overall", which fits that. The original slide showed the five ratings with no verdict, so without the box the slide repeats the mistake he called out in other groups. The box also bridges to the recommendation: "entry pays only with a low-cost asset" sets up why you still say go.

**"Update" note (slide 10): keep it, but it's for accuracy, not a feedback item.** His feedback didn't touch this slide. The note is there because the chart's last bar shows a 15-year lease cap from the draft bill. Without the note, the slide implies 15 years is the expected outcome, which contradicts your report, where the revised bill restores 20 years. He'll have the report in front of him, so the two should agree. It's one short line, so it doesn't overload the slide, which he said to avoid.

One thing to watch: the note is 10.5pt italic, one of the smaller pieces of text in the deck, and he complained specifically about small fonts. If you want, I can bump just that note to 12pt.

### Afraaz (2026-11-19 01:59)

slides: https://iveyca-my.sharepoint.com/:p:/r/personal/ahaji_hba2027_ivey_ca/_layouts/15/Doc.aspx?sourcedoc=%7B0D8EFBCA-C3A2-42DD-8CA8-9FD9D874AF1D%7D&file=Agnico_Eagle_Ghana_Group6_Slides_Suggested_Changes.pptx&action=edit&mobileredirect=true&wdPreviousSession=e5442d93-62df-49c0-b3fd-65d7aa828fb2&wdPreviousSessionSrc=AppHomeWeb&share=cQrK-44NosPdQoyon9nYdK8dEgUD6tHxkxdSak-iCimDWxVkCA

report: https://iveyca-my.sharepoint.com/:w:/r/personal/ahaji_hba2027_ivey_ca/_layouts/15/doc2.aspx?sourcedoc=%7B76E20F8A-147E-43C6-B50E-FA922E137974%7D&file=Agnico_Eagle_Ghana_Group6_Report_Tracked_Changes.docx&action=default&mobileredirect=true&wdPreviousSession=5c1eccaa-82bb-4004-8eda-8d496b63eaae&wdPreviousSessionSrc=AppHomeWeb&usid=b3521131-b9d0-4e8f-8233-cb6dfa566c1d


you have access to both the final report and slides via the links. check everything through. what still needs to be done/fixed.
