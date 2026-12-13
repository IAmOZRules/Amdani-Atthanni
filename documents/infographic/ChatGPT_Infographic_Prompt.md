# ChatGPT image prompt: project infographic (Power BI look)

Paste everything inside the box into ChatGPT (image generation, portrait 1024 x 1536). Numbers come from the Power BI model with default settings and match the final report export (`C_G33_AamdaniAtthanni.pdf`), checked on 13 Dec. Attaching 2-3 pages of that PDF as images (Price Pressure, Risk Trend, Action Plan) with the prompt helps the model copy the style.

---

```
Create one tall portrait infographic (2:3) that looks exactly like a page from our Microsoft Power BI report, not like a generic infographic. Think of it as a high-resolution screenshot of a custom Power BI report canvas, laid out as one long executive poster. Flat, clean, data-dense, business-like. Every text string below must be spelled exactly as written. English only. Do not add any numbers, logos, people or brands that are not listed here.

STRICTLY AVOID
No icons, no illustrations, no clip-art, no vegetable drawings, no people, no emoji, no badges, no ribbons, no banners, no 3D, no gradients, no glow, no photos, no decorative shapes, no circular infographic motifs, no map of India. Nothing that looks like a Canva or stock infographic template. Only the elements a Power BI report contains: rounded white cards, text, KPI numbers, charts, tables, a matrix and flat buttons.

THE POWER BI LOOK (apply everywhere)
- Canvas background: warm greige #E2DBD2, filling the whole image.
- Cards: plain white #FFFFFF rectangles with 14 px rounded corners, no border, an almost invisible soft shadow, 12 px gaps between cards. Card padding 16 px. Everything inside cards is left-aligned except KPI cards.
- Font: Segoe UI throughout. Page title Segoe UI Semibold, very large, near-black #1D1D1D. Card titles Segoe UI Semibold 13 pt #1D1D1D. Card subtitles Segoe UI 9 pt grey #71716F, one line, directly under the title. Body text 11 pt #1D1D1D. Axis labels 9 pt grey #71716F.
- KPI card: white rounded card, one big centred number in Segoe UI Semibold about 30 pt, and under it a short grey #71716F label in 10 pt. Number colours carry meaning: red #D94551 = bad, amber #C27C0E = caution, green #2F9E6B = good, near-black #1D1D1D = neutral.
- Charts: Power BI default style. No chart borders, no axis lines, very faint or no gridlines, grey axis labels, a legend row at the top-left of the chart made of small filled circles followed by grey text, data labels in 9 pt directly on bars or points.
- Status colours: red #D94551 (RED, shock, dear), amber #F0A73A (AMBER), green #2F9E6B (cheap, good), light green #A8D8C0 (slightly cheap), pink #F4C7CB (slightly dear), beige #D9D2C7 (normal), navy #201F32 (main line), grey #8C8A99 (comparison line), teal area #8FD3CC, teal line #2F6F73, orange #E96933.
- Vegetable colours (used in any multi-vegetable chart): Onion navy #201F32, Potato lime #DAF376, Tomato orange #E96933.
- Buttons: flat steel blue #5B7FC7 rounded rectangles, white Segoe UI Semibold text, centred.
- Section labels: a thin rounded white bar spanning the width with small bold caps text, e.g. "WHY THIS PLAN", followed by grey helper text on the same line.

OVERALL LAYOUT
A dark navy sidebar on the left (about 14% of the width, full height) and the main canvas on the right. The main canvas is a grid of white cards in rows, exactly like the report pages.

LEFT SIDEBAR (navy #201F32, 16 px rounded corners, inset 8 px from the canvas edge; no chapter list, no navigation buttons)
- Top: "Aamdani" and on the next line "Atthanni" in white Segoe UI Semibold 18 pt. Under it in lime #DAF376, 10 pt: "TOP price risk". Under that, in white 9 pt: "Managing onion, potato and tomato price shocks for a contract caterer".
- A thin lime #DAF376 rule, then a small lime rounded tag with navy bold text "Group C33", and under it in white 9 pt "Division C · PGDM 2026–28".
- The group members as a plain vertical list in white Segoe UI 11 pt, generous spacing, no bullets, no photos, no icons:
  "Shreyaans Nahata"
  "Pratyasha Panigrahi"
  "Aarav Jagatramka"
  "Rasmi Bhukta"
  "Kanav Kukar"
  "Chittash K"
- Under the names, grey #B8B6C2 9 pt: "Data Visualization for Decision Making".
- Bottom of the sidebar, small text: "Source" in white, then in lime #DAF376: "Agmarknet (DMI) via CEDA", "CPI: World Bank".

MAIN CANVAS, TOP TO BOTTOM

ROW 1: PAGE HEADER (no card, sits directly on the greige canvas)
- Left: very large title "Aamdani Atthanni, Kharcha Rupaiya". On the same line, smaller bold #1D1D1D text "Earning half a rupee, spending a whole one", then grey #8C8A99 small text "Mandi data Jan 2015 to Oct 2025 · 150-kitchen caterer (illustrative)".
- Next line, 13 pt #4A4946, the headline sentence: "Price shocks cost a 150-kitchen caterer an extra ₹7.4 cr in 2018-2025. Prices are not rising faster than inflation; the swings are the risk, and a plan agreed in advance protects the margin."
- Far right of the header: a segmented toggle of three flat buttons: "Onion" (selected: filled #201F32 with white text), "Potato" and "Tomato" (unselected: #F4EFE8 fill, thin grey border, dark text). To its left, a small steel-blue #5B7FC7 rounded button with white text "Data notes".

ROW 2: SIX KPI CARDS IN A ROW (equal width)
1. "₹7.4 cr" red, label "Extra cost of shocks, 2018-25"
2. "28%" red, label "of 2024 vegetable spend"
3. "300" near-black, label "Shock weeks, all three"
4. "2.2x" amber, label "Onion, Nov vs May price"
5. "6 of 8" green, label "Onion AMBER alerts that became shocks"
6. "₹123" amber, label "Buffer per kitchen a day"

ROW 3: THREE CARDS (equal width)
Card "The problem" (text card with a semibold title): "Contract caterers run campus, office and hospital kitchens on per-plate fees fixed for a semester or a year. Onion, potato and tomato (TOP) are in almost every meal and their mandi prices can double within weeks. The fee cannot rise, so every shock comes straight out of margin." Then a bold line "Who decides:" followed by "Head of Procurement (primary); CFO and client contracts; site and mess managers."
Card (chapter 1, the problem). Title: "Onion was in shock in 22 of 93 months". Subtitle: "Months vs normal · AMBER 20–50% above, shock 50%+". A Power BI donut chart with a white hole, no legend, five slices clockwise from the top: "20%+ below" 25% green #2F9E6B, "0–20% below" 19% light green #A8D8C0, "0–20% above" 19% beige #D9D2C7, "AMBER" 13% amber #F0A73A, "Shock" 24% red #D94551. Each slice has a thin grey leader line to an outside label with the band name and share, e.g. "Shock 24%". In the hole: "37%" in amber #C27C0E Segoe UI Semibold 26 pt and under it, grey 8 pt, "of months ran hot". Under the donut, one bold 10 pt line: "Onion cost 20%+ more than usual for the month in 34 of 93 months (37%): 12 AMBER, 22 shock. That is about 4 months a year."
Card "Five decision questions", formatted like a Power BI table: bold header row "Q", "Question", "Answered in", a thin dark rule under the header, light grey lines between rows:
  Q1 | When to buy? | When to Buy
  Q2 | Where to buy, after freight? | Where to Buy
  Q3 | Can a shock be anticipated? | Early Warning
  Q4 | How large is the risk; does storage help? | Cost of Shocks
  Q5 | Is the risk rising, after inflation? | Risk Trend

ROW 4: ONE FULL-WIDTH TABLE CARD "Data and preparation"
Subtitle: "Agmarknet daily mandi prices and arrivals (Directorate of Marketing and Inspection), via CEDA, Ashoka University"
A Power BI table with bold header row "Step", "What we did", "Result" and thin row lines:
  Source | Daily min, max and modal price and arrivals; 31 states and UTs; Jan 2015 to Oct 2025 | 282,578 records
  Clean | Price outliers removed (15-day rolling median); modal prices outside min-max corrected; arrival outliers removed | 194 / 1,007 / 130 rows
  Verify | Cross-checked with agmarknet.gov.in, 2021-25 | correlation 0.91 tomato, 0.82 onion, 0.94 potato
  Model | Star schema: 2 fact tables, 4 dimensions; seasonal norm = same month, previous 3 years; prices deflated with World Bank CPI | AMBER = 20% above normal, RED = 50% above

ROW 5: TWO CHART CARDS SIDE BY SIDE
Left card (chapter 2, the stakes). Title: "Shocks cost most in 2020 and 2024". Subtitle: "Extra cost of shocks for 150 kitchens, ₹ cr · all three vegetables". A Power BI clustered column chart, years 2018 to 2025 on the x-axis, values labelled on top of each column: 2018 0.3, 2019 1.1, 2020 2.0, 2021 0.5, 2022 0.2, 2023 0.8, 2024 2.2, 2025 0.4. Columns beige #D9D2C7 except 2020 and 2024 in red #D94551. Two small grey annotations in 9 pt above the red columns: 2020 "Covid lockdown hit potato supply; rain hit the onion crop", 2024 "Extreme heat cut onion and potato output".
Right card (chapter 3, the diagnosis). Title: "Onion prices rise only with inflation; the swings are the risk". Subtitle: "Volatility 2015-17 → 2022-24: tomato 40% → 51%, potato 15% → 23%, onion 34% → 34%". A Power BI area chart, years 2015 to 2025: legend "What you pay (₹/qtl)" (grey #8C8A99 line with small round markers) and "After inflation (2015 ₹)" (light teal #8FD3CC filled area with a teal outline and markers). Grey line values: 2316, 1147, 1703, 1606, 2224, 2488, 2294, 1850, 2077, 3096, 2277. Teal area values: 2316, 1093, 1570, 1425, 1902, 1996, 1750, 1323, 1406, 1997, 1434. Y-axis labels ₹0 to ₹3,000. A small plain-text note inside the plot, top-left: "↘ The gap between grey and teal is general inflation, about 5% a year. Onion itself is not getting dearer."

ROW 6: TWO CHART CARDS SIDE BY SIDE
Left card (chapter 4, timing). Title: "Onion usually costs 55% less in May than in Nov". Subtitle: "A typical year · 1.00 = the year's average price · cheap season Mar-Jun held in 7 of 10 years". A Power BI column chart Jan to Dec with labels on top: Jan 1.13, Feb 0.97, Mar 0.81, Apr 0.68, May 0.65, Jun 0.73, Jul 0.85, Aug 1.04, Sep 1.13, Oct 1.29, Nov 1.45, Dec 1.31. Colours: Mar, Apr, May, Jun, Jul green #2F9E6B; Feb and Aug beige #D9D2C7; Jan, Sep, Oct, Nov, Dec red #D94551.
Right card (chapter 5, sourcing). Title: "Producing states sell onion up to 45% below the national price". Subtitle: "State mandi price vs national average, 2015-2025 · states with 1%+ of national supply". A Power BI horizontal bar chart with a vertical zero line, bars sorted, labels at the bar ends: West Bengal +13%, Punjab -10%, Uttar Pradesh -16%, Telangana -23%, Rajasthan -23%, Gujarat -26%, Maharashtra -27%, Madhya Pradesh -45%. Negative bars green #2F9E6B, the positive bar red #D94551. Under the chart, one line of 10 pt text: "For West Bengal kitchens: cheapest landed onion is from Madhya Pradesh, 22% below the local price after freight. Backup: Uttar Pradesh."

ROW 7: ONE WIDE CHART CARD (chapter 6, signals) WITH A KPI COLUMN
Title: "Onion: a shock usually came 3 weeks after the price crossed AMBER". Subtitle: "Monthly price and supply vs normal for the season. Orange dots = AMBER alerts, pink bands = shock months. Supply (teal) drops as price (black) rises." A Power BI line chart from 2018 to 2025, y-axis -100% to +250%: a thick navy #201F32 line "Price vs normal" that swings between about -40% and +230% (big peak late 2019, smaller peaks 2021, 2023 and a broad hump in 2024), a thin teal #2F6F73 line "Supply vs normal" that moves between about -50% and +60%, mostly opposite to the price line, light pink #F4C7CB vertical shaded bands where it is above +50%, a dashed red #D94551 horizontal line labelled "RED (+50%)" at the right end, a dashed amber #F0A73A line labelled "AMBER (+20%)", and seven orange #E96933 dots where the line first crosses the amber line. Legend row: "Shock months (+50%)", "Supply vs normal", "AMBER (+20%)", "RED (+50%)", "Price vs normal", "AMBER alert".
On the right side of the same row, four small stacked KPI cards: "6 of 8" green "Onion AMBER alerts that became shocks"; "60 of 412" near-black "Normal weeks followed by a shock"; "5.2x" green "Shock odds after AMBER vs normal"; "3 wks" green "Typical time to act". Under them in grey 9 pt: "Tomato 11 of 25 (1 week) · Potato 3 of 8 (4 weeks)".

ROW 8: CASE STUDY (chapter 7), A ROW OF FIVE SMALL KPI CARDS PLUS ONE CHART CARD
Five small KPI cards in a row: "26 Jun" amber "First warning (AMBER)"; "₹108" red "Highest weekly price, ₹/kg"; "4.6x" red "Peak price vs normal"; "-62%" red "Lowest supply vs normal"; "₹0.71 cr" red "Extra cost across 150 kitchens".
Under them, a wide chart card. Title: "July 2023: tomato hit ₹108/kg, and AMBER came only one week before RED". Subtitle: "Price crossed AMBER on 26 Jun and RED a week later. It peaked at 4.6x normal on 7 Aug and was back to normal by 11 Sep." A Power BI line chart, May to Oct 2023, weekly: a thick navy line "Weekly price (₹/qtl)" that is flat near 2,000 in May and June, rises sharply from late June to a peak of about 10,800 in early August, then falls back to about 2,000 by mid-September; a grey line "Normal for the season" flat near 2,300; a dashed amber line "AMBER: 20% above normal" and a dashed red line "RED: 50% above normal" just above the grey line. One plain-text 9 pt note at the peak: "One week is too short to negotiate. Only a response agreed in advance works."

ROW 9: THE PLAN (chapter 8)
Section label bar: "WHY THIS PLAN" in small bold caps, then grey text "Each rule comes from one chapter of the story."
Five equal steel-blue #5B7FC7 rounded buttons in one row, white bold centred text, 3-4 lines each:
  "2 · BUDGET: add ₹123 per kitchen a day to client prices to cover shocks."
  "3 · CONTRACTS: fix the price on 30-40% of potato and tomato; buy the rest at market price."
  "4 · TIMING: buy onion to store in Mar-Jun and potato in Jan-Apr; sign tomato contracts in Jan-Apr."
  "5 · SOURCING for West Bengal kitchens: onion from Madhya Pradesh, potato local, tomato from Madhya Pradesh."
  "6 · SIGNALS: act at AMBER, don't wait for RED. 20 of 41 AMBER alerts led to a shock within 8 weeks."
Below, a full-width white card. Title: "Buying calendar: what to do each month". Subtitle: "BUY + STORE: cheap, buy extra and store · LOCK CONTRACT: cheap but perishable, fix the price · BUY SPOT: normal, buy as needed · USE STOCK: dear, use stored stock · SUBSTITUTE: dear, change recipes". A Power BI matrix: header row "Vegetable, Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec" in bold with a thin dark rule below; vegetable names in bold 12 pt; each cell filled edge to edge with white 1 px gaps and its action text in small caps-style 9 pt:
  Onion: Jan BUY SPOT, Feb BUY SPOT, Mar BUY + STORE, Apr BUY + STORE, May BUY + STORE, Jun BUY + STORE, Jul BUY SPOT, Aug BUY SPOT, Sep BUY SPOT, Oct USE STOCK, Nov USE STOCK, Dec USE STOCK.
  Potato: Jan BUY + STORE, Feb BUY + STORE, Mar BUY + STORE, Apr BUY + STORE, May BUY SPOT, Jun BUY SPOT, Jul BUY SPOT, Aug BUY SPOT, Sep BUY SPOT, Oct BUY SPOT, Nov USE STOCK, Dec BUY SPOT.
  Tomato: Jan LOCK CONTRACT, Feb LOCK CONTRACT, Mar LOCK CONTRACT, Apr LOCK CONTRACT, May LOCK CONTRACT, Jun BUY SPOT, Jul SUBSTITUTE, Aug SUBSTITUTE, Sep BUY SPOT, Oct SUBSTITUTE, Nov SUBSTITUTE, Dec BUY SPOT.
  Cell colours: BUY + STORE green #2F9E6B with white text; LOCK CONTRACT dark teal #2F6F73 with white text; BUY SPOT beige #F4EFE8 with dark text; USE STOCK orange #E96933 with white text; SUBSTITUTE red #D94551 with white text.

ROW 10: OBSERVATION / INSIGHT / RECOMMENDATION STRIP (three equal white cards, exactly like the bottom strip of every report page)
Each card has, on the left, a big coloured key figure (Segoe UI Semibold 26 pt) with a small grey caption under it, and on the right a small bold caps header and 11 pt body text.
  Card 1: key figure "₹7.4 cr" red, caption "extra cost". Header "OBSERVATION" in grey #71716F. Body: "Shocks hit every year from 2018. 2020 and 2024 alone cost ₹4.2 cr, driven by Covid and extreme heat."
  Card 2: key figure "34% → 34%" near-black, caption "onion volatility". Header "INSIGHT" in navy #201F32. Body: "After inflation, onion and tomato are no dearer than in 2015-17. The risk is the swings, and fixed per-plate fees absorb all of it."
  Card 3: key figure "4 rules" green, caption "agreed in advance". Header "RECOMMENDATION" in green #2F9E6B. Body: "Buy in the cheap season, source from producing states, act at AMBER, and build ₹123 per kitchen a day into client prices."

ROW 11: THREE CARDS SIDE BY SIDE (equal width)
Left card "Making it work" with three lines, each starting with a bold word: "Weekly: check price vs normal; start the agreed response at AMBER." / "Each order: follow the buying calendar and the cheapest landed source." / "Each contract: price in the buffer or an escalation clause; review storage and contract cover every quarter."
Middle card "Beyond the kitchen" (text only, no chart), with a grey subtitle "Other stakeholders" and two lines, each starting with a bold word: "Farmers and FPOs: the buyer's cheapest month is the seller's worst. Onion bottoms in May and peaks in Nov (2.2x); storing for a Nov sale pays when the swing beats storage cost, and forward contracts with caterers split it." / "Policymakers: 6 of 8 onion AMBER alerts became shocks, about 3 weeks later. Releasing buffer stock at AMBER, not RED, gets supply in before the spike."
Right card "Assumptions and limits" with short bullet lines in 10 pt: "150 kitchens using 20 kg each of onion and potato and 15 kg of tomato a day: illustrative, adjustable in the report." / "Modal mandi price stands in for the purchase price; APMC markets only." / "Freight and storage costs are assumptions." / "Warning results rest on small samples (8 onion, 25 tomato, 8 potato alerts): an association, not a forecast." / "Arrivals missing for Jun-Jul 2024 and part of Dec 2023; left blank."

FOOTER (no card, grey #71716F 8 pt text on the canvas, left-aligned)
"Sources: Agmarknet (DMI, Ministry of Agriculture and Farmers Welfare) via CEDA, Ashoka University; agmarknet.gov.in; World Bank CPI. Events: Bloomberg (Oct 2019), PIB (Oct 2020), USDA FAS (Sep 2020), Emerald JADEE (2021), NBC (Jul 2023), Business Today (Jul 2024). Interactive report: C_G33_AamdaniAtthanni_PBIX.pbix"

FINAL CHECKS
It must look like a real Power BI report: same greige canvas, same white rounded cards, same navy sidebar with lime accents (group details only, no chapter list), same Segoe UI typography and the same flat chart styling. Nothing overlaps or is cut off. Every number appears exactly as written. Use the ₹ symbol. Do not use em dashes.
```

