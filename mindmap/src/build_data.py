"""Generate mindmap-data.json for the BUS 4668 course mind map. Facts come from the repo's exam/ and course/study/ notes."""
import json, sys

N = []  # nodes
L = []  # links


def node(id, label, group, level, summary, cite="", tags=(), outside=False, mine=False, parent=None):
    N.append({
        "id": id, "label": label, "group": group, "level": level,
        "summary": summary, "cite": cite, "tags": list(tags),
        "flags": {"outside_course": outside, "mine": mine},
    })
    if parent:
        L.append({"source": parent, "target": id, "type": "tree"})


def cross(s, t, label):
    L.append({"source": s, "target": t, "type": "cross", "label": label})


# ---------------- Nuclei ----------------
node("opp", "Opportunities", "opportunities", 0,
     "Africa's opportunity is large, unmet and uneven. Winners size it by country, city and sector, then commit with imagination and patience.",
     "Leke and Signe; JTD")
node("weak", "Weaknesses", "weaknesses", 0,
     "Weak institutions make deals fragile: rules are not respected, courts are slow, enforcement is poor. Gaps in rules, infrastructure, money and people, plus political and trade risk.",
     "Amankwah-Amoah et al.; Dangote")
node("sol", "Solutions", "solutions", 0,
     "Design around the gaps: own the weak link, give partners a stake, choose and stage the entry form, and protect the bargain before capital is sunk.",
     "Dangote; Mudida and Lago; White Gold; Mahindra")
node("op", "Operating", "operating", 0,
     "Earning the right to operate: legal is not the same as ethical or accepted. Social legitimacy, consultation, real CSR, ethics in who you deal with, and relationships.",
     "Barrick; JTD; McKinsey")

# ---------------- OPPORTUNITIES ----------------
G = "opportunities"
node("opp-five", "Five opportunities", G, 1,
     "Leke and Signe's five growth areas. Use one number per opportunity to size it precisely.",
     "Leke and Signe 2019", ["S3"], parent="opp")
node("opp-urban", "Urbanisation", G, 2,
     "About 1.2bn people rising to 1.7bn by 2030, with over 80% of growth in cities. Spending reaches $6.66 trillion by 2030.",
     "Leke and Signe 2019", ["S3"], parent="opp-five")
node("opp-industry", "Industrialisation", G, 2,
     "Output could double to nearly $1 trillion in a decade. About three quarters of that is import substitution.",
     "Leke and Signe 2019", ["S3"], parent="opp-five")
node("opp-infragap", "Infrastructure gap", G, 2,
     "About 600 million people lack grid power; investment has doubled to about $80bn a year. Whoever solves the gap earns from it.",
     "Leke and Signe 2019", ["S3"], parent="opp-five")
node("opp-agri", "Agriculture & resources", G, 2,
     "Innovation can turn natural wealth into shared development (gas demand growing 9% a year to 2025).",
     "Leke and Signe 2019", ["S3"], parent="opp-five")
node("opp-digital", "Digital & mobile", G, 2,
     "Over 120 million mobile money accounts, more than half the world's. Could add $300bn to GDP by 2025.",
     "Leke and Signe 2019", ["S3"], parent="opp-five")

node("opp-uneven", "Real but uneven", G, 1,
     "Never treat Africa as one market. Size by country, city and sector.",
     "Ravindran; Leke and Signe; Mudida and Lago", ["S1", "S3"], parent="opp")
node("opp-54", "54 markets", G, 2,
     "Each country has its own politics, economy and society (Anglophone, Francophone, Lusophone). Choose the country first, then the sector.",
     "Ravindran; Makochekanwa (Zimbabwe about 61% informal vs Mauritius about 23%)", ["S1"], parent="opp-uneven")
node("opp-concentration", "Concentrated growth", G, 2,
     "Nine countries make three quarters of GDP; by 2030 Nigeria, Egypt and South Africa hold nearly half of household consumption. McKinsey's stability index splits stable, vulnerable and slow growers.",
     "Leke and Signe 2019", ["S3"], parent="opp-uneven")
node("opp-winners", "How winners win", G, 1,
     "Winners combine imagination (see needs as markets) with long-term commitment, and share the gains locally.",
     "Leke, Chironga and Desvaux (HBR); Leke and Signe", ["S3", "S7"], parent="opp")
node("opp-imagination", "Imagination", G, 2,
     "See unmet needs as markets and adapt product, price and distribution. Indomie's single-serve packs and feet-on-the-street network; SABMiller's Hero beer priced 25% below its rival.",
     "HBR (Leke, Chironga and Desvaux 2018); Paga", ["S3", "S7"], parent="opp-winners")
node("opp-commitment", "Long-term commitment", G, 2,
     "Patient, often self-funded capital. JTD took six years to first output; Aliko Dangote says perceived risk often exceeds real risk, so learn the local context first.",
     "JTD case; Leke and Signe", ["S3"], parent="opp-winners")
node("opp-sharedvalue", "Shared value", G, 2,
     "Give back in a way that also benefits the company: hire, train, subcontract and buy locally. JTD's founder: charity does not change lives, business does.",
     "JTD case", ["S3"], parent="opp-winners")

node("opp-ladder", "Integration ladder", G, 1,
     "Five stages of regional economic integration; each contains the one before. Name the stage before arguing.",
     "Class notes (Session 4)", ["S4"], parent="opp")
