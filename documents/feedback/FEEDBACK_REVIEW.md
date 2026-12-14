# Feedback review: what is left to do

**Date:** 11 Dec 2026, updated 12 Dec. **Due:** 14 Dec, end of day (.pbix, data and infographic on the LMS).

**Inputs reviewed:**
- `documents/team-plans/v2-plan/DASHBOARD_V2_CHANGE_PLAN.md` and `README.txt`: the team's plan from the handwritten review notes.
- `documents/team-plans/Aamdani_Atthanni_AI_Agent_Implementation_Brief.md`: the brief on story, exploratory framing and visual variety.

Both were checked against the current report: 9 main pages, 2 hidden pages, 274 measures. Items that were already in the report on 11 Dec are left out. Items finished since then are marked **Done** with the date; see "Done since 11 Dec" at the end.

**Priority:** Must = asked for directly in the feedback. Should = clearly strengthens the story or the marks. Nice = only if time allows.
**Effort:** S = under an hour. M = a few hours. L = most of a day.

---

## 1. The story the dashboard should tell

> **Superseded 12 Dec by section 12** (final story order, no new pages). Kept for the record.

**One-sentence answer:** TOP price shocks are frequent, costly and specific to each vegetable, but the history shows when to buy, where to buy from and which signals to act on, and those levers together make up a procurement plan.

The pages should read as one business argument: situation, stakes, causes, levers, stress test, plan. The suggested order:

| # | Page | Role in the story | Question it answers |
|---|---|---|---|
| 1 | Price Pressure | Situation | Where do prices stand against normal, and how often do they spike? |
| 2 | Cost of Shocks | Stakes | How much did shocks cost a 150-kitchen operator, and by vegetable? |
| 3 | Shock Stories (new) | Causes | Which real-world events lie behind each spike? |
| 4 | Risk Trend | Is it getting worse? | Is the problem the price level or the volatility? |
| 5 | When to Buy | Lever 1: timing | Which months were reliably cheap or dear? |
| 6 | Where to Buy (with landed cost) | Lever 2: sourcing | Which states are cheaper *after freight* from my home state? |
| 7 | Early Warning | Lever 3: signals | What came before past shocks, and how often? |
| 8 | July 2023 Case | Stress test | How would the levers have played out in a real crisis? |
| 9 | Action Plan | The plan | What should I do this month and this year, and why? |
| A | Wider Impact | Appendix | Secondary audience (see B21 in PROPOSAL_REVIEW). |
| B | Explore the Data | Appendix | Free exploration with no story imposed. |
| C | Data and Method | Appendix | Sources, cleaning, definitions, limitations. |

**Why this order:** the stakes come before the levers. Cost of Shocks moves up so the viewer knows what each lever protects before seeing it. The storage simulator stays on that page and the Action Plan links back to it.

---

## 2. Story flow and navigation

| ID | Priority | Effort | Item | Notes |
|---|---|---|---|---|
| S1 | Must | S | Reorder pages as in section 1 | `pages.json` `pageOrder` plus the sidebar navigator. Check that nav still fits once new pages are added. |
| S2 | Must | M | Chapter label and Previous / Next buttons on every main page | From plan §3b. Each page names its chapter ("3 of 9 · Causes") so the viewer always knows where they are in the argument. |
| S3 | Must | M | "Why this plan" evidence row on the Action Plan | From plan §3c. One button per recommendation, each jumping to the page that proves it. This is what makes the story end in the plan. Update the button wording to the final page order. |
| S4 | Should | S | Link each page's Recommendation box to the matching Action Plan row | A small "See in plan" button beside the Recommendation box. |
| S5 | Should | S | Mark dynamic content as live | Plan §3d. A small "Live: follows your filters" tag on dynamic headers and key figures, so the viewer can tell computed text from fixed text. Keep it subtle; one tag per page header is enough. |
| S6 | Nice | S | Opening line on Price Pressure that previews the story | One sentence naming the three levers, plus a "Start the story" button to page 2. |

---

## 3. Exploratory, not predictive

The feedback asks for exploratory analysis only. Items to fix:

