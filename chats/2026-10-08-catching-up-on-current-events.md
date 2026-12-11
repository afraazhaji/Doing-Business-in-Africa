---
type: chat
title: Catching up on current events
summary: "Voice-driven catch-up on the Oct 1 draft's Sections 2 to 4: Ghana's regulation, PESTEL factors, treaty gap and licensing timeline."
session: 5
source: context/claude-project/_raw/claude-project-export.json
updated: 2026-12-11
started: 2026-10-08 03:12
messages: 25
model: claude-opus-5-5
---

# Catching up on current events

Main branch only: 25 messages shown, 0 alternate-branch message(s) dropped.

## Takeaways

- Walked through Sections 2 to 4: royalty changes, GoldBod's 30% purchase rule (the 0.55% is a discount off market price, not a payment), local contracting rules, pending lease bill, no Canada-Ghana investment or tax treaty.
- Licensing: reconnaissance licence (12 months), prospecting licence (3 years), about 216 days to approvals; incorporation and registration steps and several agencies make set-up slow. See [ghana](../countries/ghana.md).
- The user restated ideas to check understanding; the AI corrected small errors (treaty gap is investment and tax treaties, not trade treaties).
- Prep value: rehearsing the facts behind the Oct 8 presentation ([session 5](../course/sessions/05-group-project-presentations.md)).

## Transcript

### Afraaz (2026-10-08 03:12)

i need to be filled in on all this

> [file: report.docx]

### Claude (2026-10-08 03:13)

> [tool: view] Checking how to read the uploaded docx {"description": "Checking how to read the uploaded docx", "path": "/mnt/skills/public/file-reading/SKILL.md"}

> [tool result: view]
> 1	---
>      2	name: file-reading
>      3	description: "Use this skill when a file has been uploaded but its content is NOT in your context — only its path at /mnt/user-data/uploads/ is listed in an uploaded_files block. This skill is a router: it tells you which tool to use for each file type (pdf, docx, xlsx, csv, json, images, archives, ebooks) so you read the right amount the right way instead of blindly running cat on a binary. Triggers: any mention of /mnt/user-data/uploads/, an uploaded_files section, a file_path tag, or a user asking about an uploaded file you have not yet read. Do NOT use this skill if the file content is already visible in your context inside a documents block — you already have it."
>      4	compatibility: "claude.ai, Claude Desktop, Cowork — any surface where uploads land at /mnt/user-data/uploads/"
>      5	license: Proprietary. LICENSE.txt has complete terms
>      6	---
>      7	
>      8	# Reading Uploaded Files
>      9	
>     10	## Why this skill exists
>     11	
>     12	When a user uploads a file in claude.ai, Claude Desktop, or Cowork,
>     13	the file is written to `/mnt/user-data/uploads/<filename>` and you are told the path
>     14	in an `<uploaded_files>` block. **The content is not in your context.**
>     15	You must go read it.
>     16	
>     17	The naive thing — `cat /mnt/user-data/uploads/whatever` — is wrong for
>     18	most files:
>     19	
>     20	- On a PDF it prints binary garbage.
>     21	- On a 100MB CSV it floods your context with rows you will never use
>
> [truncated: 14435 more characters omitted]

> [tool: bash_tool] Reading the uploaded report {"command": "cd /mnt/user-data/uploads && stat -c '%s bytes' report.docx && extract-text report.docx | wc -c && extract-text report.docx | head -400", "description": "Reading the uploaded report"}