node("opp-fta", "Free trade area", G, 2,
     "No tariffs among members, but each keeps its own external tariffs. AfCFTA sits here, so rules of origin matter.",
     "Class notes; Songwe et al.", ["S4"], parent="opp-ladder")
node("opp-cu", "Customs union", G, 2,
     "Adds one common external tariff. Examples like the EAC or SACU are general knowledge.",
     "Class notes (examples general)", ["S4"], parent="opp-ladder")
node("opp-cm", "Common market", G, 2,
     "Adds free movement of labour and capital.",
     "Class notes (detail general)", ["S4"], parent="opp-ladder")
node("opp-eu", "Economic union", G, 2,
     "Adds harmonised economic policy, often one currency.",
     "Class notes (detail general)", ["S4"], parent="opp-ladder")
node("opp-pu", "Political union", G, 2,
     "The end stage: shared government, like the US as a federation. The EU is only a partial case.",
     "Class notes (examples general)", ["S4"], parent="opp-ladder")
node("opp-afcfta", "AfCFTA", G, 2,
     "Signed in Kigali in 2018, trading from 2021: pools small markets into $2.5tn and 1.3bn people and lets Africa negotiate with one voice, like ASEAN. Gains to 2045 are modest (GDP +0.5%) but could multiply 2 to 4 times if NTBs are cut.",
     "Songwe, Macleod and Karingi 2021", ["S4"], parent="opp-ladder")

node("opp-sizing", "Sizing a market", G, 1,
     "The professor's project method: macro country and industry analysis, then a clear decision with risks and mitigations. Use as lenses on the exam, applied to case facts.",
     "Project brief and feedback (Group 6 Ghana)", ["S5"], parent="opp")
node("opp-pestel", "PESTEL", G, 2,
     "Political, economic, social, technological, environmental, legal factors. Pick the two or three that decide the answer, one case fact each.",
     "General knowledge, used in the project", ["S5"], outside=True, parent="opp-sizing")
node("opp-cage", "CAGE distance", G, 2,
     "Score cultural, administrative, geographic and economic distance, one fact each, then pick the one or two that bind. Group 6's Ghana: cultural low, administrative high, geographic high, economic moderate.",
     "Ravindran; Group 6 project", ["S1", "S5", "S7"], parent="opp-sizing")
node("opp-fiveforces", "Five Forces + govt", G, 2,
     "Rate entrants, suppliers, buyers, substitutes and rivalry, then give a verdict (Ghana gold: moderately unattractive). Group 6 added government as a sixth force.",
     "Group 6 project", ["S5"], parent="opp-sizing")
node("opp-goconditions", "Go with conditions", G, 2,
     "Group 6: enter Ghana gold with a credible Ghanaian partner, if the asset is held via a treaty country, terms are ratified, the asset absorbs a 12% royalty, and a community agreement comes first.",
     "Group 6 Agnico Eagle in Ghana", ["S5"], parent="opp-sizing")

# ---------------- WEAKNESSES ----------------
G = "weaknesses"
node("weak-informal", "Informal economy", G, 1,
     "Informality is permanent, large and tied to the formal economy. Work with it and formalise gradually.",
     "Makochekanwa 2020", ["S1"], parent="weak")
node("weak-informal-size", "Permanent & large", G, 2,
     "About 35% of GDP (down from about 42% in 1991) but about 80% of non-agricultural jobs. Shrinking slowly, not disappearing; cash economies hurt models like Uber in South Africa (peer story).",
     "Makochekanwa 2020", ["S1"], parent="weak-informal")
node("weak-enforcement", "Enforcement, not rules", G, 2,
     "Informality is driven mainly by weak enforcement, corruption, tax burden and poverty, not just the number of rules.",
     "Makochekanwa 2020", ["S1"], parent="weak-informal")

node("weak-rules", "Voids: rules", G, 1,
     "Professor's checklist of institutional dysfunction, rules group. Rules are not respected, the judicial system is poor, enforcement is weak.",
     "Professor's Session 2 checklist; Amankwah-Amoah et al.", ["S2"], parent="weak")
node("weak-legal", "Poor legal enforcement", G, 2,
     "Contracts are ignored and courts are slow. Pair with Dangote's 42-month Benue delay and Virgin's ignored terminal deal.",
     "Checklist item 1; Dangote; Virgin Nigeria", ["S2"], parent="weak-rules")
node("weak-property", "Weak property rights", G, 2,
     "Land, licence and contract claims are hard to defend. White Gold: suppliers sold the contracted cotton elsewhere.",
     "Checklist item 3; White Gold", ["S2", "S7"], parent="weak-rules")
node("weak-policy", "Policy uncertainty", G, 2,
     "A new government drops its predecessor's promises. Tanzania's new president refused Dangote's cheap-gas deal and banned coal imports.",
     "Checklist item 6; Dangote (Tanzania)", ["S2"], parent="weak-rules")
node("weak-info", "Poor disclosure", G, 2,
     "Opaque partners and hidden owners. McKinsey's mandated partners were politically connected.",
     "Checklist item 4; McKinsey", ["S2", "S8"], parent="weak-rules")

node("weak-infra", "Voids: infrastructure", G, 1,
     "Checklist, infrastructure group. Earlier Nigerian ventures failed from poor power and inconsistent policy (Arthur Andersen, in the Dangote case).",
     "Professor's checklist; Dangote", ["S2"], parent="weak")
