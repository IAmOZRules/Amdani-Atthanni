# Infographic prompts: style guide + two pages

Two portrait pages (2:3, 1024 x 1536 each): **page 1, the problem and what we found** and **page 2, what to do**. Together they cover the nine contents the brief requires (section 6). The layout is an infographic, not a copy of the dashboard: the brief says the infographic "should not simply reproduce the Power BI dashboard". It keeps the report's colours and type so it reads as the same project.

**How to use:** in one ChatGPT chat, paste the style guide followed by the page 1 prompt. When page 1 looks right, paste the page 2 prompt in the same chat. Each page prompt starts with "Using the style guide above".

All numbers come from the Power BI report (or are simple sums and rounding of its figures), at default settings, checked on 13 Dec (see "Where the numbers come from" at the end).

**Vegetables: combined or separate?** Case by case:
- **Combined in one chart** when the vegetables share a single measure and the point is the comparison. Examples: extra cost, real price change, volatility, AMBER hit rate. One chart with three bars or three lines in the vegetable colours.
- **Small multiples** when each vegetable has its own shape over time. Example: the buying calendar (three rows).
- **One vegetable only** where the evidence is a single real event (July 2023 tomato) or where the report gives the detail for onion (typical year, state prices). The other two vegetables then appear as a short table or chips beside it.

---

## Style guide

```
STYLE GUIDE FOR BOTH PAGES (apply exactly)

Format: portrait 2:3 page, flat vector look, like a professionally typeset consulting one-pager. Every text string must be spelled exactly as written. English only. Do not invent numbers, names, logos or brands.

STRICTLY AVOID: icons, clip-art, illustrations, vegetable drawings, people, emoji, photos, badges, ribbons, banners, 3D, gradients, glow, visible drop shadows, decorative shapes, circular infographic motifs, maps. Nothing that looks like a Canva or stock template. No Power BI interface elements (no slicers, no filter panes, no navigation menus, no toolbar).

CANVAS AND CARDS
- Background: warm greige #E2DBD2 filling the page.
- Content sits in white #FFFFFF cards with 14 px rounded corners, no border, 12 px gaps, 16 px inner padding.
- Left side band on every page: a navy #201F32 rounded panel, about 15% of the page width and the full page height, inset 8 px.

TYPOGRAPHY (Segoe UI family only)
- Page title: Segoe UI Semibold, very large, #1D1D1D.
- Section and card titles: Segoe UI Semibold 13 pt, #1D1D1D. Titles state the takeaway as a sentence.
- Small caps labels above titles (e.g. INSIGHT 1): Segoe UI Bold 8 pt, letter-spaced, grey #71716F.
- Body: Segoe UI 10-11 pt #1D1D1D, left-aligned, short lines. Captions and axis labels: 8-9 pt grey #71716F.
- Big numbers: Segoe UI Semibold 28-36 pt, coloured by meaning.

COLOURS
- Meaning: red #D94551 = shock, cost, dear, bad. Amber #F0A73A (text #C27C0E) = warning, caution. Green #2F9E6B = cheap, good, saving. Light green #A8D8C0 = slightly cheap. Beige #D9D2C7 = normal, neutral. Navy #201F32 = main ink and headers. Grey #8C8A99 = comparison. Teal #2F6F73 = contracts and supply.
- Vegetables, always the same in every chart: Onion navy #201F32, Potato lime #C9E265 (thin #8FA33A outline so it shows on white), Tomato orange #E96933.
- Accent: lime #DAF376 only for small highlights on the navy band and the takeaway bar.

CHARTS
- Flat 2D, Power BI default feel: no chart borders, no axis lines, no or very faint gridlines, grey 8-9 pt axis labels.
- Data labels directly on or above the marks; no legend if labels can do the job; if a legend is needed, one row of small filled circles at the top-left.
- Bars and columns with small rounded tops. Lines 2-3 px. Bar axes start at zero.
- Each chart sits inside its card under a takeaway title.

REUSABLE PIECES
- Insight card: small caps label "INSIGHT n" with the question it answers, a takeaway title, a chart, then a line starting with a bold "So what:".
- Rule card: small caps label "RULE n", a bold action line, then "Because:" (which insight) and "Owner:" in grey.
- Number chip: a big coloured number with a short grey label underneath.

FINAL CHECKS: nothing overlaps or is cut off; every number exactly as written; use the ₹ symbol; no em dashes.
```