> [tool result: bash_tool]
> {"returncode":0,"stdout":"34277 bytes\n41800\n**[CONSULTING FIRM NAME]**\n\n**Doing Business in Ghana:**\n\n**Should Agnico Eagle Enter Ghana’s Gold Mining Industry?**\n\n*Country and Industry Assessment — First Draft*\n\nPrepared for: Agnico Eagle Mines Limited\n\nPrepared by: Group [No.]\n\nDaniel Chikezie · Foster Deighton · Afraaz Haji · Ethan Sullivan\n\nDoing Business in Africa ([Course No.]) — Ivey Business School, Western University\n\nSubmitted: October 1, 2026 (all facts current as of this date)\n\n**Contents**\n\nExecutive Summary\n\n1. Introduction and Scope\n\n2. Country and Regional Business Environment (PESTEL, CAGE)\n\n3. Investment and Trade Policy\n\n4. Starting and Operating a Mining Business\n\n5. The Fiscal System\n\n6. Transferring Profits to Canada\n\n7. The Gold Industry and Competitive Landscape\n\n8. Industry Structure: Porter’s Five Forces\n\n9. Opportunities, Risks and Integrated Assessment\n\n10. Entry Mode, Recommendation and Conditions for Entry\n\nReferences\n\n# **Executive Summary**\n\n**Recommendation: enter Ghana in stages. Ghana has world-class gold geology, but in October 2026 it does not yet pass Agnico Eagle’s low-risk test.** We recommend a low-cost position now (an exploration joint venture or minority stake) and a major capital commitment only once Ghana’s new mining law is enacted on acceptable terms. That commitment should be a joint venture (JV) or acquisition of a producing or advanced asset, not a greenfield build.\n\n**Why Ghan
>
> [truncated: 39805 more characters omitted]

> [tool: memory_read] Reading memory {"path": "/projects/01a08b2e-76dd-754d-bf9f-7a9ffb757306/areas/africa-group-project.md"}

> [tool result: memory_read]
> [updated: 2026-10-01T13:24:18.361559+00:00] [size: 327 of 49152 bytes — 48825 free] [version: 9ceb3cb0b4d4] (pass as if_version on your next write or edit of this path)
> ---
> name: africa-group-project
> description: Ivey group project on doing business in Africa — Agnico Eagle's expansion into Ghana
> sources: [chat]
> aliases: [group project, Agnico Eagle Ghana]
> ---
>
> - [stated] Working on a group consulting-style project ("doing business in Africa" course) on Agnico Eagle's expansion into Ghana

This is your group's first draft (dated Oct 1) of the Agnico Eagle–Ghana report.

**The answer the report gives:** enter Ghana, but in stages. Take a small, cheap position now (an exploration partnership or minority stake in a smaller miner), and only commit serious money once Ghana's new mining law is finalized on acceptable terms. When you do commit, buy into or partner on an existing mine rather than building one from scratch.

**Why Ghana is attractive:** it's Africa's biggest gold producer (5.94 million ounces in 2025), has a century of mining know-how, stable democracy, English common law, and an economy that just finished an IMF bailout program with inflation back to about 5%.

**Why not go big yet:** Ghana is rewriting the rules in 2026 to take a bigger cut while gold is above US$4,500/oz. Three changes are already law:

- **Royalty:** the flat 5% of revenue became a 5–12% sliding scale, and at today's prices miners pay the 12% maximum. That's about $70M more per $1B of revenue.
- **GoldBod:** miners must sell 30% of output to the state gold board, paid in cedis (local currency) rather than dollars.
- **Local contractors:** the actual digging at surface mines must be done by 100% Ghanaian-owned contractors.

The fourth change is still a bill before Parliament and is the big one: shorter mining leases (15 or 20 years, since sources disagree), no automatic renewal, and far weaker "stability agreements" (deals that freeze your tax terms). Agnico's whole model is multi-decade mines in low-risk places, so a lease shorter than the mine's life is the report's single most important variable. The cautionary tale is Gold Fields, which lost its Damang mine in April 2026 when Ghana declined to renew the lease.

**The framework takeaways:**

- **PESTEL:** stable government, unstable rules.
- **CAGE:** the real distance is administrative. Canada has no investment treaty or tax treaty with Ghana, so the report suggests holding the investment through a country that does.
- **Five Forces:** competition isn't for customers, since gold sells at a world price. It's for licences and assets, and the government acts as a dominant "sixth force." Chinese firms like Zijin are outbidding Western ones.
- **Entry mode:** a joint venture with a Ghanaian partner beats acquisition, which beats greenfield.

**The go/no-go conditions for scaling up:** leases that match mine life, treaty-backed legal protection, reliable conversion of cedis to dollars, a credible local partner, and continued economic stability. If the law passes in its harsh form, the fallback is to stop at stage one and look at Côte d'Ivoire.

**Loose ends in the draft:** the firm name, group number and course number are still placeholders. A few figures are your group's own estimates (Asante's output, the 59% share for Western majors). The bill was expected in Parliament this month, so the 15-vs-20-year question may have moved since Oct 1.

Is there a particular section you're responsible for presenting or defending? I can go deeper on that one.

### Afraaz (2026-10-08 03:16)

So, I need to be um, filled in on

### Afraaz (2026-10-08 03:16)

Um, no, no, I need to be filled in on, I guess, parts two to four.

### Claude (2026-10-08 03:17)

Right, sections two through four — the business environment, investment policy, and how you actually start a mine there. Let me walk through each.