node("weak-transport", "Poor transport", G, 2,
     "Roads, ports and borders raise cost. JTD's nearest rail station was about 278 km from its mine.",
     "Checklist item 2; JTD", ["S2", "S3"], parent="weak-infra")
node("weak-power", "Limited electricity", G, 2,
     "Outages and generators. Energy is almost 40% of cement cost for Dangote.",
     "Checklist item 8; Dangote", ["S2"], parent="weak-infra")
node("weak-crossborder", "Low cross-border trade", G, 2,
     "Transit disputes and borders disconnect markets. Benin held up Dangote's trucks.",
     "Checklist item 11; Dangote", ["S2", "S4"], parent="weak-infra")

node("weak-money", "Voids: money", G, 1,
     "Checklist, money group: costly to start, hard to borrow, heavy taxes.",
     "Professor's checklist", ["S2"], parent="weak")
node("weak-startup", "High start-up cost", G, 2,
     "Slow registration and many approvals; setting up takes two days in Rwanda and over a year elsewhere (Session 8 video).",
     "Checklist item 7", ["S2", "S8"], parent="weak-money")
node("weak-credit", "Limited credit", G, 2,
     "SME obstacle number one is access to finance: about 75% self-financed, 10% bank loans. JTD self-funded for six years.",
     "Checklist item 9; Leke and Signe; JTD", ["S2", "S3"], parent="weak-money")
node("weak-tax", "High tax burden", G, 2,
     "Tax and social-security wedges push firms into informality.",
     "Checklist item 10; Makochekanwa", ["S1", "S2"], parent="weak-money")

node("weak-people", "Voids: people", G, 1,
     "Checklist, people group: few skilled workers and managers, plus labour friction.",
     "Professor's checklist; Mudida and Lago", ["S2", "S7"], parent="weak")
node("weak-skills", "Few skilled workers", G, 2,
     "Few managers and technicians, so top talent costs a premium.",
     "Checklist item 5; JTD; Mudida and Lago", ["S2", "S3"], parent="weak-people")
node("weak-labour", "Labour friction", G, 2,
     "JTD's pay gap (locals about ¥30,000 to 50,000 vs Chinese staff at least ¥300,000) and clashes over weekly pay, tea breaks and overtime; strong unions.",
     "JTD case; White Gold (union, strikes)", ["S3", "S7"], parent="weak-people")

node("weak-political", "Political dependence", G, 1,
     "Deals resting on one leader or government are fragile. Contracts with governments are not cast in stone.",
     "Amankwah-Amoah et al. 2023", ["S2", "S8"], parent="weak")
node("weak-obsolescing", "Obsolescing bargain", G, 2,
     "You hold the leverage before you invest and lose it once capital is sunk and you look profitable. Virgin lost its terminal concession; Dangote lost cheap gas in Tanzania.",
     "Amankwah-Amoah et al.; Dangote", ["S2"], parent="weak-political")
node("weak-polcapital", "Connections expire", G, 2,
     "Political capital belongs to a person or administration and depletes. Political connections can come back to haunt you.",
     "Amankwah-Amoah et al. (P2); professor (Session 8)", ["S2", "S8"], parent="weak-political")
node("weak-virgin", "Virgin Nigeria", G, 2,
     "A personal Branson-Obasanjo deal. In 2008 the new president disowned the special terminal deal; rebranding drained resources; collapse in 2012.",
     "Amankwah-Amoah et al. 2023", ["S2"], parent="weak-political")

node("weak-trade", "Trade barriers", G, 1,
     "Africa is split into small markets; tariffs are the smaller problem.",
     "Songwe et al. 2021; Kiswahili article", ["S4"], parent="weak")
node("weak-ntb", "Non-tariff barriers", G, 2,
     "Standards, certificates, slow customs, infrastructure and language raise costs about 14.3%, against a 6.9% average tariff.",
     "Songwe et al. 2021", ["S4"], parent="weak-trade")
node("weak-small", "Small, split markets", G, 2,
     "55 AU states, 22 with under 10 million people, across 107 intra-African land borders.",
     "Songwe et al. 2021", ["S4"], parent="weak-trade")
node("weak-roo", "Rules of origin", G, 2,
     "In a free trade area goods could enter via the lowest-tariff member, so origin rules are needed; AfCFTA's are still unsettled.",
     "Songwe et al.; Session 4 deep dive", ["S4"], parent="weak-trade")
node("weak-language", "Language fragmentation", G, 2,
     "Over 3,000 languages and no lingua franca raise trade costs and weaken trust.",
     "Chrysostome et al. 2025 (Kiswahili)", ["S4", "S8"], parent="weak-trade")
node("weak-afcfta-costs", "AfCFTA costs", G, 2,
     "Tariff revenue falls 2.9% by 2025 and 8.5% by 2040; earlier integration attempts were never implemented.",
     "Songwe et al. 2021", ["S4"], parent="weak-trade")

node("weak-risk", "Risk map", G, 1,
     "The professor's risk list: corruption, coups, leadership change, friend-and-enemy politics, currency, climate, languages, infrastructure, bureaucracy, cyclicality.",
     "Professor (Nov 12 recording); Session 8 videos", ["S8"], parent="weak")
