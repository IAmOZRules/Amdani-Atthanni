# Proposal vs report: gap review

Checked: `C_G33_AamdaniAtthanni_Proposal.pdf` against the report as of commit `eb56dc9`.
Nothing in this list has been changed yet.

**Visuals.** Every fix below uses visuals that ship with Power BI. Nothing needs to be installed from AppSource. Two items (Map and Shape map) need a Power BI setting switched on first.

Severity:
- **Must** = the proposal promises it and the report doesn't deliver it.
- **Should** = the report answers the question only partly, or contradicts the proposal.
- **Nice** = polish.

---

## A. Things that cut across the whole report

| # | Sev | Proposal says | Report does | Proposed change | Visual / setup |
|---|---|---|---|---|---|
| A1 | Must | "Each report page will state the observation, the insight and the recommended action separately, in line with the course requirements" (s.8) | Removed in the redesign (the three footer boxes are gone) | Bring them back as three one-liners, at most 15 words each. They would sit in a slim strip at the bottom of each page, with a "Takeaways" button that shows or hides them. The strip is shown by default so graders see it. | Text boxes + 2 bookmarks per page (same pattern as the sidebar) |
| A2 | Must | "One Vegetable slicer and a Year range slicer are synced across all pages" (s.8) | Vegetable: synced on 8 pages. Year: synced only on Home, When, Where, Warn, Trend. No year slicer on Kitna Nuksaan or Sabka Faayda. | Add the synced year slicer to Kitna Nuksaan and Sabka Faayda. Leave July 2023 (fixed to 2023) and Aaj Kya Karein (uses the latest month) without one, and say so in one line on those pages. | Existing slicer, Sync slicers pane |
| A3 | Should | Data source, period and CPI source are named (s.5, References) | No page cites the source | Add one small line at the bottom of the sidebar: "Agmarknet (DMI) via CEDA · Jan 2015 to Oct 2025 · CPI: World Bank" | Text box in sidebar |
| A4 | Should | Limitations (s.10): modal price is a proxy; the nominal 3-year norm makes shock counts upper-end; early warning is association, not prediction | None of this is visible | Add a small "i" button on Kitna Nuksaan, Khatre ki Ghanti and Badhta Khatra. Its hover tooltip shows the 1-2 caveats that apply to that page. This keeps the text off the canvas. | Button with tooltip |
| A5 | Should | Headline findings are per vegetable (s.9) | The header lines I wrote are fixed text, mostly about onion. They stay the same when the viewer picks tomato. | Make headers dynamic. Example: one measure per page (e.g. `When Headline` = vegetable & " is cheapest in " & [Cheapest Month] & ", " & swing & " below its dearest month"), shown in a card styled like the header. | Card (or new Card visual) bound to a text measure |
| A6 | Nice | (Course rubric) KPIs should have context | KPI cards show a bare number with no comparison | Move the KPI rows to the new **Card visual**. Give each value a reference label for its comparison, e.g. Price now vs normal, Extra cost vs last year, Volatility vs 2015-17. | New Card visual (built-in, GA since Nov 2025) |

## B. Page by page

### Mehangai Meter (Home)
| # | Sev | Gap | Proposed change | Visual |
|---|---|---|---|---|
| B1 | Nice | The proposal lists the KPIs as price, vs norm, alert, shock days and extra cost. All five are there. But "Status" uses the latest month in the data, while "Shock days" and "Extra cost" follow the year slicer. Mixed periods side by side. | Label the period on each card ("Oct 2025" vs "2015-2025"), or group the status cards and the history cards visually | Card reference labels |

