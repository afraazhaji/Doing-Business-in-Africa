# Professor feedback slide revisions: transcript part 3

Parent: [2026-11-19-professor-feedback-slide-revisions.md](../2026-11-19-professor-feedback-slide-revisions.md)

### Afraaz (2026-11-19 00:33)

heres the first draft. did it align with the original slides? are they the same things that dont align from before that dont align now

> [file: Agnico_Eagle_Ghana_Group6_Report_1st_Draft.pdf]

### Claude (2026-11-19 00:34)

> [tool: Bash] Ran a command {"command": "cd /home/claude/work && pdftotext -layout /mnt/user-data/uploads/32c1f5af-Agnico_Eagle_Ghana_Group6_Report_1st_Draft.pdf draft1.txt && wc -lc draft1.txt && grep -n -iE \"bloomberg|2\\.9|cultural|6\\.0|5\\.94|2\\.83|3\\.11|mining\\.com|57|58%|60%|80%|stool|13%|unemploy|amankwah|vidal|beamish|state take|government take|entrant|supplier|rival|buyer|substitut|unattractive|low.moderate|deep-water|tema|ports|4\\.8|gdp\" draft1.txt | head -80", "description": "Extract first draft text and search for the mismatched figures"}

> [tool result: Bash]
> 687 46400 draft1.txt
> 38:Why Ghana is worth the effort. Ghana is Africa’s largest gold producer, at 5.94 million ounces
> 64:asset, not by bidding against state-backed rivals for scarce licences.
> 87:continent’s top producer and has a deep supplier and skills base. With gold above US$4,500/oz
> 108:Economic        GDP growth 6% (2025), IMF projects ~4.8%                Recovery is real but
> 114:Social          Youth unemployment 32.4%; galamsey (illegal             Social licence must be
> 129:           Oct 2026) (Mining.com.au, 2026).                             compliance stakes.
> 145:outflows (Citi Newsroom, 2026c). Implication: the macro trend supports entry, but the fiscal
> 149:nonetheless reports that investor confidence has been hurt by government efforts to “extract
> 154:    but not freehold, and clear title may be impossible to establish. Chiefs and stools are central
> 178:Cultural          English is the official language; Commonwealth and        Low–moderate
> 228:Gold Board (GoldBod), created in 2025, is the exclusive buyer and exporter of small-scale gold.
> 233:government require local processing and restrict unprocessed concentrate exports (Reuters,
> 274:Procurement List, some categories requiring Ghanaian-owned suppliers (U.S. Department of
> 285:tailings spill (Mining.com.au, 2026). Galamsey encroachment on licensed concessions is a
> 320:of profitability (L.I. 2517, 2025). Newmont reports the regime took effect in early March 2026
> 334:Ghana one of the larger government takes amo
>
> [truncated: 2356 more characters omitted]

> [tool: Read] Read a file {"file_path": "/home/claude/work/draft1.txt"}

> [tool result: Read]
> 1	                             Volta Advisory Partners
> 2	     Should Agnico Eagle Enter Ghana’s Gold Mining Industry?
> 3	
> 4	                      Country and Industry Assessment — First Draft
> 5	
> 6	
> 7	                        Prepared for: Agnico Eagle Mines Limited
> 8	                                   Prepared by: Group 6
> 9	              Daniel Chikezie · Foster Deighton · Afraaz Haji · Ethan Sullivan
> 10	       Doing Business in Africa (4668-1) — Ivey Business School, Western University
> 11	                                      October 1, 2026
> 12	
> 13	
> 14	Contents
> 15	                    Executive Summary
> 16	                    1. Introduction and Scope
> 17	                    2. Country and Regional Business Environment (PESTEL, CAGE)
> 18	                    3. Investment and Trade Policy
> 19	                    4. Starting and Operating a Mining Business
> 20	                    5. The Fiscal System
> 21	                    6. Transferring Profits to Canada
> 22	                    7. The Gold Industry and Competitive Landscape
> 23	                    8. Industry Structure: Porter’s Five Forces
> 24	                    9. Opportunities, Risks and Integrated Assessment
> 25	                    10. Entry Mode, Recommendation and Conditions for Entry
> 26	                    References
> 27	
> 28	
> 29	
> 30	
> 31	                                             1
> 32	
> Executive Summary
> 33	Recommendation: enter Ghana in stages. Ghana has world-class gold geology, but in October
> 34	2026 it does not yet pass Agnic
>
> [truncated: 47217 more characters omitted]

> [tool: Bash] Ran a command {"command": "cd /home/claude/work && for k in Tema \"deep-water\" \"80%\" \"13%\" \"2.9%\" \"57\" \"Amankwah\" \"Bloomberg\" \"MINING.COM\" \"unreliable\"; do printf \"%-12s draft1=%s final=%s\\n\" \"$k\" $(grep -ci -- \"$k\" draft1.txt) $(grep -ci -- \"$k\" report.txt); done", "description": "Check which slide figures appear in each report version"}

> [tool result: Bash]
> Tema         draft1=0 final=0
> deep-water   draft1=0 final=0
> 80%          draft1=0 final=0
> 13%          draft1=0 final=0
> 2.9%         draft1=0 final=0
> 57           draft1=1 final=2
> Amankwah     draft1=0 final=0
> Bloomberg    draft1=0 final=0
> MINING.COM   draft1=10 final=7
> unreliable   draft1=0 final=0

No, the original slides didn't fully match the first draft either. Most of the mismatches are the same ones as now, because the slides were built from facts that never made it into either version of the report.

**Mismatches in the original slides vs. the first draft that still remain:**

| Slide item (original deck) | First draft says | Status in the final deck |
|---|---|---|
| GDP "Up from 2.9% in 2023", sourced to Bloomberg | ~4.8% projected for 2026; Bloomberg is never cited | **Fixed** |
| CAGE cultural distance: "low" | "Low–moderate" | **Fixed** |
| "Record 6.0 Moz"; chart shows 2.9 and 3.1 | 5.94 Moz, split 2.83 / 3.11 (TRT Afrika) | **Fixed** |
| Sources "Ghana Chamber of Mines via MINING.COM" | Not in the draft's references | **Fixed** |
| "~57–60% state take" (fiscal slide and Conclusion) | Only "one of the larger government takes", no number | **Still there** |
| 80% of land held by stools/families; 13% unemployment (Q3 2025) | Not in the draft | **Still there** |
| "2 deep-water ports: Tema, Takoradi"; "unreliable supply" | Not in the draft | **Still there** (I missed this one last time) |
| Conclusion cites Amankwah-Amoah, Fernández Vidal, Lin/Beamish | Not in the draft's references | **Still there** |

So the four remaining items have never been backed by either report. The 57–60% state take is the one most likely to get a question, since it's a headline number on two slides.

**Mismatches that only existed in the original deck and are already gone:**
- **Porter's Five Forces ratings:** The original slide had new entrants as low–moderate, suppliers moderate, rivalry moderate–high and buyers as "rising on terms". The draft said medium, high, high (for assets) and medium. Your suggested-changes deck already uses the report's ratings and adds the "moderately unattractive" conclusion.
- **Headline answer:** The slide said "enter, with a Ghanaian partner, by acquisition." The draft actually recommended a staged entry: a small position now, then a major commitment only after the new mining law passes.
- **Entry-mode slides:**
  - The table rated acquisition legitimacy "Low" and the JV as "Fast". The draft says "Medium" and "Staged".
  - The three phases used fixed 0–12 and 12–24 month windows. The draft ties Stage 2 to the law being final, and Stage 3 to building a West Africa cluster.
  - These slides are gone now, so it no longer matters.

**One mismatch is new:** the risk table on slide 17 (tax increases and galamsey ratings) only appeared when your group added that slide. The first draft's risk table had the same ratings as the final report, so the new slide just copied them wrong. That's fixed in the final deck.

### Afraaz (2026-11-19 00:36)

if they mismatched before, leave them mismatched.

### Claude (2026-11-19 00:37)

I'll undo the fixes for anything that was already mismatched in the original deck. The font-size changes and the risk-table correction stay, since that table's mismatch was new.

> [tool: Bash] Ran a command {"command": "cd /home/claude/work && rm -rf s0 && mkdir s0 && python3 -c \"import zipfile;zipfile.ZipFile('sugg.pptx').extractall('s0')\" && \\\nfor f in ppt/slides/slide3.xml ppt/slides/slide10.xml ppt/slides/slide11.xml ppt/slides/slide13.xml ppt/slides/slide17.xml ppt/slides/slide22.xml ppt/charts/chart4.xml ppt/embeddings/Microsoft_Excel_Worksheet3.xlsx; do cp s0/$f u/$f; done && python3 - <<'E'\nimport re\np='u/ppt/slides/slide4.xml'; x=open(p,encoding='utf-8').read()\nx=x.replace('Zurek (2026); Citi Newsroom (2026); Global Affairs Canada (2023).','Bloomberg (2026); Ghana Business News (2

[truncated: 788 more characters omitted]

> [tool result: Bash]
> All validations PASSED!
> 220c220
> < Other relevant fiscal terms
> ---
> > Other fiscal terms
> 322c322
> < | Further tax increases | Medium / High | Evaluate projects at a 12% royalty plus a buffer; seek a stability clause; target low-cost deposits |
> ---
> > | Further tax increases | Medium-high / High | Evaluate projects at a 12% royalty plus a buffer; seek a stability clause; target low-cost deposits |
> 325c325
> < | Galamsey and community incidents | Medium / High | Community agreements early; security partnerships; best-practice tailings |
> ---
> > | Galamsey and community incidents | Medium-high / Medium | Community agreements early; security partnerships; best-practice tailings |

> [tool: Bash] Ran a command {"command": "cd /home/claude/work && cp final.pptx /mnt/user-data/outputs/Agnico_Eagle_Ghana_Group6_Slides_Final.pptx && S=/root/.claude/skills/synced/2fc563ca-eecb-4d1c-9b34-557b50a91d52_b2b5e710-7020-4d56-aeb8-a34e6a92d974/pptx && python -I $S/scripts/office/soffice.py --headless --convert-to pdf final.pptx >/dev/null 2>&1 && rm -f r-*.jpg && pdftoppm -jpeg -r 50 final.pdf r && python3 -c \"\nfrom PIL import Image;import glob\nfs=sorted(glob.glob('r-*.jpg'));ims=[Image.open(f) for f in fs];w,h=ims[0].size\ng=Image.new('RGB',(w*4,h*5),'white')\n[g.paste(im,((i%4)*w,(i//4)*h)) for i,im in enum

[truncated: 106 more characters omitted]

> [tool: Read] Read a file {"file_path": "/home/claude/work/grid_final.jpg"}

> [tool result: Bash]
> (Bash completed with no output)

> [tool result: Read]

> [tool: SendUserFile] Shared files {"files": ["/mnt/user-data/outputs/Agnico_Eagle_Ghana_Group6_Slides_Final.pptx"], "status": "normal", "caption": "Updated: mismatches that were already in the original deck are back as they were", "display": "attach"}

> [tool result: SendUserFile]
> 1 file delivered to user.
>   /mnt/user-data/outputs/Agnico_Eagle_Ghana_Group6_Slides_Final.pptx → file_uuid: ea519bf9-7c2b-4fcf-a403-2578cad3c268
> Each file shows as a card whose position relative to your text depends on the app the user is reading in, so refer to a file by its name, never as above or below.

I've undone those fixes, so everything that was already mismatched in the original deck reads as it did before: Bloomberg and "Up from 2.9% in 2023", cultural distance "low", 6.0 Moz with the 2.9/3.1 chart, and the MINING.COM sources and references. All the slide text now matches your suggested-changes deck except two things:

- **Risk table (slide 17):** Tax increases is now "Medium-high / High" and galamsey is "Medium-high / Medium". I kept this fix because the mismatch was new — the original deck had no risk table.
- **Fiscal slide label:** "Other relevant fiscal terms" is now "Other fiscal terms" so it fits on one line at the bigger font size.

The font changes for the professor's "fonts too small" point are also still in: every title is 20pt, and the small labels on the fiscal slide and slide 6 are bigger.

Two things now show on screen that you might not want to present:
- The Bloomberg entry in References (1 of 2) reads "[Article title to confirm]".
- The cover still has the "Insert Ivey logo" box.

### Afraaz (2026-11-19 00:37)

now before you fix the mismatches, tell me what they are, what slide they are on, and if they are contradicting

### Claude (2026-11-19 00:38)

Here's every place the current deck doesn't match the final report. None of them have been fixed yet.

"Contradicts" means the report gives a different fact. "Not in report" means the report says nothing about it, so it isn't wrong, just unsupported.

| # | Slide | What the slide says | What the report says | Contradicts? |
|---|---|---|---|---|
| 1 | 5 (PESTEL) | GDP 6%, "Up from 2.9% in 2023" | No 2023 figure. It gives 6% in 2025 and ~4.8% projected for 2026 | **No**, not in report |
| 2 | 5 and 6 (sources) | Cites Bloomberg (2026) | Bloomberg is never cited. The reference on slide 19 still reads "[Article title to confirm]" | **No**, but it's a source the report doesn't use |
| 3 | 6 (PESTEL and CAGE) | CAGE cultural distance: "low" | "Low to moderate" | **Yes**, mildly |
| 4 | 6 | "2 deep-water ports: Tema, Takoradi" | Never mentions ports | **No**, not in report |
| 5 | 7 (Business practices) | 80% of land held by stools, skins and families | No figure | **No**, not in report |
| 6 | 7 | 13% unemployment (Q3 2025) | Only youth unemployment (32.4%) | **No**, not in report |
| 7 | 11 (Fiscal) | State takes ~57–60% (~58%), investor ~42% | No number. Says Ghana has "one of the larger government takes" and that the level matters less than how unpredictable it is | **No**, not in report |
| 8 | 13 (Industry output) | Title and chart: 6.0 Moz total | 5.94 Moz | **Rounding only**, but slides 4 and 16 say 5.94, so the deck disagrees with itself |
| 9 | 13 | Chart: large-scale 2.9 Moz | 2.83 Moz, which rounds to 2.8 | **Yes** |
| 10 | 13 | Chart: artisanal 3.1 Moz | 3.11 Moz | No, rounding |
| 11 | 13 | "8 major mine clusters, from Obuasi to Chirano" | "Roughly a dozen mines" across four regions | **No**, it counts something different, but the two numbers could look inconsistent if asked |
| 12 | 13 and 14 (sources) | MINING.COM (2026), also listed in references on slide 20 | The report cites TRT Afrika for these figures, and MINING.COM isn't in its references | **No**, but it's a source the report doesn't use |
| 13 | 15 (Conclusion) | "Record 6.0 Moz output" | 5.94 Moz | **Rounding only** (same as #8) |
| 14 | 15 | "57–60% state take" | No number | **No** (same as #7) |
| 15 | 15 (sources) | Amankwah-Amoah et al. (2023), Fernández Vidal (2020), Lin, Beamish & Beamish (2022) | None of these are in the report's references | **No**, but they're sources the report doesn't use |

**Actual contradictions:**
- **#9, large-scale output:** the chart says 2.9 Moz, but the report's 2.83 rounds to 2.8.
- **#3, cultural distance:** the slide says "low", but the report says "low to moderate".
- **#8 and #13, total output:** 6.0 Moz isn't strictly wrong, but other slides say 5.94, so the deck disagrees with itself.

Everything else is extra detail or a source that only appears in the slides. That's fine to present, but the professor could ask where it came from. The 57–60% state take is the most exposed because it headlines two slides.

Which ones do you want fixed?

### Afraaz (2026-11-19 00:45)

what would you change for #2. what do you suggest we do for all the gold moz numbers? should we add mining.com ti the report?

### Claude (2026-11-19 00:45)

**#2, the Bloomberg citation (slides 5 and 6)**

My suggestion is to drop Bloomberg and use the report's own sources:

- **Slide 5 sources:** U.S. Department of State (2026); Ghana Business News (2026). Those already back GDP, the elections and youth unemployment in the report.
- **Slide 6 sources:** U.S. Department of State (2026); Zurek (2026); Citi Newsroom (2026); Global Affairs Canada (2023). Those back inflation, the cedi and CAGE in the report.
- **Slide 5 subline:** change "Up from 2.9% in 2023" to "~4.8% projected for 2026". The 2.9% probably came from Bloomberg, so once Bloomberg is gone it has no source. The 4.8% is already in the report's PESTEL exhibit.
- **Slide 19:** delete the Bloomberg reference, which still says "[Article title to confirm]".

The other option is to find the actual Bloomberg article and add it to the report. That's more work and gains nothing, because the report already sources every one of those facts.

**The gold output numbers**

Use the report's figures everywhere:

- **5.94 Moz total:** slide 13's title and chart title, and slide 15's "Record 6.0 Moz output". Slides 4 and 16 already say 5.94, so this just makes the deck consistent.
- **Slide 13 chart:** 2.83 Moz large-scale and 3.11 Moz artisanal.

6.0 isn't wrong as a rounded number. But showing "6.0" on one slide and "5.94" on the next makes it look like you're unsure of your own data. The 2.9 is the real problem, since 2.83 rounds to 2.8, not 2.9. If someone checks the chart against the report, it won't match.

**Should you add MINING.COM to the report?**

No. Change the slides to cite TRT Afrika (2026) instead. Here's why:

- TRT Afrika is already the report's source for these exact numbers, and it's already in both reference lists, so nothing new is needed.
- Every gold figure on slides 13 and 14 (5.94 total, the 3.11 / 2.83 split, artisanal at 52%) comes from TRT Afrika in the report.
- If MINING.COM is where the 2.9 came from, adding it would put two sources in your report that disagree on the same number. That's worse than having one.

That's three edits to sources (slides 13 and 14, plus removing MINING.COM from slide 20's references) and three edits to numbers (slide 13 title, slide 13 chart, slide 15). Want me to go ahead with these and #2?

### Afraaz (2026-11-19 00:49)

ok go ahead with these changes. for the source for the 2.9%, just source the site that gave us the 4.8% projected instead

### Claude (2026-11-19 00:49)

I'll make the edits. The 4.8% comes from Zurek (2026), which was "Graphic Online (2026c)" in the first draft, so slide 5 will cite that.

> [tool: Bash] Ran a command {"command": "cd /home/claude/work && python3 - <<'E'\nimport re\ndef sub(path, old, new):\n    x=open(path,encoding='utf-8').read(); assert x.count(old)==1,(path,old,x.count(old))\n    open(path,'w',encoding='utf-8').write(x.replace(old,new)); print('ok',path.split('/')[-1],'|',old[:45],'->',new[:45])\nS='u/ppt/slides/'; C='u/ppt/charts/chart4.xml'\n# #2 Bloomberg\nsub(S+'slide3.xml','Bloomberg (2026); Ghana Business News (2026).','Zurek (2026); Ghana Business News (2026).')\nsub(S+'slide3.xml','Up from 2.9% in 2023','~4.8% projected for 2026')\nsub(S+'slide4.xml','Bloomberg (2026); Ghana Busi

[truncated: 2099 more characters omitted]

> [tool result: Bash]
> ok slide3.xml | Bloomberg (2026); Ghana Business News (2026). -> Zurek (2026); Ghana Business News (2026).
> ok slide3.xml | Up from 2.9% in 2023 -> ~4.8% projected for 2026
> ok slide4.xml | Bloomberg (2026); Ghana Business News (2026). -> Zurek (2026); Citi Newsroom (2026); Global Af
> ok slide10.xml | 6.0 Moz in 2025 -> 5.94 Moz in 2025
> ok slide13.xml | 6.0 Moz output -> 5.94 Moz output
> ok chart4.xml | (Moz): 6.0 total -> (Moz): 5.94 total
> ok chart4.xml | <c:v>2.9</c:v> -> <c:v>2.83</c:v>
> ok chart4.xml | <c:v>3.1</c:v> -> <c:v>3.11</c:v>
> ok chart4.xml | formatCode="0.0" sourceLinked="0" -> formatCode="0.00" sourceLinked="0"
> ok slide10.xml | MINING.COM (2026); Galiano -> TRT Afrika (2026); Galiano
> ok slide11.xml | MINING.COM (2026); group -> TRT Afrika (2026); group
> removed ref in slide17.xml
> removed ref in slide22.xml
> All validations PASSED!
> 78c78
> < Up from 2.9% in 2023
> ---
> > ~4.8% projected for 2026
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
> 255
>
> [truncated: 1379 more characters omitted]

> [tool: Read] Read a file {"file_path": "/home/claude/work/qa_final.jpg"}

> [tool result: Read]

Slide 14 also says "3.1 Moz", so I'm changing that to 3.11 to match the rest.

> [tool: Bash] Ran a command {"command": "cd /home/claude/work && grep -c '(3.1 Moz)' u/ppt/slides/slide11.xml && sed -i 's/(3\\.1 Moz)/(3.11 Moz)/' u/ppt/slides/slide11.xml && rm -f final.pptx && (cd u && zip -qXrDy ../final.pptx .) && S=/root/.claude/skills/synced/2fc563ca-eecb-4d1c-9b34-557b50a91d52_b2b5e710-7020-4d56-aeb8-a34e6a92d974/pptx && python $S/scripts/office/validate.py final.pptx --original sugg.pptx | tail -1 && python -I $S/scripts/slide_text.py final.pptx | grep -nE \"Moz|6\\.0|2\\.9|Bloomberg|MINING\" ; cp final.pptx /mnt/user-data/outputs/Agnico_Eagle_Ghana_Group6_Slides_Final.pptx", "description": "Upd

[truncated: 67 more characters omitted]

> [tool result: Bash]
> 1
> All validations PASSED!
> 56:Record 5.94 Moz in 2025
> 253:# Industry Analysis: record output of 5.94 Moz in 2025
> 255:### Chart: Ghana gold production, 2025 (Moz): 5.94 total
> 257:| Category | Output (Moz) |
> 276:| Newmont Gold Fields AngloGold Ashanti | Zijin Mining Shandong Gold | Perseus Mining Asante Gold | 52% of 2025 output (3.11 Moz) |
> 287:Record 5.94 Moz output
> 308:Africa’s largest producer: a record 5.94 Moz in 2025

> [tool: SendUserFile] Shared files {"caption": "Bloomberg and MINING.COM are gone, and the gold figures now match the report", "display": "attach", "files": ["/mnt/user-data/outputs/Agnico_Eagle_Ghana_Group6_Slides_Final.pptx"], "status": "normal"}

> [tool result: SendUserFile]
> 1 file delivered to user.
>   /mnt/user-data/outputs/Agnico_Eagle_Ghana_Group6_Slides_Final.pptx → file_uuid: 5598ab80-2acd-4a34-b1ea-23211fba1d17
> Each file shows as a card whose position relative to your text depends on the app the user is reading in, so refer to a file by its name, never as above or below.

I've made those changes and checked each edited slide to make sure nothing overflows.

**Bloomberg (#2):**
- **Slide 5:** "Up from 2.9% in 2023" now reads "~4.8% projected for 2026", and the source is Zurek (2026) instead of Bloomberg.
- **Slide 6:** Bloomberg is replaced with Zurek (2026), Citi Newsroom (2026) and Global Affairs Canada (2023). Those are the report's sources for inflation, the cedi and CAGE.
- **References:** the Bloomberg "[Article title to confirm]" line is gone from slide 19.

**Gold numbers:**
- **Slide 13:** the title now says 5.94 Moz, and the chart shows 5.94 total, split 2.83 and 3.11.
- **Slide 14:** 3.1 Moz is now 3.11 Moz.
- **Slide 15:** 6.0 is now 5.94.
- Every gold figure in the deck now matches the report.

**MINING.COM:** Slides 13 and 14 now cite TRT Afrika (2026), and MINING.COM is gone from slide 20's references.

Two things to check yourself:
- **The 4.8% source.** I picked Zurek because your first draft cited it as "Graphic Online (2026c)" in the same PESTEL row as the 4.8%. But Zurek's article headline is about inflation, so quickly confirm the 4.8% projection is actually in it.
- **The cover's "Insert Ivey logo" box** still needs the actual logo.

Still unchanged from my earlier list:
- the 57–60% state take (slides 11 and 15)
- the 80% land and 13% unemployment figures (slide 7)
- "2 deep-water ports" (slide 6)
- cultural distance "low" (slide 6)
- the three class readings on slide 15

### Afraaz (2026-11-19 00:50)

no, keep the 2.9%, just use the source for the 4.8%.