| ID | Priority | Effort | Item | Notes |
|---|---|---|---|---|
| E1 | **Done** | S | Reframe Early Warning as "what came before past shocks" | **Done 12 Dec.** Header, strip and chart title now read as history: "X of Y onion AMBER crossings turned into a shock within 8 weeks, a median N weeks later". Card labels: "AMBER → shock in 8 wks", "Normal week → shock". Original note: Subtitle and strip should read as historical association: "In past data, X of Y AMBER weeks were followed by a RED week within N weeks." Avoid "warns", "predicts" and "will". Consider the page subtitle "Signals that preceded past shocks". |
| E2 | Must | S | Show sample sizes next to every rate | **Partly done 12 Dec:** the AMBER hit-rate card shows "X% (h of w)" via `Trigger Hit Rate Txt`. Still to do: the normal-week rate and the odds card. Original note: `Trigger Hit Rate %`, `Trigger Odds Multiplier` and `Base Shock Rate %` need their denominators on the card ("6 of 8 triggers"). `Ref Trigger Sample` exists; it still has to go on the card (A6/B10). |
| E3 | **Done** | S | Relabel "Next month" on the Action Plan | **Done 12 Dec.** Column now reads "Next month: usual call"; the subtitle states it is the 2015-2024 calendar pattern. Original note: `Next Month Call` is a calendar pattern, not a forecast. Label it "Typical for <month> (2015-2025)". |
| E4 | **Done** | S | Wording sweep | **Done 12 Dec** on Early Warning, July 2023 Case, Action Plan and Wider Impact text measures and headers. Original note: Check every `Txt *` measure, textbox and button for "will", "predict", "forecast", "expect" and "likely". Rewrite as past tense or conditional ("historically", "in X of Y years"). |
| E5 | **Done** | S | Show data coverage on every page | **Done 12 Dec.** Every page header carries "Historical mandi data: Jan 2015 to Oct 2025". Original note: "Data: 1 Jan 2015 to 30 Oct 2025, not live prices". It can go in the existing source note. |
| E6 | Should | S | Label illustrative inputs | Kitchens, kg per day, freight, storage loss and storage cost are assumptions. Tag those slicers and the cards that depend on them "Illustrative scenario". |
| E7 | Should | M | Data and Method appendix page | Sources, cleaning steps (194 price outliers, 1,007 modal corrections, 130 arrival outliers), definitions (seasonal norm = same month, previous 3 years; shock = +50%; CV), and limitations (APMC coverage only, modal price as a proxy, no caterer revenue data). This also covers D4. |
| E8 | Should | S | Reconcile headline numbers once | ₹2.2 cr and 28% of 2024 TOP spend, the trigger hit rates, and the 4.6x tomato peak. For each, record the measure, filter, period and unit on the method page, so the infographic and the report agree. |

---

## 4. More visual types

Today the report has line, column, bar, scatter, map, matrix, table, card, decomposition tree and ribbon charts. The visuals below add variety, and each answers a business question. All are built-in.

| ID | Priority | Effort | Visual | Page | Question it answers | Data ready? |
|---|---|---|---|---|---|---|
| V1 | Must | M | **Waterfall: cost of a shock** | Cost of Shocks | Normal spend, plus shock extra, minus storage saving, equals what is left exposed | Extra cost and storage gain exist. Needs one measure per step and a small step table for the axis. |
| V2 | Must | M | **Shock events timeline + event table** | Shock Stories (new) | Which event caused which spike (Covid 2020, onion 2019-20, tomato 2023, 2024) | Plan §4 and §8. Needs the `Shock Events` table. Its "what happened" column is external context, so cite the news sources and label it as such. |
| V3 | Must | M | **Sourcing sweet spot quadrant** | Where to Buy | Which states are cheap *and* stable after freight | The scatter exists. Switch X to landed price, size bubbles by arrival share, and add average reference lines on both axes to make four quadrants. Label the quadrants in the subtitle. |
| V4 | **Done** | M | **Landed cost against the home price** | Where to Buy | Which states beat my local price after freight | **Done 12 Dec as a treemap**, not bars (more visual variety): one tile per major state that beats the home price, sized by ₹ saved per tonne, shaded by % saving; title counts the winning states. Original note: From plan §5. One bar per major state with a reference line at the home price. Merge this into Where to Buy rather than adding a page (see section 6). |
| V5 | Should | M | **Shock fingerprint (scatter)** | Risk Trend or Shock Stories | Are shocks long, deep, or both, and which vegetable has which pattern? | Partly ready. `fact_weekly_signal` has `shock_start` and `shock_length_wks` per episode. The peak deviation per episode needs a new column or a calculated episode table. |
| V6 | Should | M | **Risk vs price matrix** | Risk Trend | Is each vegetable a cost problem, a volatility problem or both? | Ready: `Real Change 2022-24 vs 2015-17 %` (X) and `Volatility Change` (Y), one point per vegetable, with quadrant lines at 0. |
| V7 | Should | S | **Small multiples** | Risk Trend | The three vegetables side by side on the same scale | Use the line chart's built-in small multiples on vegetable for CV by year. |
| V8 | Should | M | **Pareto of shock cost** | Cost of Shocks | Which few vegetable-years drive most of the cost? | A line-and-column combo: extra cost by vegetable-year, sorted, with a cumulative % line. Needs one cumulative-share measure. |
| V9 | Should | M | **Treemap of supply** | Where to Buy or Explore | Where the supply comes from and how concentrated it is | Region, then state, sized by `Arrival Share %`. |
| V10 | Should | S | **Price meter (bullet style)** | Price Pressure | How far the current price sits from normal (100% = normal, 120% = AMBER, 150% = RED) | The brief's "Atthanni Meter". Use a bar with target lines, or the KPI visual, rather than a gauge (see section 7). |
| V11 | Nice | M | **Seasonal opportunity ring** | When to Buy | Cheap, transition and dear months on a 12-month circle | Twelve equal slices coloured by month class, one ring per vegetable. Only if it reads more clearly than the existing heatmap; otherwise skip. |
| V12 | Nice | M | **Key influencers** | Explore | What is associated with shock weeks (vegetable, season, arrival gap)? | Weekly grain in `fact_weekly_signal` is enough. Title it as association, not cause. |
| V13 | Nice | S | **Week x year heatmap** | Explore or Early Warning | Where the shock weeks cluster across the decade | Plan §6 "thaliStrip". Matrix of `Wk Price vs Norm %` with cell colour rules. |