### Kab Khareedein? (Q1, timing)
| # | Sev | Gap | Proposed change | Visual |
|---|---|---|---|---|
| B2 | Must | Q1 asks "in which **season** is it usually costliest". The proposal also says "the plan treats the expensive period as a season rather than a fixed month" (tomato peaked in July only 3 of 10 years). The report shows a single "Costliest month" card, which contradicts this. | Replace it with "Costliest season" (e.g. Jul-Nov) from a measure over `dim_date[season]`. Add "Peak month varied: July in 3 of 10 yrs". | Card |
| B3 | Must | Q1 asks which months are "**reliably** cheapest". Reliability (potato cheapest in Jan-Apr 10/10, onion Mar-Jun 8/10) is never shown as a number. The heatmap only implies it. | Add a "Cheap window hit rate" measure, e.g. "Cheapest in Mar-Jun in 8 of 10 years" | Card |
| B4 | Nice | The heatmap colours are good, but there is no legend for what green and red mean beyond the subtitle | Add a 5-step colour key under the matrix (≤0.75 … ≥1.30) | Text box |

### Kahan Se? (Q2, sourcing)
| # | Sev | Gap | Proposed change | Visual |
|---|---|---|---|---|
| B5 | Must | The proposal lists a **State map**. The report has none. | Add a map of states coloured by price vs national average, with drill-through to State Detail. Two options: **Filled map** with `dim_state[map_location]`, or **Shape map** with an India-states TopoJSON (more reliable for Indian state names). | Filled map: turn on "Use Map and Filled Map visuals" (Options > Security). Shape map: preview feature, turn on in Options > Preview features, then load an India states TopoJSON file. |
| B6 | Must | Q2 asks which states "can serve as **backup sources**". Decision 2 also says "which to hold as backup sources". The report shows only "Best source". | Add a rank column to the landed-cost table and a "Backup source" card (second-best landed price). Optionally a "Best in each season" matrix: season x vegetable, value = best state. | Card + table column; Matrix |
| B7 | Should | The proposal calls it a "price-volatility **quadrant** chart". The scatter has no quadrant lines. | Add an average line on X (price) and on Y (CV). Label the bottom-left quadrant "Cheap & stable". | Scatter, Analytics pane |
| B8 | Nice | `dim_state[region]` is a key variable (s.6) but isn't used anywhere | Region → state drill-down on the bar chart, or a region legend on the scatter. Otherwise drop it from s.6. | Existing visuals |

### Khatre ki Ghanti (Q3, early warning)
| # | Sev | Gap | Proposed change | Visual |
|---|---|---|---|---|
| B9 | Must | **The numbers disagree with the proposal.** Proposal: base rate "about 30% of all weeks"; report measure: chance from a *normal* week (old text said 15%). Proposal: tomato trigger is **30%**; model: one 20% trigger for all vegetables (`Amber Line = 0.2`, `is_trigger_week` in the data). Proposal: lead time "**one to three** weeks"; my header says "1-4 weeks". | Pick one definition for each and make the model and the proposal agree. Either add a per-vegetable trigger (tomato 30%) or change the proposal text. Then fix the header. | Model + data prep |
| B10 | Should | Limitations say samples are small (8 onion, 14 tomato episodes). The hit-rate card shows "75%" with no sample size. | Reference label on the hit-rate card: "6 of 8 episodes", using `Trigger Hits` and `Trigger Weeks` | New Card visual |
| B11 | Should | The proposal says arrivals for Jun-Jul 2024 and part of Dec 2023 are "flagged and excluded". The arrivals bars don't show this to the viewer. | Check that `Arrivals vs Norm %` is blank for those months. If it is, add a short note to the tooltip page ("Arrivals data missing"), or a grey band. | Tooltip page |