node("weak-polrisk", "Coups & leadership change", G, 2,
     "The government that was your friend is gone, and everyone knows you were its friend. Your friend's enemy may become your enemy.",
     "Professor (Session 8)", ["S8"], parent="weak-risk")
node("weak-currency", "Currency (1995 CFA)", G, 2,
     "In 1995 France halved the CFA franc used by West and Central African countries: imported inputs doubled overnight. Naira swings too.",
     "Professor (Session 8)", ["S8"], parent="weak-risk")
node("weak-corruption", "Endemic corruption", G, 2,
     "Corruption can be endemic and cleverly organised, up to state capture. Under Zuma the Gupta network held sway.",
     "Professor; McKinsey case", ["S8", "S10"], parent="weak-risk")

# ---------------- SOLUTIONS ----------------
G = "solutions"
node("sol-design", "Design around gaps", G, 1,
     "Own or integrate the weak link where markets fail. Trade-offs: capital, focus, speed, control.",
     "Dangote; Mudida and Lago", ["S2", "S7"], parent="sol")
node("sol-dangote", "Dangote Group", G, 2,
     "Built its own assets around the gaps and fought back when governments broke promises: held out 42 months for Benue, built Cameroon despite a stoppage, installed gas turbines in Tanzania in late 2018.",
     "Dangote case", ["S2"], parent="sol-design")
node("sol-vertical", "Vertical integration", G, 2,
     "Quarries, own coal mines, a bag maker, over 12,000 trucks and a truck assembly JV. Integrate while markets fail; unwind as they mature (capital-intensive, against stick to the knitting).",
     "Dangote case", ["S2"], parent="sol-design")
node("sol-captive", "Captive power", G, 2,
     "Own power plants that run on coal or gas, so outages and fuel shocks do not stop production.",
     "Dangote case", ["S2"], parent="sol-design")
node("sol-perimeter", "Extended perimeter", G, 2,
     "Take control of what you would normally outsource: power, distribution, even import trading. Accept redundant structures.",
     "Mudida and Lago 2015", ["S7"], parent="sol-design")
node("sol-staggered", "Staggered operations", G, 2,
     "Import first, then control distribution, then add local value, then integrate forward.",
     "Mudida and Lago 2015", ["S7"], parent="sol-design")

node("sol-pillars", "Five pillars", G, 1,
     "Mudida and Lago's five pillars of managing in Africa. A checklist for any operations question.",
     "Mudida and Lago 2015", ["S7"], parent="sol")
node("sol-p1", "1 Strategy", G, 2,
     "Country-by-country analysis; re-test the model before copying. M-Pesa found Tanzania harder than Kenya.",
     "Mudida and Lago 2015", ["S7"], parent="sol-pillars")
node("sol-p2", "2 Operations", G, 2,
     "Weak infrastructure and thin industry: extend the perimeter, stagger, accept redundancy (Coca-Cola's bottler ran 19 factories in 13 countries).",
     "Mudida and Lago 2015", ["S7"], parent="sol-pillars")
node("sol-p3", "3 Finance & resources", G, 2,
     "Family wealth is concentrated and bank access poor: partner with well-connected locals; consider buying mid-sized local firms (L'Oréal bought Nice & Lovely).",
     "Mudida and Lago 2015", ["S7"], parent="sol-pillars")
node("sol-p4", "4 People management", G, 2,
     "Budget for top managers, partner with schools, offer family health cover and clear careers.",
     "Mudida and Lago 2015", ["S7"], parent="sol-pillars")
node("sol-p5", "5 Stakeholder engagement", G, 2,
     "Corruption is rejected publicly and tolerated privately: be patient, pick trustworthy partners, be public. Countries are relationship-oriented, not legalistic.",
     "Mudida and Lago 2015", ["S7"], parent="sol-pillars")

node("sol-deals", "Make deals stick", G, 1,
     "A contract is only as strong as the incentive behind it, so change the incentive.",
     "White Gold; Hansen et al.", ["S7"], parent="sol")
node("sol-incentive", "Contracts need incentives", G, 2,
     "When prices jump, a paper contract will not hold if breaking it pays more. Build deals that survive the shift.",
     "White Gold case", ["S7"], parent="sol-deals")
node("sol-source", "Control the source", G, 2,
     "Own or invest upstream so supply does not depend on a partner's goodwill. CBT's fourth option: new seed and training for local cotton growers.",
     "White Gold case", ["S7"], parent="sol-deals")
node("sol-skin", "Skin in the game", G, 2,
     "Give the other side a stake (training, equipment, subcontracts) so keeping the deal pays more than breaking it. A stake is no guarantee: keep alternatives.",
     "Session 7 companion; JTD; White Gold", ["S7"], mine=True, parent="sol-deals")
node("sol-whitegold", "White Gold (CBT)", G, 2,
     "Cotton jumped from about ¥18,000 to over ¥30,000 a ton and Benin's suppliers broke CBT's price contract; it stopped for five months. China refused its exit request.",
     "White Gold in Benin case", ["S7"], parent="sol-deals")
node("sol-hansen", "Diversify & network", G, 2,
     "Local Tanzanian firms reverse textbook advice: diversify instead of focus, network instead of compete, internationalise to overcome weakness.",
     "Hansen et al.", ["S7"], parent="sol-deals")