Target: about 5 new visual types (V1-V4 plus one of V5, V6 or V8). Beyond that, each addition crowds a page that already holds 8 to 12 visuals.

---

## 5. Page-level gaps from the brief

| ID | Priority | Effort | Page | Item |
|---|---|---|---|---|
| P1 | Should | S | Price Pressure | Card showing which vegetable is the largest share of shock cost ("Onion: 45% of shock spend"). Needs one share measure. |
| P2 | Should | S | When to Buy | Show the cheapest and dearest windows and the gap between them as one sentence or card pair. `Peak-to-Trough Swing` exists. |
| P3 | Must | S | Where to Buy | **Freight break-even:** the freight per quintal at which the best outside state stops beating the home price. New measure; plan §8 has a draft (`Break-even Freight`). |
| P4 | Should | S | Cost of Shocks | **Storage break-even:** the storage loss % at which storing stops paying off. New measure. |
| P5 | Nice | M | Cost of Shocks | Escalation clause with an explicit pass-through % parameter. Without one, "avoided cost" can't be shown honestly. |
| P6 | Should | M | July 2023 Case | Zoom the chart per step: set a date filter per bookmark in Desktop and update the bookmark. |
| P7 | Nice | M | July 2023 Case | "What if we had acted at AMBER?" Two bars, spot buying vs the playbook, with every assumption stated on the visual. |
| P8 | Should | M | Action Plan | **Where to Buy part done 12 Dec:** clicking a state on the map sets the home state for the whole page (cards, treemap, strip). Action Plan picker still open. Original item: Home state picker plus primary and backup source per vegetable. `Best Source (last 3 yrs)` and `Backup Source State` exist. Sync the Home State slicer with Where to Buy. |
| P9 | Nice | M | Action Plan | Scorecard: five separate columns (price, volatility, supply, storage feasibility, sourcing flexibility) per vegetable. No composite score. |
| P10 | **Done** | S | Wider Impact | **Done 12 Dec.** Text now describes mandi price patterns only (peak and trough months, highest-price market, buffer release at AMBER); no income or welfare claims. Strip insight added; KPI cards colour-coded. B21 decision still open. Original item: Remove or soften any line that reads as farmer income or welfare. Mandi modal prices can't show that. Decide B21 (keep as an appendix or cut). |

---

## 6. New pages from the plan: keep, merge or drop

| Page | Recommendation | Reason |
|---|---|---|
| **Shock Stories** | **Keep** (Must) | It directly answers the "show shocks in cost: Covid etc." note and adds two new visual types (V2). Make the strip text dynamic instead of the fixed sentences in plan §4, so it follows the slicers. |
| **Landed Cost** | **Merge into Where to Buy** | Where to Buy already holds the Home State slicer, freight slicer, landed price and saving measures. A second page splits one decision across two screens. Add V3, V4 and P3 there; move the map to a smaller slot or to State Detail if space runs out. |
| **Thali Meter** | **Fold into Cost of Shocks** | The per-plate idea is strong for a CFO. Add one "cost per plate vs normal" card plus the plates parameter to Cost of Shocks (`Risk Buffer per Plate-Day` already exists), not a full page with gauges. |
| **Explore the Data** | **Keep as an appendix** (Should) | It meets "exploratory, many visual types" without cluttering the story pages. Host V9, V12 and V13 there with a decomposition tree. |
| **Data and Method** | **Add** (Should) | See E7. |

The result is 11 visible pages (9 in the story, 2 or 3 appendices) instead of the plan's 13.

---

## 7. Where the two documents disagree

| Topic | Plan says | Brief says | Recommendation |
|---|---|---|---|
| Gauges | Three gauges on Thali Meter | Avoid decorative gauges | Use the bullet-style meter (V10). |
| Strip text on new pages | Fixed sentences with hard-coded numbers | Text must follow the filters | Write `Txt <Page> Obs/Insight/Rec` measures, as on the other pages. |
| Waterfall | Extra cost year by year | Normal, shock extra, mitigation, residual | The brief's version (V1) tells the business story; build that one. |
| Signal pill on every Insight box | A green/red pill per page | Not mentioned | Skip it. The coloured key figure in each box already does this job; a pill would repeat it. |
| Page count | 13 pages | Don't overload | Merge as in section 6. |
| Helper scripts (`model_v2.py`, `report_v2.py`) | Run them | Don't duplicate measures | **Don't run them.** They were written against an older report and would overwrite current visuals. Several of their measures duplicate existing ones (`Volatility Change %` vs `Volatility Change`; `Home Price (line)` vs `Home State Price`). Use them as a source of DAX to copy one measure at a time. |

---

## 8. Packaging (from PROPOSAL_REVIEW, still open)

| ID | Priority | Item |
|---|---|---|
| D1 | Must | Save as `C_G33_AamdaniAtthanni_PBIX.pbix`. |
| D2 | Must | `DataFolder` still points to a local path. The .pbix keeps the imported data, but also zip the `data/` folder and note the parameter in the hand-in. |
| D6 | Must | Infographic: problem, decision-maker, questions, data and prep, 3-5 insights with evidence, recommendations, limitations. Add the Covid / event insight from Shock Stories and cite the news sources. |