---

## Page 1 prompt: the problem and what we found

```
Using the style guide above, create PAGE 1 OF 2.

LEFT BAND (navy #201F32)
- Top: "Aamdani" and on the next line "Atthanni" in white Segoe UI Semibold 20 pt. Under it in lime #DAF376 10 pt: "TOP price risk". Under that in white 9 pt: "Managing onion, potato and tomato price shocks for a contract caterer".
- A thin lime rule, then a small lime rounded tag with navy bold text "Group C33", and under it in white 9 pt "Division C · PGDM 2026–28".
- Member names, white 11 pt, one per line, generous spacing: "Shreyaans Nahata", "Pratyasha Panigrahi", "Aarav Jagatramka", "Rasmi Bhukta", "Kanav Kukar", "Chittash K".
- Lower down, grey #B8B6C2 9 pt: "Data Visualization for Decision Making".
- Bottom: white 9 pt "Page 1 of 2" and lime 9 pt "The problem and what we found".

MAIN AREA, TOP TO BOTTOM

1. HEADER (directly on the greige canvas, no card)
Very large title "Aamdani Atthanni, Kharcha Rupaiya". Beside it, smaller grey: "Earning half a rupee, spending a whole one".

2. KEY TAKEAWAY (full-width white card with a 6 px lime #DAF376 bar down its left edge)
Small caps label "KEY TAKEAWAY". Then 15 pt Segoe UI Semibold #1D1D1D: "Price shocks cost a 150-kitchen caterer an extra ₹7.4 cr in 2018–2025, 13% of its vegetable spend. Onion and tomato are no dearer after inflation; the risk is sudden spikes. A buying plan agreed in advance protects the margin."
To the right inside the same card, three number chips in a row: "₹7.4 cr" red "extra cost of shocks"; "28%" red "of vegetable spend in 2024, the worst year"; "₹123" amber "buffer per kitchen a day".

3. TWO CARDS SIDE BY SIDE
Left card, small caps "THE PROBLEM", title "Fixed fees, volatile vegetables". Body: "Contract caterers run campus, office and hospital kitchens on per-plate fees fixed for a semester or a year. Onion, potato and tomato (TOP) go into almost every meal, and their mandi prices can double within weeks. The fee cannot rise, so every shock comes straight out of margin." Then a bold line "Who decides:" followed by "Head of Procurement (primary); CFO and client contracts; site and mess managers."
Right card, small caps "DECISION QUESTIONS", title "Five questions the analysis answers". A clean list, each line starting with a bold navy "Q1" to "Q5":
"Q1 When should we buy, store or contract?"
"Q2 Where should we buy, after freight?"
"Q3 Can we see a shock coming?"
"Q4 How big is the risk, and does storage help?"
"Q5 Is the risk rising after inflation?"

4. DATA AND PREPARATION (full-width card)
Small caps "DATA AND PREPARATION". Title "282,578 daily mandi records, cleaned and modelled". Four equal steps in a row joined by thin grey chevrons (simple shapes, not icons). Each step: a bold step name, a big navy number, one line of grey description.
- "Source" · "2015–2025" · "Agmarknet daily modal price and arrivals, 31 states and UTs, via CEDA (Ashoka University)"
- "Clean" · "1,331 rows" · "194 price outliers removed, 1,007 modal prices outside min-max corrected, 130 arrival outliers removed"
- "Verify" · "0.82–0.94" · "correlation with agmarknet.gov.in, 2021–25"
- "Model" · "3-year normal" · "price vs the same month in the previous 3 years; AMBER = 20% above, shock (RED) = 50% above; deflated with World Bank CPI"

5. INSIGHTS (five insight cards: a 2 + 3 grid, or 2 + 2 + 1 with the last one wide)

INSIGHT 1 · Q4. Title: "Shocks cost ₹7.4 cr, and two years did most of the damage". Column chart, years 2018 to 2025, labels on top: 2018 0.3, 2019 1.1, 2020 2.0, 2021 0.5, 2022 0.2, 2023 0.8, 2024 2.2, 2025 0.4 (₹ cr). Columns beige #D9D2C7 except 2020 and 2024 in red. Tiny grey notes above the red columns: 2020 "Covid lockdown; heavy rain on onion", 2024 "extreme heat". Under the chart, one thin 100% bar split by vegetable with labels: Onion ₹3.3 cr (navy), Potato ₹2.4 cr (lime), Tomato ₹1.7 cr (orange). So what: "2020 and 2024 alone cost ₹4.2 cr. A shock buffer must be priced in before the bad year, not after."

INSIGHT 2 · Q5. Title: "After inflation, prices are mostly flat; the swings are the risk". Left half: three number chips for the real price change, 2022–24 vs 2015–17: "-5%" green "Onion"; "+1%" near-black "Tomato"; "+33%" red "Potato". Right half: a slope chart of volatility with two points per vegetable, "2015–17" on the left and "2022–24" on the right, lines in the vegetable colours, labels at both ends: Onion 34% → 34%, Potato 15% → 23%, Tomato 40% → 51%. Under it, grey 9 pt: "Share of months 20%+ above normal: onion 37%, potato 43%, tomato 28%." So what: "Volatility did not fall for any vegetable, so contracts and storage matter more than inflation. Potato is the one that also got dearer."

INSIGHT 3 · Q1. Title: "Every vegetable has a cheap season and a dear one". Left two-thirds: a column chart "Onion, a typical year", Jan to Dec, a thin dashed line at 1.00 labelled "year's average", labels on top. Index values (1.00 = that year's average price, 2015–2024): 1.13, 0.97, 0.81, 0.68, 0.65, 0.73, 0.85, 1.04, 1.13, 1.29, 1.45, 1.31. Columns below 0.85 green (Mar to Jul), 0.85 to 1.15 beige (Feb, Aug), above 1.15 red (Jan, Sep to Dec). Right third: a small three-row table "Cheapest vs dearest month" with columns "Vegetable", "Cheapest", "Dearest": Onion | May | Nov; Potato | Feb | Nov; Tomato | Mar | Jul. Under the table, one green number chip "7 of 10 years" with the label "onion's cheapest month fell in Mar–Jun". So what: "Buy onion and potato to store in their cheap months. Tomato cannot be stored, so lock its price before July."

INSIGHT 4 · Q3. Title: "AMBER gives a few weeks' warning, enough only if the response is agreed in advance". Left half: a horizontal bar chart "AMBER alerts that became shocks within 8 weeks", one bar per vegetable with the count and the lead time at the bar end: Onion 6 of 8 (75%) · "about 3 weeks"; Potato 3 of 8 (38%) · "about 4 weeks"; Tomato 11 of 25 (44%) · "about 1 week". Grey note: "For onion, a shock followed 15% of normal weeks; after AMBER it was 5.2x as likely." Right half: a small line chart "Proof: tomato, July 2023", May to Oct 2023: weekly price as a thick navy line, flat near ₹2,000/qtl in May and June, rising sharply from late June to about ₹10,800/qtl in early August and back near ₹2,000 by mid-September; a grey dashed normal line near ₹2,300. Three small labels on the line: "26 Jun AMBER", "3 Jul RED", "7 Aug peak ₹108/kg (4.6x normal)". So what: "One week is too short to negotiate. The response has to be agreed before the season starts."

INSIGHT 5 · Q2. Title: "Producing states sell up to 45% below the national price, even after freight". A horizontal bar chart of onion mandi price vs the national average, 2015–2025, states with 1%+ of national supply, sorted: Madhya Pradesh -45%, Maharashtra -27%, Gujarat -26%, Rajasthan -23%, Telangana -23%, Uttar Pradesh -16%, Punjab -10%, West Bengal +13%. Negative bars green, the positive bar red, labels at the bar ends. Beside it, a small three-row table "Best landed source for West Bengal kitchens": Onion | Madhya Pradesh | 22% below the local price after freight; Potato | West Bengal | buy local; Tomato | Madhya Pradesh. So what: "Compare suppliers on landed cost (mandi price + freight), not on the local mandi price."

6. FOOTER (no card, grey 8 pt): "Source: Agmarknet (DMI, Ministry of Agriculture and Farmers Welfare) via CEDA, Ashoka University; agmarknet.gov.in; World Bank CPI. The 150-kitchen caterer is illustrative. Continued on page 2: what to do."
```