---

## Tips for using it

- **Attach screenshots.** Upload two or three report screenshots with the prompt and add: "Match the visual style of the attached Power BI screenshots exactly." This does more for the look than any wording.
- **If it comes out cramped or garbled, split it in two.** Generate rows 1 to 6 as one image and rows 7 to 11 as a second image, both 1024 px wide with the same sidebar, then stack them in the PDF. Each half then has room for legible text.
- **Fixing text.** For small text errors, ask ChatGPT to "keep the layout, colours and charts; fix the text exactly as given". Check every number against this file before exporting `C_G33_AamdaniAtthanni_Infographic.pdf`.
- **Where the numbers come from** (report at default settings):
  - Extra cost ₹7.4 cr over 2018-2025. The seasonal norm needs three years of history, so 2015-2017 have no shock cost.
  - Cost by year: 2018 ₹0.26 cr, 2019 ₹1.10 cr, 2020 ₹2.00 cr, 2021 ₹0.46 cr, 2022 ₹0.23 cr, 2023 ₹0.79 cr, 2024 ₹2.22 cr, 2025 ₹0.36 cr.
  - Price Pressure donut (onion, 2015-2025 months with a normal): 23 / 18 / 18 / 12 / 22 months by band, 34 of 93 at AMBER or worse.
  - Sourcing figures are from Where to Buy (onion, West Bengal home, all seasons, freight ₹30).
  - Onion yearly nominal and real prices are from Risk Trend. The typical-year index and "7 of 10 years" are from When to Buy (2015-2024). State gaps are from the model.
- **2020 onion event.** Now cited: PIB press release of 23 Oct 2020 (heavy rain in onion districts, buffer release) and USDA FAS (export ban of 14 Sep 2020).