---

## 9. Suggested order of work (12-14 Dec)

> **Superseded 12 Dec by sections 12 and 13.** Kept for the record.

1. ~~**Framing fixes** (E1-E5, E3, P10)~~ Done 12 Dec, except E2 for two cards. Small, and the most direct response to "exploratory, not predictive".
2. **Story order and navigation** (S1-S3).
3. **Shock Stories page** (V2), with dynamic strip text.
4. **Where to Buy upgrade** (V3, V4, P3, P8 sync). V4 and the Where to Buy half of P8 done 12 Dec.
5. **Cost of Shocks** (V1 waterfall, per-plate card, P4).
6. **Risk Trend** (V6 matrix, V7 small multiples).
7. **Explore appendix** and **Data and Method page** (E7, E8).
8. Remaining Should and Nice items as time allows.
9. **Final pass:** click through every page, test slicers at their extremes, save as .pbix, build the infographic.

---

## 10. Decisions for the team

> Items 1, 2 and 4 were settled by the final story plan (section 12): Cost of Shocks moved to page 2, no new pages, no new visual types. Item 3 (B21) is still open.

1. Confirm the story order in section 1, especially moving Cost of Shocks to page 2.
2. Merge Landed Cost into Where to Buy, and Thali Meter into Cost of Shocks? (Recommended.)
3. Keep Wider Impact as an appendix, or cut it (B21)?
4. Which of V5, V6 and V8 to build if time allows only one.

---

## 11. Done since 11 Dec

