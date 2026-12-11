# Assignment breakdown and requirements: transcript part 2

Parent: [2026-10-01-assignment-breakdown-and-requirements.md](../2026-10-01-assignment-breakdown-and-requirements.md)

### Claude (2026-10-01 13:25)

Here's a prompt you can paste into Claude Code. Before you run it, put these in one project folder:

- the assignment PDF
- your shared doc, exported as .docx or .md (Claude Code can't open a Google Docs link unless you've set up a Drive connector)

````
You are working as the research and drafting lead for a university group project at Ivey Business School (course: Doing Business in Africa). Read every file in this folder before doing anything else:
- The assignment instructions PDF (the source of truth for requirements, formatting, and grading)
- Our group's shared doc (our existing work, notes, and any section assignments — build on it, don't contradict it without flagging why)

## The project
Our group plays a consulting firm hired by Agnico Eagle Mines (Canadian gold miner, no current African operations, strategy built on low-risk jurisdictions) to advise on expanding into Ghana. The analysis is macro-level only (country and industry), not firm-level. The central tension to build around: Ghana has world-class gold geology, but its mining fiscal and regulatory regime is changing fast in 2026, which conflicts with Agnico's low-risk identity.

The report must cover:
1. Business environment and business practices in Ghana (and West Africa where relevant)
2. Investment and trade policy
3. Regulations for starting a business (including mining licensing)
4. The fiscal system
5. Rules on transferring profits to the home country
6. Competition in the gold mining industry in Ghana. This is the most important section, so give it the most depth.

## Phase 1: Plan (stop and show me before continuing)
- Summarize the requirements and grading criteria from the PDF in a short checklist.
- Summarize what's already in our shared doc and what's missing.
- Propose a report outline with page budgets (15 pages max) and a slide outline (10-minute talk, about 10 slides, 2 presenters).
- List the research questions you need to answer.
Wait for my approval before Phase 2.

## Phase 2: Research
- Use web search. Prefer primary and high-quality sources:
  - Ghana Minerals Commission, Ghana Revenue Authority, GIPC, Bank of Ghana
  - the U.S. State Department Investment Climate Statement for Ghana
  - World Bank (B-READY), IMF, PwC/KPMG/Deloitte Ghana tax summaries
  - Reuters, Bloomberg, and company annual reports (Gold Fields, Newmont, AngloGold Ashanti, Perseus, Zijin)
- Treat mining-news aggregator sites as leads only, never as final sources.
- Pay special attention to the 2026 mining law reform and confirm its current status as of today's date. Check whether the following are proposed, passed, or in force:
  - sliding-scale royalty
  - stability agreement changes
  - 20-year lease cap
  - GoldBod and the 20% state gold purchase right
  - local contractor mandates
- Where sources disagree (for example, the royalty floor), say so explicitly.
- Save everything to research_notes.md:
  - one section per report topic
  - each key fact with its source URL and date
  - a confidence rating (high/medium/low) for each fact

## Phase 3: Draft the report
- Write report.docx following the PDF's formatting rules exactly:
  - 15 pages max, 1-inch margins
  - Times New Roman 12pt, single-spaced
  - APA in-text citations and an APA reference list
  - clear headings and subheadings
- Write in a professional consulting voice: lead with the recommendation (executive summary), then the evidence.
- Apply class frameworks where they fit, and name them: PESTEL, CAGE distance, Porter's Five Forces, entry mode options (acquisition vs JV vs greenfield).
- End with a clear recommendation, conditions for entry, and key risks.
- Be precise. No filler.

## Phase 4: Draft the deck
- Write presentation.pptx following the PDF's slide rules:
  - minimal text, lots of white space
  - no more than 3 colours
  - minimal animation
  - headings that state a point, not just a topic
- Include a title slide with placeholders for our firm name, group number, member names, and course name and number.
- Put speaker notes on every slide, with a suggested time per slide totaling about 9.5 minutes, split between Presenter A and Presenter B.

## Phase 5: Hand-off
Write HANDOFF.md containing:
- what was produced
- every claim marked low or medium confidence that a human should verify
- any requirement from the PDF you could not meet
- open questions for the group
- placeholders we need to fill in

## Rules throughout
- Explain your reasoning for structural choices in plain language. I want to understand the analysis, not just receive it.
- Never invent statistics, quotes, or sources. If you can't verify something, mark it [VERIFY].
- Don't overwrite our shared doc. Put all output in an /output folder.
````

Two things before you run it.

First, check the course's AI policy. Ivey courses vary, and a fully AI-drafted submission could cause problems if it isn't allowed, especially in a group where everyone's name is on it. Agree on this with your group, too.

Second, the presentation is the graded part, and you'll be presenting it live and answering questions. The "explain your reasoning" and HANDOFF.md parts of the prompt are there so you actually understand the analysis before October 8, so don't skip reading them.