node("sol-pillars3", "Three pillars", G, 1,
     "Scott's institutional pillars: force it, make it the standard, make it look normal. Where law is weak, the normative and cognitive pillars substitute.",
     "Chrysostome et al. 2025 (Kiswahili)", ["S4", "S7"], parent="sol")
node("sol-regulative", "Regulative", G, 2,
     "Rules, mandates, penalties and incentives (coercive pressure). Kiswahili on customs forms; tax breaks for users.",
     "Kiswahili article", ["S4"], parent="sol-pillars3")
node("sol-normative", "Normative", G, 2,
     "Expected obligations and standards (normative pressure). Role-model countries; Tanzania's chamber requires Kiswahili beside English.",
     "Kiswahili article", ["S4"], parent="sol-pillars3")
node("sol-cognitive", "Cognitive", G, 2,
     "Shared, taken-for-granted habits (mimetic pressure). Success stories, trade-fair symbols, Safaricom slogans.",
     "Kiswahili article", ["S4"], parent="sol-pillars3")
node("sol-kiswahili", "Kiswahili roadmap", G, 2,
     "A common trade language built through the three pillars over a 25-year, five-phase roadmap, beside local languages. Over 200m speakers; AU working language.",
     "Chrysostome et al. 2025 (professor first author)", ["S4"], parent="sol-pillars3")

node("sol-modes", "Entry modes", G, 1,
     "Modes trade off control, flexibility, speed and risk. Pick one with a reason, name what you give up, stage it.",
     "Oguji and Owusu; Chen et al.; Lu et al.; Mahindra", ["S6"], parent="sol")
node("sol-export", "Export or import", G, 2,
     "Cheapest way to test a market, but import duty (25% on built-up vehicles) and 2+ month lead times.",
     "Mahindra case", ["S6"], parent="sol-modes")
node("sol-assembly", "Contract assembly", G, 2,
     "A vendor assembles your kits in spare capacity: about 10-day lead time, about 25% cheaper shipping, low control. Fits a few thousand units a year.",
     "Mahindra case", ["S6"], parent="sol-modes")
node("sol-jv", "Joint venture", G, 2,
     "Local knowledge, legitimacy and shared risk, but shared control and partner risk. Lu: favoured under high political hazard.",
     "Lu et al. 2018; McKinsey (partner risk)", ["S6"], parent="sol-modes")
node("sol-partial", "Partial acquisition", G, 2,
     "At least 15% and under 100%, with no option to buy the rest. Seen in older deals without earn-outs.",
     "Oguji and Owusu 2017", ["S6"], parent="sol-modes")
node("sol-staged-acq", "Staged acquisition", G, 2,
     "Buy in phases with call options or earn-outs. Chosen under mild regulation, a target needing work and a fragmented market.",
     "Oguji and Owusu 2017", ["S6"], parent="sol-modes")
node("sol-full", "Full acquisition", G, 2,
     "100% on day one when you have host-country and target experience and keep top management. Chen: favoured where factor markets improve fast.",
     "Oguji and Owusu 2017; Chen et al. 2017", ["S6"], parent="sol-modes")
node("sol-greenfield", "Greenfield / own plant", G, 2,
     "Full control and a long-term signal, but slow and fixed-cost heavy (M&M needed about 6,000 units a year). Chen: favoured where formal institutions improve fast.",
     "Chen et al. 2017; Mahindra case", ["S6"], parent="sol-modes")

node("sol-staging", "Stage & locate", G, 1,
     "Entry is staged, not chosen once: milestones, triggers and a fallback, plus where you sell from.",
     "Mahindra; JTD; Oguji (Uppsala logic)", ["S6", "S10"], parent="sol")
node("sol-staged", "Staged commitment", G, 2,
     "Commit more as you learn and as volume justifies it, with walk-away triggers. Mahindra angle: contract assembly now, own plant later.",
     "Mahindra case; Oguji and Owusu", ["S6", "S10"], parent="sol-staging")
node("sol-hub", "Hub strategy", G, 2,
     "Serve neighbours from one base (South Africa, 17 first-line markets). Limit: only Egypt and South Africa had sizeable middle classes. A location strategy, not a mode.",
     "Mahindra case", ["S4", "S6"], parent="sol-staging")
node("sol-wait", "Wait and watch", G, 2,
     "A stage, not a mode: keep costs low while recovery is uncertain, but keep paying the import duty and lose time.",
     "Mahindra case", ["S6"], parent="sol-staging")
node("sol-mahindra", "Mahindra (M&M SA)", G, 2,
     "Four options: contract assembly, own plant, wait, hub. 11,000 vehicles in five years sat below the roughly 6,000-a-year own-plant threshold; it bought out its local partner in 2009.",
     "Mahindra and Mahindra in South Africa case", ["S6"], parent="sol-staging")
node("sol-readings", "Mode follows institutions", G, 2,
     "Chen: greenfield where formal institutions improve fast, acquisition where factor markets do. Lu: JV under high political hazard. Oguji: staged when unsure, full when experienced.",
     "Chen et al.; Lu et al.; Oguji and Owusu", ["S6"], parent="sol-staging")

node("sol-tradefix", "Barrier fixes", G, 1,
     "Spot the barrier, say who can fix it (bloc, association or firm), choose the fix.",
     "Session 4 barriers playbook", ["S4"], parent="sol")