| Date | Area | Change |
|---|---|---|
| 12 Dec | Framing | E1, E3, E4, E5, P10 done; E2 partly (see section 3). |
| 12 Dec | Year range, all 7 pages with one | Replaced the small range slicer with a stacked control: "Select years" caption, start and end years in bold at either end, a larger slider below. |
| 12 Dec | KPI colours | Cards on When to Buy, Where to Buy and Wider Impact coloured by meaning (green good, amber caution, red bad, navy neutral). |
| 12 Dec | Where to Buy: freight | Freight now depends on distance from the home state, in steps that cost more the further the source: 0-300 km ×1, 300-700 ×1.5, 700-1,200 ×2.5, 1,200-1,800 ×4, beyond ×6 the base rate (base set by the freight slicer, ₹ per qtl per 100 km). Distances are state-centre straight lines ×1.3 for road. Assam and Karnataka now source locally or from a neighbour; Delhi and West Bengal onion still come from Madhya Pradesh, which is about 25% cheaper. |
| 12 Dec | Where to Buy: home state | The dropdown is gone. Clicking a state on the map sets the home state; a card shows it (West Bengal when nothing is clicked). Best and backup source cards, treemap, header and strip all follow the click. The price-vs-volatility scatter is fixed and does not filter. |
| 12 Dec | Where to Buy: map | Six-band colour legend (15%+ cheaper to 15%+ dearer than national, plus under 1% of arrivals). |
| 12 Dec | Layout | Scroll bars removed; overflowing labels and subtitles shortened; buttons centred. |
| 12 Dec | Packaging | The exported `.pbix` moved to `standalone/`. |
| 12 Dec | Story | C1-C5 from section 12: page order, numbered sidebar, chapter line in every header, "Why this plan" evidence row on Action Plan, `Shock Events` table behind the Cost of Shocks headline and tooltip, report opens on Price Pressure. State Detail removed from the sidebar; Hinglish tags removed from headers. |
| 12 Dec | Risk Trend: cards | All five KPI cards coloured by meaning. Nominal change amber above +10% (budget pressure, mostly inflation); real change red above +10%, green below -10%; most volatile year and peak-to-low ratio red at 4x+, amber at 2.5x+, green below; volatility change red/green beyond ±10%, grey in between. Volatility now shown as % ("34% → 34%") to match the chart axis. |
| 12 Dec | Risk Trend: header | Reads as a sentence: "After inflation, onion costs 5% less than in 2015–17 (nominal +36%); volatility held near 34%." Replaces "volatility moved from 0.34 to 0.34". |
| 13 Dec | Risk Trend: charts | Chosen by the user. **Price:** area chart. After inflation (2015 rupees) as a teal area; what you pay as a grey line; no trend lines. A callout in the clear top-left of the plot, worded per vegetable from CPI over the selected years: "The gap between grey and teal is general inflation, about 5% a year. Onion itself is not getting dearer." (potato: "Potato also rose faster than inflation."). Title states one plain conclusion from the real-price trend (`LINESTX`, ±2% a year): "Onion prices rise only with inflation; the swings are the risk" (potato: "Potato is getting dearer, even after inflation"). Subtitle: "In a typical year the price moves ₹541/qtl, about 6x its yearly rise. 2025 is Jan–Oct." Legend: "What you pay (₹/qtl)", "After inflation (2015 ₹)". **Volatility:** three lines kept, with a red shaded zone above 50% labelled "High volatility (50%+)". Subtitle: "Red zone = swings of 50%+: tomato 3 times (2017, 2021, 2023), onion once (2019), potato never. Avg 33%." **Shock weeks:** ribbon kept, labels 10pt bold, white on onion and tomato, navy on potato. **All three:** hovering a year shows shock weeks and the news event from `Shock Events` ("None recorded" otherwise). Shock-weeks subtitle: "Avg 30 a year. 2020 and 2024 hold 49% of all 300. Potato led (131) despite the steadiest prices." Fix: reference lines need lowercase `'front'`/`'back'` for position; the capitalised values hid the line but not its label (also fixed on the Where to Buy scatter). The old shock-weeks subtitle wrongly said the norm starts in 2018 (it starts in 2016). |
| 13 Dec | July 2023 Case | Chosen by the user. KPI cards by meaning: AMBER date amber; 4.6x, -62% and ₹0.71 cr red; ₹108/kg and 9 weeks navy. Price chart: price now navy, plus dashed AMBER (norm +20%) and RED (norm +50%) lines that follow the norm; subtitle "AMBER 26 Jun (+30%), RED a week later. Peak ₹10,785 on 7 Aug, 4.6x normal. Normal again by 11 Sep; about half of normal in October." Arrivals columns coloured (teal above norm, amber to -20%, red below); subtitle "Supply shrank for 7 straight weeks before AMBER, bottomed at -62% in the peak week, and was back above normal from 4 Sep." Step buttons: Back and Next both 120×35, 15 px above the panel bottom and 16 px in from each side. |
| 13 Dec | July 2023 Case: wording | All text rewritten in plain language: header ("Wholesale tomato hit ₹108/kg in 2023, and the AMBER warning came only one week before the RED shock."), data line now says the page is a fixed case not affected by filters, KPI and legend labels ("normal" and "supply" instead of "norm" and "arrivals"), chart titles and subtitles, all five step panels, and the Observation / Insight / Recommendation strip. Step 5 now shows ₹0.71 cr to match the KPI card. |
| 13 Dec | When to Buy | Heatmap fits without a scroll bar (12pt text, 5 px row padding; visual size unchanged). Wording: header "Onion usually costs 55% less in May than in Nov."; observation "Onion is cheapest in May, 35% below its yearly average, and dearest in Nov, 45% above. Nov costs 2.2x May."; insight "In 7 of 10 years the cheapest month fell in Mar–Jun. Plan around it, but keep a buffer for the odd year."; chart titles "Each month's price vs that year's average" and "A typical year, month by month"; KPI labels "Dear season · years it held", "Cheap season · years it held", "Dearest month vs cheapest". Recommendation and "Cheapest month" kept as they were. |
| 13 Dec | Price Pressure: wording | Header "In Oct 2025, onion traded 39% below its usual price for the month. Alert: GREEN, no action needed."; chart subtitle "Peak ₹6,106 (Dec 2019), low ₹961 (Mar 2019), average ₹2,098/qtl. Shaded = shock months. Normal starts 2018 (needs 3 years of history)."; histogram subtitle "37% of months were 20% or more above normal (AMBER or worse)"; observation "Onion spent 623 days in shock (50%+ above normal) in 2015–2025, costing 150 kitchens an extra ₹3.3 cr."; recommendation starts with what the alert means ("Prices are normal: …"). Insight fixed: it said shocks "recur every year" while its key figure said 7/8; now "Shocks hit in 7 of 8 years. …" from the same count. Labels: "vs normal for the month", "Days in shock", "Extra cost from shocks", "Normal for the month", "RED: 50% above normal", "years with a shock", "alert now". Chart title and "How often prices run hot" kept. |
| 13 Dec | Cost of Shocks: wording | Header now reads "Worst year: 2024, when shocks cost 150 kitchens an extra ₹2.2 cr, 28% of their vegetable spend" (no more "TOP spend"). KPI labels spelled out ("Extra cost from shocks", "Share of vegetable spend", "Per kitchen, per day", "Typical shock length", "Times the price clause would trigger"). Storage cards, slicer headers and simulator heading say what the storage test does in plain words. Decomposition tree retitled "Where the extra cost came from"; storage chart "Did storing pay off? Year by year", with a subtitle that says below zero means storing lost money. Observation, Insight and Recommendation rewritten ("Buying onion in Apr and storing it until Oct was cheaper than buying in Oct in 7 of 11 years"; "Build ₹123 per kitchen a day into client prices to cover shocks"). |
| 13 Dec | Early Warning: wording | Header now reads "When onion prices rose 20% above normal (AMBER), a shock (50%+) followed within 8 weeks in 6 of 8 cases, usually 3 weeks later." First card shows "6 of 8" instead of the cut-off "75% (6 of..." so the sample size stays visible (part of E2). KPI labels spelled out ("AMBER alerts that became shocks", "Normal weeks followed by a shock", "Higher shock odds after AMBER", "Typical weeks, AMBER to shock", "Supply-price link (correlation)"). "Norm", "arrivals" and "trigger" replaced by "normal", "supply" and "alert" in the chart, legend, alert list and buttons. Recommendation now gives the time to act per vegetable (3 weeks onion, 1 week tomato) and drops stored stock for tomato. |
| 13 Dec | Action Plan: wording | Page subtitle, chart and table titles in plain words ("Prices vs normal for the month", "What to do in Oct 2025", "Buying calendar: what to do each month"). Calendar subtitle now says what each action means and why. Rule cards rewritten ("add ₹123 per kitchen a day to client prices to cover shocks", "fix the price on 30–40% of potato and tomato; buy the rest at market price", "act at AMBER, don't wait for RED. 20 of 41 AMBER alerts led to a shock within 8 weeks"). Strip: Observation says all three were cheaper than usual and by how much; Recommendation turns the action codes into a sentence ("buy extra onion and potato to store; buy tomato as needed"). Action codes (BUY + STORE, BUY SPOT etc.) kept as they are. |
| 13 Dec | State Detail: insights and wording | Price chart title now states the takeaway for the chosen state ("Rajasthan onion was cheaper than the national price in 128 of 129 months"; flips to "cost more" for consuming states such as Kerala). Subtitle counts the months above the normal range and names the highest one, which is also marked and labelled on the chart. Supply chart bars coloured by price season (green = cheap month, grey = normal, red = dear, same thresholds as the buying calendar) and titled with the takeaway ("Rajasthan sends the most onion in Nov, a dear month"). Broken "---" bar labels removed. KPI labels say "supply" instead of "arrivals" and "price swings" instead of volatility. |
| 13 Dec | Labels and strip fit | KPI labels lengthened in the wording pass were cut off; shortened to fit their cards ("Shock extra cost", "% of veg spend", "Per kitchen-day", "Price clause triggers", "AMBER alerts → shock", "Weeks, AMBER to shock", "peak vs low month" and others). Strip text that scrolled is now 90 characters or less (Price Pressure and Cost of Shocks observations, When to Buy observation and insight, Early Warning recommendation). |
| 13 Dec | Risk Trend strip | Insight key figure showed "0%" under "volatility" (the change in volatility rounded to zero). It now shows the real price change ("-5%", coloured like the KPI card) under "real price change". Observation, Insight and Recommendation reworded in plain language ("After inflation onion costs about the same and swings as before. The risk is spikes."). |
| 13 Dec | E2, E6 | Early Warning normal-week card now shows the count ("60 of 412", i.e. 15%), matching the "6 of 8" AMBER card. Assumptions labelled: kitchen setup button "Kitchen setup: 150 kitchens (assumed)", settings panel "Kitchen settings (illustrative assumptions)", storage heading "spoilage and storage cost are assumed", Where to Buy slicer "Assumed freight, ₹/qtl/100 km". |
| 13 Dec | Shock event sources | `Shock Events` has a new `Source` column. The 2020 onion row is now cited: PIB press release of 23 Oct 2020 (heavy rain in onion districts of Maharashtra, Karnataka, Andhra Pradesh and Madhya Pradesh; buffer release) and USDA FAS (export ban of 14 Sep 2020). |
| 13 Dec | Annex B: Sourcing Method | New static page after Wider Impact, linked from a "How sources are ranked" button on Where to Buy (and back). One fixed worked example: onion, West Bengal kitchens, 2015–2025, all seasons, freight ₹30/qtl per 100 km; Where to Buy stays the interactive version. Shows the five ranking steps; a ranking table of every state with 1%+ of supply (share, mandi price, distance, freight, landed cost, vs home price) tagging Best, Backup and Home; the freight bands (x1 to 300 km, x1.5 to 700, x2.5 to 1,200, x4 to 1,800, x6 beyond); and a worked example ("Madhya Pradesh is 1,233 km from West Bengal. Freight: 300 km at ₹30 + 400 km at ₹45 + 500 km at ₹75 + 33 km at ₹120 per 100 km = ₹685/qtl …"). The strip gives the break-even freight rate (P3): Madhya Pradesh onion pays off while freight stays under ₹53/qtl per 100 km. New table `Freight Band`. A first, interactive draft with slicers and a freight chart was cut as overkill. |
| 13 Dec | Alert tooltip | The hover card on the Price Pressure and Early Warning charts never appeared: both charts stored the tooltip type as `ReportPage`, which Power BI does not recognise, so it fell back to the default tooltip. Changed to `Canvas` (report page). Tooltip labels reworded ("Price vs normal", "Supply vs normal", "Normal price, ₹/qtl") and the price card switched from ₹/kg to ₹/qtl so both prices use the chart's unit. A month card ("Nov 2019") sits next to the alert level. |
| 13 Dec | Price Pressure: hot-months chart | The column histogram became a donut (a new visual type for the report). Title states the finding ("Onion was in shock in 22 of 93 months"); slices show the share of months in each band, labelled next to each slice with a short band name and share ("AMBER 13%", "Shock 24%"), no legend; the subtitle defines AMBER (20–50% above) and shock (50%+); a centre card gives the share of months that ran hot, 20%+ above normal (onion 37%, potato 43%, tomato 28%), and a note under the ring explains it: "Onion cost 20%+ more than usual for the month in 34 of 93 months (37%): 12 AMBER, 22 shock. That is about 4 months a year." Hover shows the month count. |
| 13 Dec | Risk Trend: shock weeks chart | Team review: the ribbon chart was hard to read (crossing bands, overlapping labels). Tried a waterfall, but it can only colour steps as increase, decrease or total, so it could not single out the bad years. Final: a stacked column (a new visual type) that follows the selected vegetable. Years with 2x+ the yearly average shock weeks are red, the rest grey, with a dashed average line. Rule-based, not hardcoded: onion 2020 (19) and 2024 (25) against an average of 10; potato 2016, 2020 and 2024; tomato 2017. Title names the red years ("Onion: 2020 and 2024 had 2x+ the usual shock weeks"); hover shows the news event. A 100% stacked bar was rejected because it hides the size of each year; a box plot is not a built-in visual. |
| 13 Dec | Early Warning: peak and low | Team review: label only the extremes. The price line now has a red dot and label on its highest month and a green one on its lowest, like the Price Pressure chart; no other data labels. |
| 14 Dec | Manual tweaks (user, in Desktop) | Cost of Shocks: the "Where the extra cost came from" tree now opens expanded on tomato instead of onion. Action Plan: the Observation, Insight and Recommendation boxes are taller (102 to 112 px) and sit 7 px higher, so their text fits. |
| 14 Dec | Rework: less text (REWORK_PROPOSAL, option A) | Team feedback: the report read like a document. On all 10 story and annex pages the Observation, Insight and Recommendation boxes and their three key figures became one full-width **Takeaway** strip (15pt), driven by a new measure per page (`Txt <Page> Takeaway`) that says what to do and keeps the one number the old boxes carried only in text (for example "Shocks hit in 7 of 8 years", "Storing onion from Apr to Oct paid off in 9 of 11 years"). Text cuts: "headline and strip follow your filters" dropped from the title bars; chart subtitles that retold findings cut to units, period and colour key (Price Pressure, Risk Trend x3, Early Warning, July 2023 x2, Action Plan table, Cost of Shocks tree, When to Buy); donut note and Risk Trend inflation note cut to one line; storage banner "Storage test (onion, potato) · spoilage and storage cost are assumed" (kept on the page, as there is no Data Notes page); middle sentence removed from the five July 2023 step panels; Action Plan rule cards shortened to one phrase each. Charts, slicers, numbers and the sidebar unchanged. The old text and key-figure measures stay in the model, unused. |
| 14 Dec | Fix: shock buffer and "worst year" | Team review. The buffer divided the 2018–25 shock cost (₹7.4 cr) by kitchen-days across 2015–25, although shocks can only be counted from 2018. `Risk Buffer per Plate-Day` now counts days from Jan 2018 to the last price date (30 Oct 2025): ₹123 became ₹173 per kitchen a day on the BUDGET card, the Cost of Shocks takeaway and both infographics. 2024 had the largest shock cost in rupees, but 2020 took the largest share of spend (30% against 28%), so the Cost of Shocks header now says "Costliest year" and the infographic chip reads "30% of veg spend in 2020; 28% in 2024". |

