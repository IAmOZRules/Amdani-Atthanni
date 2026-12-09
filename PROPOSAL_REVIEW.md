# Proposal vs report: gap review

Checked: `C_G33_AamdaniAtthanni_Proposal.pdf` against the report as of commit `eb56dc9`.

**Status (8 Dec):**
- **Done:** A1 (observation / insight / recommendation strip), A5 (text follows the vegetable picker), B2 (peak season), B3 (cheap-season reliability), B15 (volatility trend), B16 (three-vegetable comparison), B17 (July 2023 story), D3 (English page names), B6 (backup source), B12 (shock length), B18 (State Detail), B5 (state map).
- **Resolved:** B9 (numbers checked; no change needed).
- **Reworked:** B20 (Aaj Kya Karein? layout).
- **Everything else:** open.

**Visuals.** Every fix below uses visuals that ship with Power BI. Nothing needs to be installed from AppSource. Two items (Map and Shape map) need a Power BI setting switched on first.

Severity:
- **Must** = the proposal promises it and the report doesn't deliver it.
- **Should** = the report answers the question only partly, or contradicts the proposal.
- **Nice** = polish.

---

## A. Things that cut across the whole report

| # | Sev | Proposal says | Report does | Proposed change | Visual / setup |
|---|---|---|---|---|---|
| A1 | **Done** | **Done 8 Dec.** All nine main pages have three cards along the bottom: OBSERVATION, INSIGHT and RECOMMENDATION (the brief's word), one or two lines each. The strip is always visible; a hide button was dropped because Power BI can't regrow the charts into the gap. State Detail and the tooltip page have no strip. The text is still fixed (onion-centred); making it follow the vegetable picker is A5. Original finding: | | | | |
| A1 (original) | Must | "Each report page will state the observation, the insight and the recommended action separately, in line with the course requirements" (s.8) | Removed in the redesign (the three footer boxes are gone) | Bring them back as three one-liners, at most 15 words each. They would sit in a slim strip at the bottom of each page, with a "Takeaways" button that shows or hides them. The strip is shown by default so graders see it. | Text boxes + 2 bookmarks per page (same pattern as the sidebar) |
| A2 | Must | "One Vegetable slicer and a Year range slicer are synced across all pages" (s.8) | Vegetable: synced on 8 pages. Year: synced only on Home, When, Where, Warn, Trend. No year slicer on Kitna Nuksaan or Sabka Faayda. | Add the synced year slicer to Kitna Nuksaan and Sabka Faayda. Leave July 2023 (fixed to 2023) and Aaj Kya Karein (uses the latest month) without one, and say so in one line on those pages. | Existing slicer, Sync slicers pane |
| A3 | Should | Data source, period and CPI source are named (s.5, References) | No page cites the source | Add one small line at the bottom of the sidebar: "Agmarknet (DMI) via CEDA · Jan 2015 to Oct 2025 · CPI: World Bank" | Text box in sidebar |
| A4 | Should | Limitations (s.10): modal price is a proxy; the nominal 3-year norm makes shock counts upper-end; early warning is association, not prediction | None of this is visible | Add a small "i" button on Kitna Nuksaan, Khatre ki Ghanti and Badhta Khatra. Its hover tooltip shows the 1-2 caveats that apply to that page. This keeps the text off the canvas. | Button with tooltip |
| A5 | **Done** | **Done 8 Dec.** New display folder "9 Story text" holds 22 sentence measures, plus helpers `Veg Name`, `Veg Lower`. Each one writes a page's header line or a strip card from the current vegetable, years and what-if settings. They're shown in frameless new Card visuals (`dyn<Page><Slot>`), left-aligned with text wrap and the tile fill turned off. They cover the header line on Home, Kab Khareedein?, Kahan Se?, Khatre ki Ghanti, Kitna Nuksaan?, Badhta Khatra? and Sabka Faayda, plus every strip card whose content depends on the vegetable. Cards that say the same for every vegetable stay fixed. July 2023, Aaj Kya Karein? and State Detail are unchanged. Original finding: | | | | |
| A5 (original) | Should | Headline findings are per vegetable (s.9) | The header lines I wrote are fixed text, mostly about onion. They stay the same when the viewer picks tomato. | Make headers dynamic. Example: one measure per page (e.g. `When Headline` = vegetable & " is cheapest in " & [Cheapest Month] & ", " & swing & " below its dearest month"), shown in a card styled like the header. | Card (or new Card visual) bound to a text measure |
| A6 | Nice | (Course rubric) KPIs should have context | KPI cards show a bare number with no comparison | Move the KPI rows to the new **Card visual**. Give each value a reference label for its comparison, e.g. Price now vs normal, Extra cost vs last year, Volatility vs 2015-17. | New Card visual (built-in, GA since Nov 2025) |

## B. Page by page

### Mehangai Meter (Home)
| # | Sev | Gap | Proposed change | Visual |
|---|---|---|---|---|
| B1 | Nice | The proposal lists the KPIs as price, vs norm, alert, shock days and extra cost. All five are there. But "Status" uses the latest month in the data, while "Shock days" and "Extra cost" follow the year slicer. Mixed periods side by side. | Label the period on each card ("Oct 2025" vs "2015-2025"), or group the status cards and the history cards visually | Card reference labels |

### Kab Khareedein? (Q1, timing)
| # | Sev | Gap | Proposed change | Visual |
|---|---|---|---|---|
| B2 | **Done** | **Done 8 Dec.** New measures: `Dear Season Start`, `Dear Season`, `Dear Season Hits`, `Dear Season Reliability`. The peak season is the 4 consecutive months with the highest average seasonal index. Its hit rate is how many years (10+ months of prices) had their most expensive month inside it: onion Sep-Dec about 5/10, potato Aug-Nov 7/10, tomato Jul-Oct 7/10. Onion's low rate is itself a finding: its peak moves more than its trough. On When to Buy, the "Costliest month" card became "Peak season and hit rate". The recommendation now targets the peak season, e.g. "Build onion stock in Mar–Jun to cover the Sep–Dec peak season". Original finding: | |
| B2 (original) | Must | Q1 asks "in which **season** is it usually costliest". The proposal also says "the plan treats the expensive period as a season rather than a fixed month" (tomato peaked in July only 3 of 10 years). The report shows a single "Costliest month" card, which contradicts this. | Replace it with "Costliest season" (e.g. Jul-Nov) from a measure over `dim_date[season]`. Add "Peak month varied: July in 3 of 10 yrs". | Card |
| B3 | **Done** | **Done 8 Dec.** The cheap season is the 4 consecutive months with the lowest average seasonal index. Reliability is how many full years (all 12 months of prices) had their cheapest month inside it. It reproduces the proposal exactly: onion Mar-Jun 8/10, potato Jan-Apr 10/10; tomato is Jan-Apr 7/10. New measures: `Cheap Season Start`, `Cheap Season`, `Cheap Season Years`, `Cheap Season Hits`, `Cheap Season Reliability`. On Kab Khareedein?, the "Cheapest month index" card (which repeated the chart) became "Cheap season, and how often it held", e.g. "Mar–Jun · 8/10 yrs". It follows the year slider. Original finding: | |
| B3 (original) | Must | Q1 asks which months are "**reliably** cheapest". Reliability (potato cheapest in Jan-Apr 10/10, onion Mar-Jun 8/10) is never shown as a number. The heatmap only implies it. | Add a "Cheap window hit rate" measure, e.g. "Cheapest in Mar-Jun in 8 of 10 years" | Card |
| B4 | Nice | The heatmap colours are good, but there is no legend for what green and red mean beyond the subtitle | Add a 5-step colour key under the matrix (≤0.75 … ≥1.30) | Text box |

### Kahan Se? (Q2, sourcing)
| # | Sev | Gap | Proposed change | Visual |
|---|---|---|---|---|
| B5 | **Done** | **Done 9 Dec.** On Where to Buy, the "State price vs national average" bar chart was replaced by a Shape map (India states TopoJSON, current boundaries incl. Telangana; source file in `maps/india_states.json`, names matched to `dim_state`). States are coloured by `State Map Colour`: five muted steps from 15%+ cheaper to 15%+ dearer than national, near-white for states with under 1% of arrivals, with a colour key on the map. Hover shows price vs national, landed price and arrival share; right-click drills through to State Detail. Map clicks no longer filter the other visuals (interactions set to None). Needs the Shape map preview feature switched on in Desktop (add to D2 hand-in notes). Original finding: | The proposal lists a **State map**. The report has none. | Add a map of states coloured by price vs national average, with drill-through to State Detail. Two options: **Filled map** with `dim_state[map_location]`, or **Shape map** with an India-states TopoJSON (more reliable for Indian state names). | Filled map: turn on "Use Map and Filled Map visuals" (Options > Security). Shape map: preview feature, turn on in Options > Preview features, then load an India states TopoJSON file. |
| B6 | **Done** | **Done 8 Dec.** New measure `Backup Source State`: the state with the second-lowest landed cost among major markets (1%+ of arrivals). It follows the vegetable, home state, freight and season pickers. On Where to Buy, the left column is now Best landed source, Backup source (2nd lowest landed cost) and Saving vs home-state price. The observation and recommendation name both states, e.g. "Source onion primarily from X, with Y qualified as the backup supplier". Original finding: | Q2 asks which states "can serve as **backup sources**". Decision 2 also says "which to hold as backup sources". The report shows only "Best source". | Add a rank column to the landed-cost table and a "Backup source" card (second-best landed price). Optionally a "Best in each season" matrix: season x vegetable, value = best state. | Card + table column; Matrix |
| B7 | Should | The proposal calls it a "price-volatility **quadrant** chart". The scatter has no quadrant lines. | Add an average line on X (price) and on Y (CV). Label the bottom-left quadrant "Cheap & stable". | Scatter, Analytics pane |
| B8 | Nice | `dim_state[region]` is a key variable (s.6) but isn't used anywhere | Region → state drill-down on the bar chart, or a region legend on the scatter. Otherwise drop it from s.6. | Existing visuals |

### Khatre ki Ghanti (Q3, early warning)
| # | Sev | Gap | Proposed change | Visual |
|---|---|---|---|---|
| B9 | Resolved | **Checked against the data, 8 Dec.** The report is internally consistent, so no model change was needed. The group decided the submitted proposal is a guide, not binding, so the report keeps one +20% AMBER trigger for all three vegetables. A strict +30% tomato trigger would miss the July 2023 warning (26 Jun was +29.9%). Report numbers to quote from now on (infographic included): onion 6 of 8 triggers → shock (75%) vs 15% from a normal week; tomato 11 of 25 (44%) vs 22%; potato 3 of 8 (38%) vs 7%. Median warning: onion 3 wks, tomato 1, potato 4 (so "1-4 weeks"). The baseline is normal (non-shock) weeks, not all weeks (the proposal's 30%), because trigger weeks are by definition not in shock. Original finding below. | | |
| B9 (original) | Must | **The numbers disagree with the proposal.** Proposal: base rate "about 30% of all weeks"; report measure: chance from a *normal* week (old text said 15%). Proposal: tomato trigger is **30%**; model: one 20% trigger for all vegetables (`Amber Line = 0.2`, `is_trigger_week` in the data). Proposal: lead time "**one to three** weeks"; my header says "1-4 weeks". | Pick one definition for each and make the model and the proposal agree. Either add a per-vegetable trigger (tomato 30%) or change the proposal text. Then fix the header. | Model + data prep |
| B10 | Should | Limitations say samples are small (8 onion, 14 tomato episodes). The hit-rate card shows "75%" with no sample size. | Reference label on the hit-rate card: "6 of 8 episodes", using `Trigger Hits` and `Trigger Weeks` | New Card visual |
| B11 | Should | The proposal says arrivals for Jun-Jul 2024 and part of Dec 2023 are "flagged and excluded". The arrivals bars don't show this to the viewer. | Check that `Arrivals vs Norm %` is blank for those months. If it is, add a short note to the tooltip page ("Arrivals data missing"), or a grey band. | Tooltip page |

### Kitna Nuksaan? (Q4, financial risk)
| # | Sev | Gap | Proposed change | Visual |
|---|---|---|---|---|
| B12 | **Done** | **Done 8 Dec.** Shock episodes come from two calculated columns on `fact_weekly_signal`: `shock_start` (first week of a run of `in_shock` weeks) and `shock_length_wks` (run length). New measures: `Shock Episodes`, `Median Shock Length (wks)`, `Longest Shock (wks)`, `Shock Length Summary`. On Cost of Shocks, a fourth KPI card, "Shock length, selected vegetable", reads e.g. "4.5 wks · max 33" for onion (potato 17.5 / 55, tomato 6 / 9). The observation adds the typical and longest shock. The page's slicers were also made taller so the dropdowns no longer clip. Original finding: | Q4 asks "how often… **how long do they last**". Frequency is shown (shock weeks per year); duration isn't shown anywhere. | Add "Typical shock length" (median run of consecutive `in_shock` weeks) and "Longest shock". Easiest done in data prep as an `episode_id` column on `fact_weekly_signal`, then simple measures. | Card x2 |
| B13 | Should | Decision 4 mentions the "**price-escalation clause**". The page gives a risk buffer but no clause trigger. | Add a small card: "Escalation trigger: RED (+50% for 2+ weeks)", or whatever rule the group agrees on | Card |
| B14 | Nice | The extra-spend chart ignores the vegetable picker while the rest of the page follows it | Keep that behaviour, but say "All 3 vegetables" in the title (the subtitle says it now). Or stack by vegetable and highlight the selected one. | Existing |

### Badhta Khatra? (Q5, is the risk rising)
| # | Sev | Gap | Proposed change | Visual |
|---|---|---|---|---|
| B15 | **Done** | **Done 8 Dec.** New measures: `Volatility 2015-17`, `Volatility 2022-24`, `Volatility Change`. Each is the average of each year's CV of daily prices, which reproduces the proposal (onion 0.34 → 0.34, potato 0.15 → 0.23, tomato 0.40 → 0.51); one CV over each 3-year span does not. They ignore the year slider. On Risk Trend, the "Volatility (CV), selected years" card became "Volatility, 2015–17 → 2022–24". The header now reports both the real-price change and the volatility change. The insight reads the two together, e.g. "Real prices are broadly flat, but volatility is rising: the risk is price swings, not levels". The recommendation favours contracts when either is rising. Original finding: | |
| B15 (original) | Must | The proposal's Q5 conclusion: "The risk that keeps growing is **volatility**, not the price level" (CV 2022-24 vs 2015-17: tomato 0.40→0.52, potato 0.15→0.23, onion flat). The page has no volatility-change number, and my header only talks about price level. | Add a "Volatility, 2022-24 vs 2015-17" card. Rewrite the header to "Prices after inflation are mostly flat. Swings are getting bigger." | Card |
| B16 | **Done** | **Done 8 Dec.** On Risk Trend, the single-vegetable volatility column chart became "Volatility by year: all three vegetables", a line chart with one line per vegetable. Its interaction with the vegetable picker is set to None (as for the Cost of Shocks extra-spend chart), so it always compares all three. It still follows the year slider. Original finding: | |
| B16 (original) | Must | Q5 asks "**for which vegetable**". The page shows one vegetable at a time, so the comparison isn't visible. | Add a small-multiples line chart (CV by year, one panel per vegetable) that ignores the vegetable slicer (Edit interactions). Or a 3-row table: nominal change, real change, CV change. | Line chart with Small multiples (built-in) |

### July 2023 ki Kahaani (case study)
| # | Sev | Gap | Proposed change | Visual |
|---|---|---|---|---|
| B17 | **Done** | **Done 8 Dec.** The static timeline is replaced by five step panels (`caseStep1-5`): Early June GREEN, 26 Jun AMBER (+30%), 3 Jul RED (+130%), 7 Aug peak (₹10,785/qtl, 4.6x normal), mid-Sep over (₹0.7 cr over 9 weeks). Each shows the status, one big number, what happened and the playbook action. Navigation: Next / Back buttons, step dots, and Start over on step 5. Five display-only bookmarks (`bmCaseStep1-5`, group "July 2023 story"); Data is unticked, so filters are kept. The chart doesn't zoom per step yet; to add that, set a date filter per step in Desktop and **Update** that bookmark. Original finding: | |
| B17 (original) | Must | The proposal promises a "**five-step bookmark story with Previous/Next buttons**, replaying the tomato crisis from the first amber signal to the peak". The report is a static page. | Five bookmarks: (1) early June, normal; (2) 26 Jun, AMBER; (3) 3 Jul, RED; (4) 7 Aug, peak; (5) cost and what the playbook would have done. Each step highlights the week on the chart and swaps a one-line caption. Previous/Next buttons and a step counter "2 / 5". The timeline panel becomes the step caption. | Bookmarks + bookmark navigator or arrow buttons |

### State Detail (drill-through)
| # | Sev | Gap | Proposed change | Visual |
|---|---|---|---|---|
| B18 | **Done** | **Done 8 Dec.** State Detail rebuilt. Price chart: state vs national, monthly on a continuous axis (daily was too dense and bridged non-trading months), with a dashed 12-month rolling average (`State Price 12M Avg`, season-aware) and a shaded normal range between the 1.5 x IQR outlier fences (`State Upper Fence`, `State Lower Fence`); prices outside it are outliers. Arrivals are shown in a new "Supply vs price, by month" combo: columns for the state's share of national arrivals, a line for the seasonal price index, so one glance shows whether the state supplies when prices are low. The volatility card reads "state vs national" (e.g. "51% vs 43%") and turns red or green against the national figure (`State vs National Volatility`, `State Volatility Colour`). Drillthrough keeps all filters, so a season picked on Where to Buy carries over. Original finding: | The proposal promises "its **daily** price vs national price, **arrivals** and seasonal index". The report shows monthly price and the seasonal index; there is no arrivals chart. | Switch the line chart to a date axis (daily or weekly), with year → month → day drill-down. Add an arrivals column chart (`State Arrivals (t)`) under it. | Existing line + column chart |
| B19 | Should | Proposal s.6: min/max price is used for "price **spread**". `min_price` and `max_price` are loaded but unused. | Show the min-max band on the State Detail price line (Analytics > Error bars, built-in), or drop "spread" from s.6 | Line chart error bars |

### Pages not in the proposal
| # | Sev | Page | Recommendation |
|---|---|---|---|
| B20 | Should | **Aaj Kya Karein?** (decision desk) | Keep: it directly delivers Decisions 1-3 for the Head of Procurement. Add it to the proposal's page table. **Reworked 8 Dec** to read in three steps:<br>1. "How each vegetable stands right now": a bar per vegetable, coloured by alert.<br>2. "This month's plan": a 5-column table with no scrolling; the call is coloured like the calendar.<br>3. "The plan for the year": the calendar, smaller, with the legend in its subtitle.<br>The Total row, "Cheapest month" and "Year's swing" columns, and the separate legend bar were removed. New measure: `Action This Month Colour`. |
| B21 | Should | **Sabka Faayda** (farmers and policymakers) | Outside the stated decision-maker (s.3). Either move it to the end as an "Also useful for" page and mention it in the proposal, or cut it. As it stands, it dilutes the procurement story. |

---

## D. Cross-check against the project brief

Source: `Div C-DV_End_Course_Project_PGDM_26-28.pdf`. Final submission (.pbix + data + infographic) is due **14 Dec EOD** on LMS.

### What the brief confirms in sections A-B
| Brief says | Review item | Effect |
|---|---|---|
| "Clearly distinguish observations from insights. Insights should explain the business implication" (s.5). "Clearly distinguish between an observation, an insight and a recommendation" (s.10). | A1 | Confirmed **Must**. **Done**, with the label renamed from ACTION to RECOMMENDATION to match the brief. |
| "The report should answer the business/decision questions identified in the approved proposal" (s.5). Rubric: Business Question Alignment, 5 marks. | B2, B3, B6, B12, B15, B16, B18 | Confirmed: each is a proposal promise the grader can check |
| "Insights should be supported by evidence from the data" (s.10). Rubric: Insights & Decision Support, **7 marks**, the largest PBIX criterion. | B9, A5 | **B9 raised to top priority.** Numbers in the report that contradict the proposal undercut the evidence. |
| "Use only visuals that meaningfully support the analysis… Avoid overcrowding" (s.5). "Every major visual should have a clear analytical purpose" (s.10). | B5, B21 | Add the map (B5) only if it replaces something rather than adding clutter. B21 (Sabka Faayda) is outside the decision-maker's scope, which strengthens the case to cut it. |
| "Use filters, slicers, drill-through and tooltips where they add genuine analytical value". Interactivity rubric: "without unnecessary complexity" (3 marks). | B17, sidebar | B17 stays (the proposal promised it). Keep the sidebar collapse simple; don't add more toggles. |
| "Multiple pages/stories where required" (s.2) | B17 | Supports the bookmark story |

### New items the review missed
| # | Sev | Brief says | Current state | Proposed change |
|---|---|---|---|---|
| D1 | Must | "Submit the Power BI (**.pbix**) file along with the underlying/input dataset". Naming: `<Division_Group#>_<Dataset>_<Artifact>`. | The project is a `.pbip` folder | At the end, File > Save as > `.pbix`, named `C_G33_AamdaniAtthanni_PBIX.pbix`. Zip it with the `data` folder. Keep working in `.pbip` until then (it's what lets us edit and track changes). |
| D2 | Must | The grader must be able to open the file with its data | `DataFolder` points to `C:\Users\shrey\Desktop\...\data\`, which won't exist on the grader's machine | The .pbix keeps the imported data, so it opens and works without a refresh. Add one line to the infographic or submission note: "to refresh, set the DataFolder parameter (Transform data > Edit parameters) to the unzipped data folder". |
| D3 | **Done** | **Done 8 Dec.** Done as part of the language pass. Sidebar and page names are English (Price Pressure, When to Buy, Where to Buy, Early Warning, Cost of Shocks, Risk Trend, July 2023 Case, Action Plan, Wider Impact, State Detail). Each header shows the English name as the title and the Hinglish name as a small tag. All report text was rewritten in one professional voice, with consistent terms and no em dashes. | | |
| D3 (original) | Must | "Use separate pages… with **clear page naming**" (s.5). Rubric: "intuitive navigation". | Page names and headers are Hinglish only. The English halves ("When to buy", "Where to buy from"…) were dropped in the redesign. | Rename pages to "Kab Khareedein? · When to buy" etc. so the sidebar shows both. Or keep the Hinglish name and add the English line in the header. |
| D4 | Should | Data Preparation & Modeling rubric (5 marks): "quality of data cleaning, transformation" | The cleaning (outlier removal, min-max correction, CEDA vs Agmarknet cross-check) happened outside Power BI. The submission only has clean CSVs. | Include the cleaning script or notebook (if the group has it) in the data zip. Summarise the steps in the infographic (s.6 requires "brief description of data preparation"). Optionally add a hidden "Data & method" page listing sources, cleaning steps, row counts and the arrivals gap. |
| D5 | Should | "Avoid overcrowding" (s.5) | Kitna Nuksaan? has the most visuals: 7 slicers, 6 cards, 2 charts, plus the strip | Group the 4 storage-simulator inputs into one row and move the 3 kitchen inputs into the page's Filters pane, or behind a "Settings" button |
| D6 | Must | **Project Infographic** (15 marks): problem, decision-maker, questions, data source and prep, 3-5 insights with evidence, recommendations, limitations, executive summary | Not started; not covered by this review | Separate deliverable (PDF). Content can come from the proposal s.9-10 and the O/I/A strips. Build it after the report numbers are final (after B9). |
| D7 | Nice | Proposal Division/Group row (cover table) | The PDF text extraction shows "Division / Group" with the members' names shifted into the wrong rows; it may only be an extraction artefact | Open the PDF and check the cover table reads correctly. It's already submitted, so this only matters if you re-upload. |

---

## C. Suggested order of work (updated after the brief)

1. ~~A1, B9~~ Done or resolved 8 Dec. Aaj Kya Karein? (B20) was reworked at the same time.
2. ~~A5, B17, B3~~ Done 8 Dec.
3. ~~D3, B15, B16, B2~~ Done 8 Dec.
4. ~~B6, B12, B18~~ Done 8 Dec. ~~B5~~ Done 9 Dec: the map replaced the state bar chart.
5. **A2-A6, B7, B10, B11, B13, B19, D5.** Context, caveats, decluttering.
6. **B8, B14, B20, B21.** Scope decisions to settle as a group.
7. **D1, D2, D4.** Packaging: .pbix, data zip, cleaning evidence.
8. **D6.** Infographic, once the numbers are final.