node("sol-blocfix", "Bloc fixes", G, 2,
     "Settle rules of origin, harmonise standards, cut unnecessary NTMs (gains multiply 2 to 4 times), negotiate as one voice.",
     "Songwe et al. 2021", ["S4"], parent="sol-tradefix")
node("sol-firmfix", "Firm fixes", G, 2,
     "Own the weak link, comply to reopen routes (Dangote accepted trackers in Benin), use rail and ports (JTD's Walvis Bay plan). Local clearing partners and early certification are my additions.",
     "Dangote; JTD; playbook", ["S4"], mine=True, parent="sol-tradefix")
node("sol-protect", "Protect the bargain", G, 1,
     "Lock in protection before capital is sunk, and never depend on one leader.",
     "Amankwah-Amoah et al.; Group 6; Mshelia and Anchor", ["S2", "S5", "S8"], parent="sol")
node("sol-treaty", "Treaty & ratified terms", G, 2,
     "Hold the asset through a treaty country and get fiscal terms ratified by parliament, so a new government cannot easily disown them.",
     "Group 6 Ghana project", ["S5"], parent="sol-protect")
node("sol-ties", "Ties at many levels", G, 2,
     "Replace gentlemen's agreements with continuous scanning and bargaining with each new government; relationships across parties and levels.",
     "Amankwah-Amoah et al. 2023; Group 1", ["S2", "S10"], parent="sol-protect")
node("sol-assess", "Assess, don't avoid", G, 2,
     "Do a risk assessment; it does not mean you do not go. Firms use qualitative assessment, and high political risk can be offset by economic attractiveness.",
     "Mshelia and Anchor 2019; professor", ["S8"], parent="sol-protect")
node("sol-vetting", "Due diligence & vetting", G, 2,
     "Check ownership, political ties, track record and references; audit rights, no direct billing, an exit clause. A mandated partner rule does not remove your responsibility.",
     "McKinsey case; Mudida and Lago", ["S8"], parent="sol-protect")
node("sol-governance", "Governance protects FDI", G, 2,
     "Rising geopolitical risk cuts FDI, but effective governance in the destination protects it.",
     "Bussy and Zheng 2023", ["S8"], parent="sol-protect")

# ---------------- OPERATING ----------------
G = "operating"
node("op-legit", "Social legitimacy", G, 1,
     "A permit is not acceptance. In weak institutions a firm can follow every rule and still fail without community legitimacy.",
     "Barrick; JTD; professor (Nov 19)", ["S9"], parent="op")
node("op-legalethical", "Legal ≠ ethical", G, 2,
     "Being legal does not make something ethical or consistent with CSR; corruption undermines the permit in communities' eyes. Long abuse created distrust that will take generations to change.",
     "Professor (Session 9)", ["S9"], parent="op-legit")
node("op-licence", "Social licence to operate", G, 2,
     "Community acceptance earned through the right things, done the right way, with no ongoing harm, sustained over time.",
     "Barrick case; Session 9 study (formula mine)", ["S9"], parent="op-legit")
node("op-barrick", "Barrick (North Mara)", G, 2,
     "Every legal permit but no consultation, pollution, few local jobs and reliance on anti-riot police. An NGO: for communities, legal papers are NOTHING.",
     "Barrick Gold in Tanzania case", ["S9"], parent="op-legit")
node("op-jtd", "JTD as 'family'", G, 2,
     "Aimed to be jia ji ren (family member): funded roads and schools, subcontracted logistics and processing to locals, trained apprentices.",
     "JTD case", ["S3"], parent="op-legit")

node("op-consult", "Consultation", G, 1,
     "Consult directly with the community; a weak government may not speak for its people.",
     "Professor (Session 9); Barrick", ["S9"], parent="op")
node("op-townhalls", "Town halls + translators", G, 2,
     "Hold town halls with local translators: the community speaks Swahili, not English.",
     "Professor (Session 9)", ["S9"], parent="op-consult")
node("op-liaisons", "Community liaisons", G, 2,
     "Educated locals from the community act as the relay between firm and community.",
     "Professor (Session 9)", ["S9"], parent="op-consult")
node("op-seats", "Community seats", G, 2,
     "Community representatives take part in decisions: shared control, the transformational level.",
     "Professor (Session 9); Barrick exhibit", ["S9"], parent="op-consult")
node("op-noforce", "No force, fix harm", G, 2,
     "Stop relying on the FFU (Tanzania's anti-riot police); people have the right to protest. Warn before blasting, protect the lake, pay fair compensation.",
     "Barrick case; professor", ["S9"], parent="op-consult")
node("op-agreement", "Community agreement first", G, 2,
     "Sign a community agreement before committing capital, and put promises in writing.",
     "Group 6 Ghana; format-and-strategy example", ["S5", "S9"], parent="op-consult")

node("op-csr", "CSR that works", G, 1,
     "How CSR is delivered matters more than how much is spent. Judge it by real poverty alleviation, not initiatives announced.",
     "Barrick exhibit (Bowen et al.); professor", ["S9"], parent="op")
node("op-ladder", "Engagement ladder", G, 2,
     "Transactional (giving back, one-way) to transitional (building bridges, two-way) to transformational (shared control, joint benefits). Aim for the third.",
     "Bowen et al. 2008, Barrick Exhibit 1", ["S9"], parent="op-csr")