---

## 12. Final story plan (decided 12 Dec)

**Headline:** Price shocks cost a 150-kitchen operator ₹[X] cr over 2015-2025 and show no sign of fading. Three patterns in the history (when to buy, where to buy from, when to act) add up to a procurement plan.

**Verdict on the 11 Dec version.** The pages were strong: dynamic headline sentences, an Observation / Insight / Recommendation strip on every page, about 12 visual types, exploratory framing. The weak points were the order and the ending:
1. The levers came before the stakes and the diagnosis (Cost and Trend sat at 5 and 6).
2. The Action Plan never pointed back to the evidence (professor: "the entire story should weave into the action plan").
3. Shock costs had no real-world causes (professor: "show shocks in cost: Covid, what insights you derive").
4. There was no sense of position in the story, and no cue for what follows the filters.
5. The report opened on Early Warning.

### Page order: 2 moves, no new pages

| # | Page | Chapter | Question | Hands off to |
|---|---|---|---|---|
| 1 | Price Pressure | The problem | Where are prices against normal, how often do they spike? | ...and that costs money |
| 2 | Cost of Shocks (was 5) | The stakes | What did shocks cost, in which years, what caused them? Can storage absorb it? | Storage helps onion and potato, not tomato. Is it getting worse? |
| 3 | Risk Trend (was 6) | The diagnosis | Price level or volatility? | Waiting it out isn't a plan |
| 4 | When to Buy | Lever 1: timing | Which months were reliably cheap or dear? | Timing alone doesn't beat a bad local market |
| 5 | Where to Buy | Lever 2: sourcing | Cheapest state after freight from my kitchens? | Neither lever helps if you react late |
| 6 | Early Warning | Lever 3: signals | What came before past shocks, how often? | Do the levers hold up in a real crisis? |
| 7 | July 2023 Case | Stress test | How would the levers have played out? | Only a pre-agreed response works, so agree it now |
| 8 | Action Plan | The plan | What to do this month, and why each rule holds | |
| A | Wider Impact | Appendix | Farmers and policy | |