---

## Page 2 prompt: what to do

```
Using the style guide above, and keeping the same look as page 1, create PAGE 2 OF 2.

LEFT BAND (navy #201F32): exactly as on page 1 (title "Aamdani Atthanni", "TOP price risk", "Group C33", "Division C · PGDM 2026–28", the six member names, "Data Visualization for Decision Making"), except the bottom reads white "Page 2 of 2" and lime "What to do".

MAIN AREA, TOP TO BOTTOM

1. HEADER (on the canvas): very large title "What to do". Beside it, smaller grey: "Five rules, each traced to an insight on page 1".

2. THE PLAN IN ONE LINE (full-width white card with a 6 px lime bar down its left edge)
Small caps "THE PLAN". 15 pt Segoe UI Semibold: "Buy in the cheap season, source from producing states, act at AMBER, and price a shock buffer into client contracts."

3. FIVE RULE CARDS (one row of five, or 3 + 2), each with a 4 px coloured top edge:
RULE 1 (red edge) · bold "BUDGET: add ₹123 per kitchen a day to client prices to cover shocks." · "Because: Insight 1, shocks cost ₹7.4 cr." · "Owner: CFO, client contracts"
RULE 2 (teal #2F6F73 edge) · bold "CONTRACTS: fix the price on 30–40% of potato and tomato; buy the rest at market price." · "Because: Insight 2, the swings are the risk." · "Owner: Head of Procurement, CFO"
RULE 3 (green edge) · bold "TIMING: buy onion to store in Mar–Jun and potato in Jan–Apr; sign tomato contracts in Jan–Apr." · "Because: Insight 3. Storing onion from Apr to Oct paid off in 9 of 11 years." · "Owner: Head of Procurement"
RULE 4 (navy edge) · bold "SOURCING for West Bengal kitchens: onion from Madhya Pradesh, potato local, tomato from Madhya Pradesh." · "Because: Insight 5, compare on landed cost." · "Owner: Head of Procurement"
RULE 5 (amber edge) · bold "SIGNALS: act at AMBER, don't wait for RED. Draw on contracts, use stored stock, switch recipes." · "Because: Insight 4. 20 of 41 AMBER alerts led to a shock within 8 weeks." · "Owner: site and mess managers"

4. BUYING CALENDAR (full-width card)
Small caps "THE CALENDAR". Title "What to do each month". Grey subtitle: "BUY + STORE: cheap, buy extra and store · LOCK CONTRACT: cheap but perishable, fix the price · BUY SPOT: normal, buy as needed · USE STOCK: dear, use stored stock · SUBSTITUTE: dear, change recipes". A clean matrix: header row "Jan" to "Dec" in bold; three rows "Onion", "Potato", "Tomato" in bold 12 pt; every cell filled edge to edge with 2 px white gaps and its action in 8-9 pt:
Onion: BUY SPOT, BUY SPOT, BUY + STORE, BUY + STORE, BUY + STORE, BUY + STORE, BUY SPOT, BUY SPOT, BUY SPOT, USE STOCK, USE STOCK, USE STOCK.
Potato: BUY + STORE, BUY + STORE, BUY + STORE, BUY + STORE, BUY SPOT, BUY SPOT, BUY SPOT, BUY SPOT, BUY SPOT, BUY SPOT, USE STOCK, BUY SPOT.
Tomato: LOCK CONTRACT, LOCK CONTRACT, LOCK CONTRACT, LOCK CONTRACT, LOCK CONTRACT, BUY SPOT, SUBSTITUTE, SUBSTITUTE, BUY SPOT, SUBSTITUTE, SUBSTITUTE, BUY SPOT.
Cell colours: BUY + STORE green #2F9E6B, white text; LOCK CONTRACT teal #2F6F73, white text; BUY SPOT beige #F4EFE8, dark text; USE STOCK orange #E96933, white text; SUBSTITUTE red #D94551, white text.

5. TWO CARDS SIDE BY SIDE
Left card, small caps "MAKING IT WORK", title "A simple operating rhythm". Four rows, each starting with a bold navy time word:
"Weekly: check each vegetable's price vs normal; start the agreed response at AMBER."
"Each order: follow the calendar and the cheapest landed source."
"Each contract: build in the ₹123 buffer or a price-escalation clause."
"Each quarter: review storage, contract cover and supplier quotes against freight."
Right card, small caps "BEYOND THE KITCHEN", title "The same data helps others". Two rows:
"Farmers and FPOs: the buyer's cheapest month is the seller's worst. Storing onion for a Nov sale pays when the swing beats storage cost; forward contracts with caterers split it."
"Policymakers: 6 of 8 onion AMBER alerts became shocks, about 3 weeks later. Releasing buffer stock at AMBER, not RED, gets supply in before the spike."

6. ASSUMPTIONS AND LIMITS (full-width card, two columns of short lines, 9.5 pt)
Small caps "ASSUMPTIONS AND LIMITS".
"150 kitchens using 20 kg each of onion and potato and 15 kg of tomato a day: illustrative."
"Modal mandi price stands in for the purchase price; APMC markets only."
"Freight (₹30/qtl per 100 km, higher on long trips), storage cost and spoilage are assumptions."
"Warning results rest on small samples (8 onion, 8 potato, 25 tomato alerts): an association, not a forecast."
"Arrivals missing for Jun–Jul 2024 and part of Dec 2023; left blank."
"Exploratory analysis of past prices; it does not predict future prices."

7. FOOTER (no card, grey 8 pt): "Sources: Agmarknet (DMI) via CEDA, Ashoka University; agmarknet.gov.in; World Bank CPI. Events: Bloomberg (Oct 2019), PIB (Oct 2020), USDA FAS (Sep 2020), NBC (Jul 2023), Business Today (Jul 2024). Interactive report: C_G33_AamdaniAtthanni_PBIX.pbix"
```

