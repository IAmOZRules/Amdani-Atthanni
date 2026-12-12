# C_G33 Aamdani Atthanni: Power BI build guide

This folder is a complete **Power BI Project (PBIP)**: the data model (tables, relationships, 112 DAX measures, what-if parameters) and the full report (9 pages, 1 drill-through page, 1 tooltip page, theme) are already written. You open it in Power BI Desktop, refresh, check, and save it as the `.pbix` the brief asks for. That takes about 15 minutes.

Power BI Desktop runs on **Windows only** (or a Windows virtual machine on a Mac).

---

## Part A. Open, refresh and save the .pbix (about 15 minutes)

1. **Copy the folder.** Put the whole `C_G33_PowerBI` folder at `C:\C_G33_PowerBI\` so the data is at `C:\C_G33_PowerBI\data\`.
   (Any other place works too; see step 4.)
2. **Update Power BI Desktop** to the latest version (Microsoft Store or powerbi.microsoft.com).
   If you are on an older version and opening fails, go to *File → Options and settings → Options → Preview features* and tick **Power BI Project (.pbip) save option**, **Store semantic model using TMDL format** and **Store reports using enhanced metadata format (PBIR)**, then restart.
3. **Open** `C_G33_AamdaniAtthanni.pbip` (double-click, or *File → Open report → Browse*).
4. **Point it at the data** (only if you did not use `C:\C_G33_PowerBI\data\`):
   *Home → Transform data → Edit parameters → DataFolder* → paste your folder path **ending with a backslash**, e.g. `D:\Projects\C_G33_PowerBI\data\` → OK → *Apply changes*.
5. **Refresh**: *Home → Refresh*. First load takes 1–2 minutes (fact_state_daily is ~270k rows).
6. **Check the numbers** in Part C below. If they match, the model is right.
7. **Save as .pbix**: *File → Save as* → change "Save as type" to **Power BI file (*.pbix)** → save it in the `standalone` folder as `C_G33_AamdaniAtthanni_PBIX.pbix`.
8. **Submit** (brief section 8): the `.pbix`, the `data` folder (zip it as `C_G33_AamdaniAtthanni_Data.zip`), and `C_G33_AamdaniAtthanni_Infographic.pdf`.

### Five-minute polish after it opens (recommended)
- **Sliders instead of dropdowns** for the what-if inputs (Outlets, kg per day, Freight, Storage loss %, Storage cost): select the slicer → *Format → Slicer settings → Style* → pick the slider/“Single value” style if your version offers it. Dropdowns work fine if not.
- **Sync slicers check**: *View → Sync slicers*. The **Vegetable** and **Years** slicers are in sync groups already; tick any page that's missing.
- **Optional map**: if your Power BI has Azure Maps enabled, add a filled map on *Kahan Se?* with `dim_state[map_location]` (Data category: State or Province) coloured by `State vs National %`. We used bar charts instead because maps are switched off on many college tenants.
- Look at each page once at 100% zoom and nudge any visual that overlaps.

### If something does not open
- **"Can't find the data file"** → step 4 (the DataFolder path must end in `\`).
- **One visual shows an error** → delete it and rebuild it from the page table in Part B (fields and measures are listed). Everything else keeps working.
- **The whole project refuses to open** → use the fallback in Part D (build from scratch with the same model; about 2–3 hours).

---

## Part B. What is in the report

**Model (star schema).** Facts: `fact_national_daily` (11,845 rows), `fact_state_daily` (270,734), `fact_weekly_signal` (1,695 weekly rows with the early-warning flags). Dimensions: `dim_date` (marked as date table), `dim_commodity`, `dim_state`, `dim_cpi`. What-if tables: Outlets, Tomato kg, Onion-Potato kg, Storage loss %, Storage cost, Freight, plus Buy Month, Use Month and Home State. All relationships are one-to-many, single direction. All measures live in `_Measures`, in display folders by question.

| # | Page (tab) | Question it answers | Main visuals | Interactivity |
|---|---|---|---|---|
| 0 | **Mehangai Meter** (home) | Is TOP costing more than normal now, and what has it cost us? | 6 KPI cards (status month, price, vs norm, alert colour, shock days, extra cost); price vs seasonal norm line with a **dynamic title** | Vegetable + Years slicers (synced), page navigator, **report-page tooltip** on the line |
| 1 | **Kab Khareedein?** | Q1 When to buy | Year × month heatmap matrix of seasonal index; typical index by month (green cheap / red dear); cheapest / costliest month and swing cards | Page filter to complete years (≤2024) |
| 2 | **Kahan Se?** | Q2 Where to buy | State vs national bar; price-vs-volatility scatter (bubble = arrival share); landed-cost ranking table | Season slicer, **Home State** picker, **Freight** what-if, **drill-through** to State Detail, measure filter "≥1% of arrivals" |
| 3 | **Khatre ki Ghanti** | Q3 Early warning | Hit-rate / base-rate / odds / warning-weeks / correlation cards; arrivals vs norm (bars) and price vs norm with +20% / +50% trigger lines on one % axis; alert log table | Tooltip page, conditional font colour |
| 4 | **Kitna Nuksaan?** | Q4 Cost of shocks + storage | Extra cost by year stacked by vegetable; storage back-test column chart (green paid off / red lost) | Outlets & kg what-ifs; storage simulator (buy month, use month, loss %, cost); vegetable slicer **does not** filter the cost side (edited interaction) |
| 5 | **Badhta Khatra?** | Q5 Is the risk rising? | Nominal vs CPI-real price line; volatility by year; shock weeks by year | Years slicer |
| 6 | **July 2023 ki Kahaani** | Case study | Weekly price vs norm; arrivals vs norm; timeline | Page filters: Tomato, May–Oct 2023 |
| 7 | **Aaj Kya Karein?** (new) | Decision desk | Status-and-call table per vegetable; 12-month action calendar (BUY + STORE / LOCK CONTRACT / BUY SPOT / USE STOCK / SUBSTITUTE) | Conditional colours driven by measures |
| 8 | **Sabka Faayda** (new) | Who else it helps | Farmers/FPOs: best month to sell, highest-paying state, where mandis pay most. Policymakers: alert hit-rate, warning time, shock weeks per year | Drill-through on states |
| – | State Detail (hidden) | Drill-through | State vs national price, state seasonal index, 4 cards | Back button |
| – | Alert tooltip (hidden) | Hover detail | Alert level, price vs norm, arrivals vs norm, price, norm | Used by Home and Q3 charts |

Every analytical page ends with **Observation · Insight · Action** boxes, as the brief asks.

---

## Part C. Numbers the finished report should show

With default settings (150 kitchens, 15 kg tomato, 20 kg onion and potato per kitchen per day):

| Where | Selection | Expected |
|---|---|---|
| Kitna Nuksaan? chart | 2024 bar | ₹2.22 cr (onion 1.01, potato 0.92, tomato 0.28) |
| Kitna Nuksaan? chart | 2020 bar | ₹2.00 cr |
| Kitna Nuksaan? simulator | Onion, buy May, use Nov, 30%, ₹50 | paid off in 7 of 10 years, average gain about +41% |
| Kab Khareedein? | Onion | cheapest May (0.65), costliest Nov (1.45), swing ≈2.2x |
| Kab Khareedein? | Tomato | cheapest Mar (0.63), costliest Jul (1.54) |
| Khatre ki Ghanti | Onion, all years | hit rate 75%, base 15%, median warning 3 wks |
| Khatre ki Ghanti | Tomato / Potato | 44% vs 22% / 38% vs 7% |
| Badhta Khatra? | Onion / Tomato / Potato | nominal +36% / +43% / +89%; real −5% / +1% / +33% |
| July 2023 | – | first AMBER 26 Jun 2023, peak ₹108/kg, 4.6x norm, 9 shock weeks |
| Home | Onion, all years | status Oct 2025, about 39% **below** norm (GREEN) |

---

## Part D. Fallback: rebuild by hand

Only if the project will not open at all.

1. *Get data → Text/CSV* for each file in `data\` (names as in Part B; also `fact_weekly_signal.csv`).
2. Power Query: set types (dates as Date, prices/arrivals Decimal, ids Whole number). In `dim_date` add `month_start = Date.StartOfMonth([date])`, `ym_key = [year]*100+[month_no]`, `year_month = Date.ToText([date], "MMM yyyy")`. In `dim_state` add `map_location = [state] & ", India"`. In `dim_commodity` add `hindi_name` (Pyaaz / Aloo / Tamatar).
3. Sort `month` by `month_no` and `year_month` by `ym_key`; mark `dim_date` as date table.
4. Relationships as in Part B (date, commodity_id, state_id; `fact_weekly_signal[week_start]` → `dim_date[date]`).
5. What-if parameters: *Modeling → New parameter → Numeric range*: Outlets 10–500 step 10 default 150; Tomato kg per outlet-day 5–50 default 15; Onion-Potato kg per outlet-day 5–50 default 20; Storage loss % 0–50 default 30; Storage cost per qtl-month 0–150 step 5 default 50; Freight per qtl 0–600 step 25 default 250. Then new tables `Buy Month`, `Use Month` (DATATABLE of 12 months) and `Home State = SELECTCOLUMNS(dim_state, "Home State", dim_state[state])`.
6. Paste every measure from `All_DAX_Measures.md` into a `_Measures` table.
7. Build the pages from the table in Part B. Colours: theme file `StaticResources\RegisteredResources\AamdaniAtthanni_theme.json` (*View → Themes → Browse*).

---

## Part E. Viva cheat-sheet

**One-line pitch.** TOP price shocks cost a 150-kitchen contract caterer up to ₹2.2 crore a year (28% of its TOP bill in 2024) because its per-plate fee is fixed. Ten years of government mandi data show the shocks follow a calendar, a map and a signal, so most of that cost is plannable.

**Decision-maker.** Head of Procurement (primary); CFO / client contracts and mess managers (secondary). New: the *Sabka Faayda* page shows the same data helps farmers/FPOs and policymakers.

**Data preparation (5 marks).** 282,578 Agmarknet records (via CEDA, cross-checked with agmarknet.gov.in: r = 0.91 / 0.82 / 0.94). 194 price outliers removed (>3× or <⅓ of 15-day median), 1,007 modal prices clipped into min–max, 130 arrival outliers removed, Jun–Jul 2024 and Dec 2023 arrivals blanked and flagged (not imputed). Star schema with a marked date table, a weekly signal fact for the early-warning back-test, and a CPI table for real prices.

**Why these visuals.** Heatmap matrix = calendar answer in one picture; ordered bar = ranking states; scatter = two criteria at once (cheap and stable); one-axis combo with trigger lines = when the alarm fires; stacked column = cost by year and vegetable; diverging bars in the infographic. No pie charts, no 3-D, no dual axes.

**Observation vs insight vs recommendation (example).** *Observation:* onion is cheapest in May (0.65) and dearest in Nov (1.45). *Insight:* timing alone can halve onion cost and the pattern held in 8 of 10 years. *Recommendation:* build 40–60% of Oct–Nov onion stock in Apr–May.

**Honest findings worth saying out loud.** Arrival dips do **not** predict shocks (they happen in the same week); price deviation does, but with only 1–4 weeks of warning. Storage lost money in 3 of 10 years, so we recommend partial storage. Onion and tomato are flat after inflation; potato is up 33% in real terms.

**Limitations.** Wholesale modal price ≠ the caterer's purchase price; quality grade differs between states; freight and storage costs are assumptions entered by the user; arrival data gaps; past patterns may change with climate or export policy.