**Section 2, Country and Regional Business Environment.** This is the big PESTEL and CAGE section. The headline is "stable regime, unstable rules." Politically Ghana is solid — nine clean elections in a row, next one in 2028. The economy is recovering: it defaulted on its debt in December 2022, restructured about $13 billion in bonds, and just exited its IMF program in July 2026 with inflation back near 5%. But the cedi is volatile — it gained over 40% in 2025, then fell about 9.5% in 2026. Socially, the big issue is galamsey, illegal small-scale mining that pollutes rivers and encroaches on licensed land. On the regional angle, the report calls Ghana "the best house in a tough neighbourhood" — Mali detained Barrick staff and Burkina Faso nationalized five mines, so Ghana is drifting toward that same resource nationalism but hasn't gone nearly as far. The CAGE takeaway: the one distance that really bites is administrative, since Canada has no investment treaty or tax treaty with Ghana.

Want me to carry on into three and four, or pause there?

### Afraaz (2026-10-08 03:18)

Sorry, did you go through the legal and um, environmental?

### Claude (2026-10-08 03:18)

Good catch — those are two of the six PESTEL factors in section 2, so let me give you them specifically.

**Legal:** the gist is "enforceable on paper, slow in practice." Ghana runs on common law, has a Commercial Court, and is a member of ICSID and the New York Convention, so arbitration is available. But the tax authority makes you pay 30% of any disputed tax upfront, the courts are weak on commercial matters, and corruption is significant. The report rates it medium-high risk.

**Environmental:** this ties back to galamsey — polluted rivers and damaged forest reserves are a national political issue in Ghana. The key development is that the EPA is shifting to continuous enforcement. The concrete example is the pre-closure notice it issued to Shandong Gold's Namdini mine on October 1, 2026 over an unreported tailings spill. The report frames this as a double-edged thing: the high ESG scrutiny actually aligns with Agnico's own standards, but it raises the compliance stakes. Rated medium risk.

Want me to move on to sections three and four now?

### Afraaz (2026-10-08 03:19)

Can you go into more detail for the other um, elements of Pestle?

### Claude (2026-10-08 03:20)

Sure — so that leaves the other four: political, economic, social, and technological. Here's each in more detail.

**Political — rated medium risk.** The strength is genuine stability: Ghana had its ninth consecutive credible election in December 2024, its fourth peaceful handover of power between parties, and the next election isn't until December 2028. The weakness is policy activism — this is the government that pushed through the royalty hike, created GoldBod, and is now reforming leases. So the line the report keeps hammering is "stable regime, unstable rules."

**Economic — rated medium risk.** GDP grew 6% in 2025, with the IMF projecting a slower 4.8% for 2026. The inflation story is dramatic: it peaked at 54% in December 2022 and is back down to 5% as of August 2026. The final IMF review was in July 2026, after which Ghana moved to a non-financing arrangement, and Fitch upgraded the country's credit rating to B. The catch is the cedi — it fell about 9.5% in 2026, which matters now because 30% of your sales get paid in cedis under GoldBod.

**Social — rated medium-high, the harshest of the six.** Youth unemployment is 32.4%. Galamsey is widespread and pushes onto licensed concessions. And there are chieftaincy and customary land claims to navigate. The takeaway is that social licence has to be earned locally, and there are real security costs.

**Technological — rated medium.** Ghana has a mature mining skills base — think Obuasi's underground operations and large open pits — plus ambitions to get a local refinery LBMA-accredited by 2030. The downside is power: the grid exists, but tariffs are rising under a new 2026–2030 framework, so energy cost and reliability are a risk.

So across all six, the ratings run from medium up to medium-high, with social and legal being the two sore spots. Want to carry on to three and four now?

### Afraaz (2026-10-08 03:21)

Yeah.

### Afraaz (2026-10-08 03:21)

Go ahead, carry on.

### Claude (2026-10-08 03:22)

Right, on to three and four.

**Section 3, Investment and Trade Policy.** Three parts here.

First, the **FDI framework.** Ghana actively wants foreign investment and just set up a new promotion authority, GIPA, that registers foreign firms online in a target five days. But mining is special: foreigners have "limited market access." Small-scale licences are reserved for Ghanaians, and critically, the state automatically takes a **10% free carried interest** in every single mining lease — meaning Ghana owns 10% of your mine without paying for it.

Second, **investment protection**, and this is the weak spot. Ghana belongs to ICSID and the New York Convention, and its law promises compensation for expropriation. But Canada has no investment treaty with Ghana, whereas the UK, Netherlands, Switzerland, Germany, and China all do. So the report's recommendation is to hold the investment through an intermediate company in a country that does have a treaty, and to negotiate a parliament-ratified investment agreement. There's also a proposed "special share" that would give the state veto rights over transfers and sales.