State Detail (drill-through) and the alert tooltip stay hidden.

### The five changes

| # | Change | Fixes | Status |
|---|---|---|---|
| C1 | Reorder pages; number them in the sidebar ("1 · Price Pressure" ... "8 · Action Plan", "A · Wider Impact") | 1, 4 | Done 12 Dec |
| C2 | "Why this plan" row on Action Plan: calendar matrix shortened; five buttons (Budget, Contracts, Timing, Sourcing, Signals), each showing the live rule from its chapter and jumping to that page | 2 | Done 12 Dec |
| C3 | Shock events on Cost of Shocks: `Shock Events` table (6 events checked against our spikes), cause named in the worst-year headline, event shown on hover in the decomposition tree. No new visual | 3 | Done 12 Dec |
| C4 | Header line on every page: "Chapter N of 8 · <role>" plus "headline and strip follow your filters" | 4 | Done 12 Dec |
| C5 | Report opens on Price Pressure | 5 | Done 12 Dec |

**Event sources** (for the infographic): onion 2019, Bloomberg Oct 2019 and PIB; potato 2020, Emerald (JADEE-04-2021-0099); tomato 2023, NBC Jul 2023; onion and potato 2024, Business Today Jul 2024. Onion 2020 (rain damage, export ban Sep 2020) still needs a citation.