---

## Tips

- **Attach two or three report screenshots** (from the exported PDF) and add "match these colours and typography, but use an infographic layout". This helps the colours more than any wording.
- **If a page comes out cramped or garbled,** ask ChatGPT to keep the layout and fix only the text, or generate the top and bottom halves separately.
- These images are a **design mockup**. The final PDF will be rebuilt as vector graphics with the same numbers, so small text errors in the image don't matter.

## Where the numbers come from

- Extra cost ₹7.4 cr over 2018–2025 (the normal needs 3 years of history). By year: 2018 ₹0.26 cr, 2019 ₹1.10 cr, 2020 ₹2.00 cr, 2021 ₹0.46 cr, 2022 ₹0.23 cr, 2023 ₹0.79 cr, 2024 ₹2.22 cr, 2025 ₹0.36 cr. By vegetable: onion ₹3.29 cr, potato ₹2.41 cr, tomato ₹1.71 cr (Cost of Shocks decomposition tree).
- Real price change and volatility, 2022–24 vs 2015–17: Risk Trend. Months 20%+ above normal: Price Pressure donut.
- Onion typical-year index and "7 of 10 years": When to Buy (2015–2024). Cheapest and dearest month for each vegetable: Action Plan insight (onion May vs Nov, potato Feb vs Nov, tomato Mar vs Jul).
- AMBER hit rates and lead times: Early Warning (onion 6 of 8, tomato 11 of 25, potato 3 of 8; 20 of 41 together). Onion normal weeks 60 of 412 (15%), odds 5.2x.
- July 2023 tomato: July 2023 Case page. Storage 9 of 11 years: Cost of Shocks, buy Apr, use Oct, 3% spoilage, ₹15/qtl a month.
- State gaps: Wider Impact. Best landed sources: Where to Buy and the Action Plan (West Bengal home, all seasons, freight ₹30).
- Cleaning counts (194 / 1,007 / 130) and the agmarknet cross-check: data preparation notes.