Third, **trade policy and gold marketing.** Because gold sells at a global dollar price, trade blocs like ECOWAS barely matter for revenue. The thing that matters is GoldBod — the state gold board that, since July 1, 2026, buys 30% of every large miner's output in cedis at a 0.55% discount. The stated goal is rebuilding reserves and building a local refinery by 2030.

Want section 4 now, or is that enough to chew on?

### Afraaz (2026-10-08 03:23)

So, just to

### Afraaz (2026-10-08 03:24)

companies that want to have like investment in Ghana have limited market access, um, and the state automatically takes 10% of whatever you own as a foreign entity. Um, second is that Ghana basically uh, doesn't have any treaty, like trade treaty or whatever, with Canada. And so we recommended that the Agnico Eagle company goes and does a partnership with a company that is partnered with Ghana. Um, and then from there, um, go into Ghana. With an agreement in that other country, say if Canada were to reach up to Switzerland and then enter Ghana from there. Um, and then the third thing was that um, the Ghanaian government buys 30% of all gold produced at a at 0.55% um, of the full price um, did, did I kind of get everything?

### Claude (2026-10-08 03:25)

Yeah, you've got it almost exactly right — just two small corrections to tighten it up.

**First point — spot on.** Limited market access, and the state takes a 10% free carried interest in every mining lease. One nuance: it's 10% of the *mine* or the mining company, not 10% of everything Agnico owns as a foreign entity. And "free carried" means they don't pay for it.

**Second point — right idea, slight fix on the mechanism.** It's not a trade treaty that's missing, it's an *investment* treaty — a FIPA, foreign investment protection agreement — and also no tax treaty. Your Switzerland example is exactly the structure we're recommending: Agnico sets up a holding company in a treaty country like Switzerland, and enters Ghana through that, so the investment gets treaty protection Canada can't give it directly. Just note it's about protecting the investment and reducing tax, not about partnering with a local company — that's a separate recommendation elsewhere.

**Third point — correct, just one word.** GoldBod buys 30% of output, and the 0.55% is a *discount* off the price, not that they pay 0.55% of the price. So you still get roughly 99.45% of the market value — the catch is it's paid in cedis, not dollars.

So the only real stumbles were trade-versus-investment treaty, and the discount being a small shave off the price rather than the whole payment. Want to do section four now?

### Afraaz (2026-10-08 03:26)

Oh, so they don't get 55% off. They get half a percent off, basically.

### Claude (2026-10-08 03:26)

Exactly — half a percent off. 0.55%, so just over half a percent. You hand over 30% of your gold and get paid about 99.45% of its market value for it.

The real sting isn't that tiny discount — it's that you're paid in cedis instead of dollars, so you then have to convert it back to US dollars and eat the currency risk. That's the part that actually bites.

Want to carry on to section four now?

### Afraaz (2026-10-08 03:26)

But couldn't that like money be reinvested into the mines in Ghana? Is that the incentive of the program? I know I'm kind of going on a tangent now, but this is like just a side point that I wanted to ask.

### Claude (2026-10-08 03:27)

Good instinct, but no — that's not actually the incentive behind GoldBod, and the report is fairly clear on what the real motive is.

Ghana's goal is **monetary, not about reinvesting in the mines.** Two stated reasons: one, rebuild the central bank's foreign reserves, and two, develop a local gold refinery and get it LBMA-accredited by 2030, so Ghana captures more of the value chain instead of exporting raw doré. There's also a bigger backdrop — the state is simply trying to extract more rent from miners while gold is sky-high, which is the same impulse behind the royalty hike.

Now, on your specific idea — could that cedi money get reinvested into the Ghanaian mines? In practice, operating costs like local wages, contractors, and power are paid in cedis anyway, so having cedis on hand isn't useless. But that's a side benefit, not the design. From Agnico's point of view the problem is the opposite of an incentive: they need to get profits *out* to Canada in dollars, and being forced to hold 30% of revenue in a currency that fell 9.5% this year is a drag, not a draw. The report treats it purely as a friction to manage, not a perk.

So your logic isn't crazy, it just runs against the grain of why Ghana built the thing. Want section four now?

### Afraaz (2026-10-08 03:27)

Okay, okay, got it. Move on to to part four.

### Claude (2026-10-08 03:28)

Right, **Section 4 — Starting and Operating a Mining Business.** Four parts.

**First, establishing the company.** A foreign miner has to hold its mineral rights through a Ghana-registered subsidiary. You incorporate with the Registrar of Companies, then register with a string of agencies — GIPA, the revenue authority, social security, immigration for expat quotas — and apply to the Minerals Commission for mineral rights and the EPA for environmental permits. Registration itself is quick, but the overall process is slow because at least four agencies are involved.