node("op-fish", "Teach to fish", G, 2,
     "Build capability (skills, jobs, local procurement) rather than handouts; people who only get fish come back.",
     "Professor (Session 9); JTD", ["S3", "S9"], parent="op-csr")
node("op-poverty", "Measure poverty alleviation", G, 2,
     "Track real outcomes; initiatives aimed at the board's image are performative. Caveat: a coup can wipe out infrastructure CSR.",
     "Professor (Session 9)", ["S9"], parent="op-csr")
node("op-carroll", "Carroll's pyramid", G, 2,
     "Economic, legal, ethical, philanthropic. Barrick gave and leaned on legal permits but skipped the ethical layer. Visser's African order is unverified.",
     "Not in any course source", ["S7", "S9"], outside=True, parent="op-csr")

node("op-env", "Environment & chains", G, 1,
     "Responsibility extends to nature and to every layer of the supply chain.",
     "Akoto and Takyi; professor's videos", ["S9"], parent="op")
node("op-akoto", "Biodiversity & ESG", G, 2,
     "Treat biodiversity as a central stakeholder in an eco-centric CSR model; run impact assessments and report targets in ESG reporting, aligned with the SDGs.",
     "Akoto and Takyi 2025", ["S9"], parent="op-env")
node("op-cobalt", "Cobalt: layered chains", G, 2,
     "Children dig DRC cobalt for about eight pence a day; traders and exporters between mine and phone maker give multinationals deniability. Layers do not remove responsibility.",
     "Professor's Session 9 video", ["S9"], parent="op-env")
node("op-resourcecurse", "Resource curse", G, 2,
     "The DRC is richest in minerals and among the poorest; in Niger over three quarters lack electricity. Barrick: no state plan to use mining revenue for communities.",
     "Professor (Session 9); Barrick case", ["S9"], parent="op-env")
node("op-smeenforce", "Enforcing CSR", G, 2,
     "Where law is weak, buyers require suppliers to meet standards, associations set codes, incentives help SMEs. Tying it to AfCFTA is only a proposal.",
     "Akoto and Takyi; Session 9 study (synthesis mine)", ["S9"], mine=True, parent="op-env")

node("op-ethics", "Ethics & corruption", G, 1,
     "Multinationals carry moral responsibility for who they do business with; set integrity limits before you go.",
     "McKinsey; professor (Nov 12, Nov 26)", ["S8", "S10"], parent="op")
node("op-moral", "Moral responsibility", G, 2,
     "You are responsible for your partners, especially in a country you know is high-risk. Using local partners ('we did not know') still carries responsibility.",
     "Professor (Session 8)", ["S8"], parent="op-ethics")
node("op-redflags", "Don't ignore red flags", G, 2,
     "McKinsey's red flags were public (Zuma scandals, the Gupta wedding landing, the Public Protector's report). Escalate them.",
     "McKinsey case; professor", ["S8"], parent="op-ethics")
node("op-mckinsey", "McKinsey in S. Africa", G, 2,
     "Mandated partner chain (Letsema, Regiments, Trillian); an Eskom deal with no competitive bid; about $100m paid. Apology, repayment offer, exit from state work.",
     "McKinsey and Company case", ["S8"], parent="op-ethics")
node("op-dilemma", "Corruption dilemma", G, 2,
     "If rivals bribe and courts are corrupt, there is no clean answer. Preset integrity limits, vetting and HQ oversight; home-country law (OECD, Canada, US) can prosecute foreign bribery.",
     "Professor (Nov 26 debate)", ["S10"], parent="op-ethics")
node("op-accountability", "Accountability follows home", G, 2,
     "Liability and reputation travel: Shell was litigated in London over Nigeria. Clean up early, price legacy and exit.",
     "Shell story (Group 6); McKinsey", ["S10"], parent="op-ethics")

node("op-relations", "Relationships & culture", G, 1,
     "Business runs on culture and relationships: relationships come before business, and consensus is not slowness.",
     "Ravindran; Mangena; Nussbaum; West", ["S1"], parent="op")
node("op-ubuntu", "Ubuntu", G, 2,
     "A person is a person through other persons: community before the individual. The reason to consult, hire locally and share benefits. West: a lens, evidence is thin.",
     "Mangena; Nussbaum; West 2014", ["S1"], parent="op-relations")
node("op-cmp", "Common Moral Position", G, 2,
     "In Ubuntu's ethics the community sets and guards moral standards.",
     "Mangena", ["S1"], parent="op-relations")
node("op-relfirst", "Relationships first", G, 2,
     "Greetings, the chief, socialising before business, consensus decisions. Countries are relationship-oriented, not legalistic.",
     "Ravindran 2016; Mudida and Lago", ["S1", "S7"], parent="op-relations")
node("op-exam", "Exam rules", G, 1,
     "The professor's rules for the final case exam (a note cluster, not course theory).",
     "Professor (Nov 26 briefing)", ["S10", "exam"], parent="op")
node("op-exam-decide", "Decide", G, 2,
     "Questions ask for decisions: what should we do, what should we recommend? Recommendation first.",
     "Professor (Nov 26)", ["S10", "exam"], parent="op-exam")
node("op-exam-ad", "Restate, then A to D", G, 2,
     "Rewrite each question, then distinct points A to D, four to six lines each. A wall of text can get zero.",
     "Professor (Nov 26)", ["S10", "exam"], parent="op-exam")