### Deliberately not doing
- New pages (Shock Stories, Landed Cost, Thali Meter, Explore): their content folds into existing pages.
- Previous / Next buttons on every page: the numbered sidebar does the job.
- LIVE tags, amber outlines, signal pills: one header line covers "highlight dynamic content".
- More visual types (waterfall, small multiples, quadrant matrix): variety is no longer the gap.
- ~~Rewriting chart titles as takeaways~~: reversed 13 Dec. Risk Trend, July 2023 Case and State Detail chart titles and subtitles now state the takeaway, because the team found charts without a message hard to read.

### Still open, outside the story
- E2: sample sizes on two Early Warning cards.
- Data and method write-up goes in the infographic (D6), not a new page.

---

## 13. Status on 13 Dec and what is left

**Status.** The story is finished: 8 chapters plus an appendix, in order, each with a dynamic headline, an Observation / Insight / Recommendation strip and coloured KPI cards. The Action Plan links each rule back to its chapter. On 13 Dec every page, plus State Detail, got a plain-language pass: headers, KPI labels, chart titles and the strip now read as plain business sentences, with "normal", "supply" and "alert" in place of "norm", "arrivals" and "trigger" (section 11). E2, E6 and P3 were closed later on 13 Dec, and Annex B (Sourcing Method) was added. What is left is E8 and the hand-in. On 14 Dec the bottom row of every page became a single Takeaway strip and the remaining text was cut (section 11).

### In the report (in this order)

| # | ID | Page | Item | Effort | How |
|---|---|---|---|---|---|
| 1 | E2 | Early Warning | Sample sizes on the normal-week rate card (`Base Shock Rate %`) and the odds card (`Trigger Odds Multiplier`) | S | **Done 13 Dec.** AMBER card "6 of 8", normal-week card "60 of 412" (onion). The odds card is the ratio of the two. |
| 2 | E6 | Cost of Shocks, Where to Buy, Action Plan | Label the illustrative inputs | S | **Done 13 Dec.** Kitchen setup button, settings panel, storage heading and the freight slicer say "assumed". Slicer headers too narrow for the word are covered by their panel heading. |
| 3 | P3 | Where to Buy | Freight break-even | S | **Done 13 Dec**, on Annex B rather than Where to Buy: key figure and Recommendation give the break-even rate (₹53/qtl per 100 km for Madhya Pradesh onion to West Bengal). |
| 4 | E8 | All | Reconcile headline numbers | S | For ₹[X] cr, 28% of vegetable spend, the trigger hit rates and the 4.6x tomato peak, record measure, filters and period with all slicers at default. The infographic quotes these. |

**In Desktop (user): done 13 Dec.** Decomposition tree on Cost of Shocks expanded (vegetable, season, year) and levels locked. Storage test reset to buy in Apr, use in Oct, the setting the docs quote. Where to Buy Season slicer: single select turned off, "Select all" added and the saved "Monsoon" filter cleared, so the page opens on all seasons (onion from Madhya Pradesh -22%, not -21%). The report opens on Price Pressure.

### Hand-in

| # | ID | Item |
|---|---|---|
| 5 | D6 | Infographic (15 marks): prompt ready in `documents/infographic/ChatGPT_Infographic_Prompt.md`; image and PDF still to make. Content: problem and decision-maker, the 5 decisions, data and cleaning (194 / 1,007 / 130), 3-5 insights with the numbers from step 4, the Action Plan rules, limitations, event sources. Most of it is in README.md. |
| 6 | — | **Done 13 Dec.** 2020 onion cited (PIB 23 Oct 2020; USDA FAS Sep 2020), stored in `Shock Events[Source]`. |
| 7 | D1, D2 | **.pbix done 13 Dec:** `standalone/C_G33_AamdaniAtthanni_PBIX.pbix` (data embedded; opens without the CSVs). Still to do: zip `data/` as `C_G33_AamdaniAtthanni_Data.zip` and add the DataFolder note to the hand-in. |
| 8 | B21 | Keep Wider Impact as the appendix (current state) or cut it. |

### Not doing
New pages, new visual types, Previous / Next buttons, LIVE tags, and the Nice items (P5, P7, P9, V11-V13). See section 12.