**Second, mineral rights and licensing** — this is the heart of the section. Under current law it's a three-step ladder: a reconnaissance licence, then a prospecting licence, then a mining lease of up to 30 years, and crucially that lease has to be ratified by Parliament. The Commission's own process for the early licences runs about 216 days. Now the proposed 2026 bill rewrites this: a single exploration licence, no automatic renewal, and shorter leases. Sources disagree on the cap — the Minister said 20 years, Reuters' review of the draft said 15 years or life of mine, whichever is shorter. The report flags that, for a company like Agnico that runs multi-decade mines, a lease shorter than the life of the mine is the single most important variable in the whole assessment.

**Third, local content and contract mining.** Surface mining must be done by 100% Ghanaian-owned contractors, underground by contractors at least 50% Ghanaian-owned. The big players have until December 2026 to comply, and Newmont's request for an extension to 2027 was refused. The catch is the contractor market is small and concentrated.

**Fourth, land and community approvals.** Surface rights are negotiated with landholders and traditional chiefs — compensation and resettlement are common flashpoints — and the EPA's new continuous enforcement is the Shandong Namdini notice we talked about.

So the throughline of four is: setup is doable but slow, and the licensing and lease-term uncertainty is where the real risk sits. Anything you want me to dig into there?

### Afraaz (2026-10-08 03:28)

Okay, can you can you make like a, a table with timelines and like additional notes on the side for each thing?

### Claude (2026-10-08 03:28)

Here's a timeline table for the section 4 process. Just a heads-up that since I'm reading this aloud, a table is easier to take in on screen than by ear — but here it is.

| Stage | Timeline | Notes |
| --- | --- | --- |
| Incorporate company | Quick (days) | Register with Registrar of Companies; appoint a company secretary; disclose beneficial owners |
| Register with agencies | Adds weeks — slow overall | GIPA (renew yearly), revenue authority, social security, immigration for expat quotas; at least 4 agencies involved |
| Reconnaissance licence | 12 months | First rung; early-stage exploration |
| Prospecting licence | 3 years | Commission's process for these early licences runs ~216 days |
| Mining lease | Up to 30 years today | Needs feasibility study, EPA environmental assessment, community agreements, and Parliament ratification |
| Proposed new regime | Single exploration licence up to 5 years | Not yet law; no automatic renewal, shorter leases — 15 or 20 years depending on source |

The two things worth flagging in the "notes" column above everything else: the Parliament ratification step on the mining lease, which adds political risk, and that proposed bottom row, since the lease-term cap is the whole ballgame for Agnico.

Want me to drop this into a doc so you've got it in writing, rather than just on screen here?

### Afraaz (2026-10-08 03:29)

make the tablr again

### Claude (2026-10-08 03:29)

Here it is again, expanded to cover everything in section 4.

| Step | Timeline | Notes |
| --- | --- | --- |
| Incorporate a Ghanaian subsidiary | Quick, done online | Required to hold mineral rights. Must appoint a company secretary and disclose beneficial owners above 5%. |
| Register with GIPA | Target of 5 business days | Must be renewed every year. |
| Register with tax, social security, immigration | No timeline given in the report | Immigration handles expat work permit quotas. Four-plus agencies is why the overall process is slow. |
| Reconnaissance licence | Lasts 12 months | First rung of the ladder: early-stage surveying. |
| Prospecting licence | Lasts 3 years | Second rung: detailed exploration. |
| Getting those two licences approved | About 216 days | Includes a gazette notice, a 21-day objection period, Commission review, then the Minister's decision. |
| Mining lease (current law) | Up to 30 years, renewable | Needs a feasibility study, EPA-approved environmental assessment, community agreements, and ratification by Parliament. |
| Stability agreement (current law) | Up to 15 years | Locks in your tax terms. Development agreements exist for investments above $500M. |
| Proposed new law (not passed) | Exploration licence up to 5 years; lease capped at 20 or 15 years; stability 5 years or less | Sources disagree on the lease cap. No automatic renewal, development agreements abolished. Parliament expected to take it up in October 2026. |
| Contract mining rule | In force since January 2025; December 2026 deadline for the remaining majors | Surface mining by 100% Ghanaian-owned contractors, underground by at least 50%. Newmont's request to extend to 2027 was refused. |
| Land and community agreements | No fixed timeline, negotiated case by case | Dealt with through landholders and chiefs. Compensation and resettlement are the usual flashpoints. |
| Environmental compliance | Ongoing | EPA has moved to continuous enforcement, e.g. the Namdini pre-closure notice on October 1, 2026. |

One correction to the earlier version: I'd said agency registration "adds weeks," but the report doesn't give a number for that, so I've taken it out.