node("op-exam-justify", "Justify & cite", G, 2,
     "A bare yes or no earns about 25 to 30%. Use a reading to convince, plus one past-case fact as an example.",
     "Professor (Nov 26)", ["S10", "exam"], parent="op-exam")

# ---------------- Nucleus ring ----------------
for s, t in [("opp", "weak"), ("weak", "sol"), ("sol", "op"), ("op", "opp")]:
    L.append({"source": s, "target": t, "type": "tree", "label": "nucleus ring"})

# ---------------- Cross-links ----------------
cross("weak-obsolescing", "sol-staged", "stage capital while you still hold leverage")
cross("weak-obsolescing", "sol-treaty", "lock terms in before capital is sunk")
cross("weak-polcapital", "sol-ties", "never depend on one leader")
cross("weak-polcapital", "op-mckinsey", "connections came back to haunt")
cross("weak-virgin", "sol-dangote", "same environment, opposite outcomes")
cross("weak-policy", "sol-treaty", "ratified terms outlast a new government")
cross("weak-legal", "sol-skin", "where courts fail, incentives enforce")
cross("weak-legal", "sol-normative", "relationships substitute for courts")
cross("weak-property", "sol-whitegold", "suppliers sold contracted cotton elsewhere")
cross("weak-power", "sol-captive", "own the power: about 40% of cement cost")
cross("weak-transport", "sol-vertical", "own trucks and logistics")
cross("weak-crossborder", "sol-firmfix", "accept trackers; shift to rail and ports")
cross("weak-ntb", "sol-blocfix", "harmonise standards, cut NTMs")
cross("weak-language", "sol-kiswahili", "a common trade language")
cross("weak-small", "sol-hub", "serve small neighbours from one base")
cross("weak-roo", "opp-fta", "no common external tariff, so origin rules")
cross("weak-info", "sol-vetting", "hidden owners: vet partners")
cross("weak-skills", "sol-p4", "budget for talent, partner with schools")
cross("weak-polrisk", "sol-jv", "Lu: JVs under political hazard")
cross("weak-polrisk", "sol-assess", "assess the risk; it does not mean you do not go")
cross("weak-corruption", "op-dilemma", "bribe, refuse, or partner?")
cross("weak-informal-size", "op-ubuntu", "community-based economy: hire, buy, sell locally")
cross("opp-infragap", "weak-power", "the gap is the opportunity")
cross("opp-afcfta", "weak-ntb", "tariffs are the smaller problem")
cross("opp-afcfta", "op-akoto", "more trade, more pressure on biodiversity")
cross("opp-54", "sol-p1", "re-test before copying (M-Pesa)")
cross("op-agreement", "opp-goconditions", "condition 4: community agreement first")
cross("opp-sharedvalue", "op-fish", "give back while the firm benefits")
cross("op-jtd", "opp-commitment", "six years to first output")
cross("op-jtd", "sol-skin", "subcontracting gives locals a stake")
cross("op-barrick", "sol-p5", "stakeholder pillar neglected")
cross("op-ubuntu", "sol-normative", "the community sets the norms")
cross("op-redflags", "sol-vetting", "due diligence McKinsey skipped")
cross("sol-jv", "op-mckinsey", "a badly vetted mandated partner")
cross("opp-digital", "weak-informal-size", "mobile money reaches the cash economy")

# ---------------- Validate ----------------
ids = [n["id"] for n in N]
assert len(ids) == len(set(ids)), "duplicate ids"
idset = set(ids)
byid = {n["id"]: n for n in N}
for l in L:
    assert l["source"] in idset and l["target"] in idset, l
    if l["type"] == "cross":
        assert byid[l["source"]]["group"] != byid[l["target"]]["group"], l
# every non-nucleus has exactly one parent tree link
parents = {}
for l in L:
    if l["type"] == "tree" and l.get("label") != "nucleus ring":
        assert l["target"] not in parents, l
        parents[l["target"]] = l["source"]
        assert byid[l["source"]]["level"] == byid[l["target"]]["level"] - 1, l
        assert byid[l["source"]]["group"] == byid[l["target"]]["group"], l
for n in N:
    if n["level"] > 0:
        assert n["id"] in parents, n["id"]
    words = len(n["summary"].split())
    if words > 55:
        print("LONG", n["id"], words, file=sys.stderr)
# banned content
blob = json.dumps(N)
for bad in ["$2 million", "6.5 trillion", "170 land", "650"]:
    assert bad not in blob, bad

out = {"meta": {"title": "BUS 4668 Doing Business in Africa: course mind map",
                "groups": ["opportunities", "weaknesses", "solutions", "operating"],
                "note": "Organised by idea, not session. Tags S1-S10 are optional session markers."},
       "nodes": N, "links": L}
with open("mindmap/src/mindmap-data.json", "w") as f:
    json.dump(out, f, indent=1, ensure_ascii=False)

from collections import Counter
c = Counter((n["group"], n["level"]) for n in N)
for g in out["meta"]["groups"]:
    print(g, {lv: c[(g, lv)] for lv in (0, 1, 2)}, sum(c[(g, lv)] for lv in (0, 1, 2)))
print("nodes", len(N), "links", len(L), "tree", sum(l["type"] == "tree" for l in L),
      "cross", sum(l["type"] == "cross" for l in L))