### Kitna Nuksaan? (Q4, financial risk)
| # | Sev | Gap | Proposed change | Visual |
|---|---|---|---|---|
| B12 | Must | Q4 asks "how often… **how long do they last**". Frequency is shown (shock weeks per year); duration isn't shown anywhere. | Add "Typical shock length" (median run of consecutive `in_shock` weeks) and "Longest shock". Easiest done in data prep as an `episode_id` column on `fact_weekly_signal`, then simple measures. | Card x2 |
| B13 | Should | Decision 4 mentions the "**price-escalation clause**". The page gives a risk buffer but no clause trigger. | Add a small card: "Escalation trigger: RED (+50% for 2+ weeks)", or whatever rule the group agrees on | Card |
| B14 | Nice | The extra-spend chart ignores the vegetable picker while the rest of the page follows it | Keep that behaviour, but say "All 3 vegetables" in the title (the subtitle says it now). Or stack by vegetable and highlight the selected one. | Existing |

### Badhta Khatra? (Q5, is the risk rising)
| # | Sev | Gap | Proposed change | Visual |
|---|---|---|---|---|
| B15 | Must | The proposal's Q5 conclusion: "The risk that keeps growing is **volatility**, not the price level" (CV 2022-24 vs 2015-17: tomato 0.40→0.52, potato 0.15→0.23, onion flat). The page has no volatility-change number, and my header only talks about price level. | Add a "Volatility, 2022-24 vs 2015-17" card. Rewrite the header to "Prices after inflation are mostly flat. Swings are getting bigger." | Card |
| B16 | Must | Q5 asks "**for which vegetable**". The page shows one vegetable at a time, so the comparison isn't visible. | Add a small-multiples line chart (CV by year, one panel per vegetable) that ignores the vegetable slicer (Edit interactions). Or a 3-row table: nominal change, real change, CV change. | Line chart with Small multiples (built-in) |

### July 2023 ki Kahaani (case study)
| # | Sev | Gap | Proposed change | Visual |
|---|---|---|---|---|
| B17 | Must | The proposal promises a "**five-step bookmark story with Previous/Next buttons**, replaying the tomato crisis from the first amber signal to the peak". The report is a static page. | Five bookmarks: (1) early June, normal; (2) 26 Jun, AMBER; (3) 3 Jul, RED; (4) 7 Aug, peak; (5) cost and what the playbook would have done. Each step highlights the week on the chart and swaps a one-line caption. Previous/Next buttons and a step counter "2 / 5". The timeline panel becomes the step caption. | Bookmarks + bookmark navigator or arrow buttons |

### State Detail (drill-through)
| # | Sev | Gap | Proposed change | Visual |
|---|---|---|---|---|
| B18 | Must | The proposal promises "its **daily** price vs national price, **arrivals** and seasonal index". The report shows monthly price and the seasonal index; there is no arrivals chart. | Switch the line chart to a date axis (daily or weekly), with year → month → day drill-down. Add an arrivals column chart (`State Arrivals (t)`) under it. | Existing line + column chart |
| B19 | Should | Proposal s.6: min/max price is used for "price **spread**". `min_price` and `max_price` are loaded but unused. | Show the min-max band on the State Detail price line (Analytics > Error bars, built-in), or drop "spread" from s.6 | Line chart error bars |

### Pages not in the proposal
| # | Sev | Page | Recommendation |
|---|---|---|---|
| B20 | Should | **Aaj Kya Karein?** (decision desk) | Keep: it directly delivers Decisions 1-3 for the Head of Procurement. Add it to the proposal's page table. |
| B21 | Should | **Sabka Faayda** (farmers and policymakers) | Outside the stated decision-maker (s.3). Either move it to the end as an "Also useful for" page and mention it in the proposal, or cut it. As it stands, it dilutes the procurement story. |

---

## C. Suggested order of work

1. **A1, B17.** Course and proposal deliverables with the most visible gaps.
2. **B9, B15, B16, B2.** Places where the report contradicts or under-delivers the proposal's own findings.
3. **B5, B6, B12, B18.** Missing visuals and measures for Q2, Q4 and the drill-through.
4. **A2-A6, B3, B7, B10, B11, B13, B19.** Context, caveats and polish.
5. **B8, B14, B20, B21.** Scope decisions to settle as a group.
