# Aamdani Atthanni (C_G33): data preparation, CPI source, key measures and dimensions

Written 14 Dec 2026 for the infographic. The facts here come from the project files, the cleaned and raw CSVs, and the final Power BI project in the team's GitHub repo (`IAmOZRules/Amdani-Atthanni`, checked at commit `93c6406`, 13 Dec 2026 7:13 PM IST, "Two-page infographic: prompts, build script and PDF"; that commit changed only the infographic files, so the data and model are the same as in `44c83af`). Every count in sections 2 and 3 was checked again on 14 Dec by comparing `raw_state_daily.csv` with the cleaned files. Items marked **⚠ Not documented** or **⚠ Check** are the gaps in the record.

**Corrected 14 Dec** after a second check against the CSVs and the model in the repo:
- The record count is **282,579**, not 282,578. 11,845 + 270,734 = 282,579; the old total was an addition error.
- The min/max swap (171 rows) is **not** in the submitted data, so it no longer appears as done in sections 1 and 3.
- The 346 blanked arrival values **are** in the submitted data. Section 8 said otherwise.
- The raw extract and the 194 / 1,007 / 130 / 346 counts can't be re-checked from the repo, because the raw file and the cleaning script aren't in it. They are kept as recorded.

---

## 1. One-paragraph version for the infographic

> **Data:** 282,579 daily mandi records for tomato, onion and potato (1 Jan 2015 to 30 Oct 2025, All-India plus 31 states/UTs). Source: Agmarknet (Directorate of Marketing & Inspection, Ministry of Agriculture & Farmers Welfare), accessed through CEDA, Ashoka University, and cross-checked against agmarknet.gov.in (correlation 0.91 tomato, 0.82 onion, 0.94 potato). Inflation: World Bank consumer price index for India (2010 = 100, indicator FP.CPI.TOTL).
> **Cleaning (in Python, before Power BI):** 194 price outliers removed (more than 3× or less than ⅓ of the 15-day rolling median). 1,007 modal prices clipped into the min–max range. 130 arrival outliers removed (more than 10× the 15-day median). 346 broken arrival values blanked for Jun–Jul 2024 and 1–14 Dec 2023, and those months flagged. Missing values were left blank, never filled in. No rows were dropped.
> **Model:** a star schema with 3 fact tables (national daily, state daily, weekly signal) and 4 dimensions (date, vegetable, state, CPI). The rules: the seasonal norm is the same month over the previous 3 years (the weekly early-warning signal uses the same week, up to 3 past years); AMBER is 20% above the norm; RED (a shock) is 50% above the norm.

---

## 2. Sources

### 2.1 Agmarknet mandi prices and arrivals (main dataset)

| Item | Detail |
|---|---|
| Publisher | Agmarknet, Directorate of Marketing and Inspection (DMI), Ministry of Agriculture and Farmers Welfare, Government of India |
| Accessed through | Centre for Economic Data and Analysis (CEDA), Ashoka University: https://agmarknet.ceda.ashoka.edu.in/ |
| Commodities | Onion (id 23), Potato (24), Tomato (78) |
| Period | 1 Jan 2015 to 30 Oct 2025, daily (3,953 days) |
| Geography | All-India aggregate plus 31 states/UTs with data (30 for tomato) |
| Fields | min, max and modal price (₹/quintal), arrivals (tonnes/day) |
| Why it ends on 30 Oct 2025 | CEDA's daily series for these vegetables stops there. The official portal can't fill the gap: open data is monthly averages only, daily reports sit behind a CAPTCHA with at most one year per query, and combined daily price and arrival reports start only on 7 Nov 2025. |

**Cross-check against the official portal (agmarknet.gov.in, Agmarknet 2.0, pulled 27 Nov 2026).** State-wise monthly prices from Jan 2021 were compared with CEDA, state by month:

| Vegetable | State-month pairs | Correlation | Median official ÷ CEDA | Within ±10% |
|---|---|---|---|---|
| Tomato | 1,362 | 0.91 | 0.94 | 57% |
| Onion | 858 | 0.82 | 0.97 | 70% |
| Potato | 474 | 0.94 | 0.96 | 75% |

The official monthly figure runs 3–6% below the CEDA average of daily modal prices, which points to a different averaging method (probably weighted by arrivals). Arrivals matched almost to the tonne. The cross-check also exposed the CEDA arrivals gap in Jun–Jul 2024 and Dec 2023 (see step 6 below). The pull was a sample: tomato is complete for Jan 2021 to Oct 2025, onion stops at Jan 2024, and potato has 18 months, because the site began refusing requests. Files: `data/agmarknet_gov/`.

### 2.2 CPI (inflation)

| Item | Detail |
|---|---|
| Publisher | World Bank, World Development Indicators |
| Indicator | Consumer price index (2010 = 100), code **FP.CPI.TOTL**, India |
| Original source (per World Bank metadata) | International Monetary Fund, International Financial Statistics |
| Page | https://data.worldbank.org/indicator/FP.CPI.TOTL?locations=IN |
| Metadata | https://databank.worldbank.org/metadataglossary/world-development-indicators/series/FP.CPI.TOTL |
| Frequency | Annual. All items, national (not food-only, not by state) |
| Years used | 2015–2025. 2025 was the World Bank's latest value when pulled. |
| Retrieved | 30 Nov 2026, through the World Bank API (api.worldbank.org) |
| Verified | 9 Dec 2026: the year-on-year changes match the World Bank's inflation series FP.CPI.TOTL.ZG exactly (for example 2025 = 2.40%). Re-checked 14 Dec: the yearly changes in `dim_cpi.csv` are 4.95%, 3.33%, 3.94%, 3.73%, 6.62%, 5.13%, 6.70%, 5.65%, 4.95% and 2.40% for 2016–2025. |
| File | `data/dim_cpi.csv` (11 rows) |

**Transformations applied to CPI (in Python):**
- `cpi_2010_100`: the World Bank value as published.
- `cpi_2015_100`: rebased so that 2015 = 100 (`cpi_2010_100 ÷ 146.79 × 100`). This is the column the report uses.
- `deflator_to_2025`: `CPI 2025 ÷ CPI of the year`, which converts a year's rupees into 2025 rupees. It is in the file, but the final report doesn't use it.

| Year | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CPI (2015 = 100) | 100.0 | 104.95 | 108.44 | 112.71 | 116.92 | 124.66 | 131.06 | 139.84 | 147.73 | 155.05 | 158.77 |

⚠ **Check:** the World Bank revises recent values. If the grader re-downloads the series, 2024–2025 may differ slightly.

### 2.3 Other inputs

- **Shock events:** a small table of news and government sources for the biggest shocks: Bloomberg Oct 2019 and PIB 2019 (2019 onion), PIB 23 Oct 2020 and USDA FAS Sep 2020 (2020 onion), Emerald *JADEE* 2021 (2020 Covid, potato), NBC News Jul 2023 (2023 tomato), Business Today Jul 2024 (2024 onion and potato). These are typed into the model (`Shock Events`) as context, not as data.
- **Map:** India state boundaries in TopoJSON (`maps/india_states.json` in the repo). ⚠ **Not documented:** where this file came from.

---

## 3. Data cleaning before Power BI (Python)

The cleaning ran in Python on the raw CEDA extract (`raw_state_daily.csv`; `state_id` 0 = All-India). The raw file was then split into the national and state fact tables. **No rows were dropped:** 11,845 national rows plus 270,734 state rows make 282,579, the number the model loads. (This document first gave 282,578, which was an addition error. The raw file isn't in the repo, so its own count can't be re-checked.)

| # | Step | Rule | Records affected (re-checked 14 Dec) |
|---|---|---|---|
| 1 | Remove price outliers | A daily price more than 3×, or less than ⅓ of, its 15-day rolling median is set to blank. Example: a ₹20,516/qtl potato entry on 28 Sep 2018 against a ₹1,374 median. These are typically data-entry errors. | **194** prices blanked |
| 2 | Fix modal outside the min–max range | Modal price clipped to the reported minimum or maximum | **1,007** modal prices changed |
| 3 | Fix inverted min/max | Where minimum > maximum, the two are swapped. Done on 9 Dec in the project copy, but **not in the submitted data**: the repo's `fact_state_daily.csv` still has the 171 rows (see below). | **171** state rows, not applied |
| 4 | Remove arrival outliers | Daily arrivals more than 10× the 15-day median are set to blank | **130** arrival values blanked |
| 5 | Blank broken arrivals | In CEDA, arrivals for Jun–Jul 2024 are about 1% of normal, then zero, and half are missing for 1–14 Dec 2023, although prices are complete. The official portal shows real arrivals in those months (for example Andhra Pradesh tomato: 39,562 t in Jun 2024). These values were blanked, not filled. | **346** arrival values blanked |
| 6 | Leave missing values blank | No imputation. DAX averages skip blanks, so a gap doesn't count as zero. | 8,236 rows without a price; 10,947 without arrivals after steps 4–5 |
| 7 | Add a per-kg price | `modal_price_per_kg = modal_price ÷ 100` (1 quintal = 100 kg) | All rows |

**Tables built in Python**

| Table | Rows | What was derived |
|---|---|---|
| `fact_national_daily` | 11,845 | All-India rows (state 0) after cleaning |
| `fact_state_daily` | 270,734 | State rows after cleaning. A state figure is the simple average across that state's reporting mandis (CEDA's aggregation). |
| `fact_weekly_signal` | 1,695 | National daily data rolled up to weeks (pandas `W-MON` weeks). Weekly price = average of the daily modal prices; arrivals = average per reporting day. `price_norm` = the average for the same week of the year over up to 3 previous years, from Jan 2016; `price_vs_norm` = price ÷ norm − 1; the same for arrivals. Flags: `in_shock` = 1 if the price is at least 50% above the norm; `is_trigger_week` = 1 in the week the price first crosses +20% while not already in shock; `shock_next_8w` = 1 if a +50% week follows within 8 weeks; `weeks_to_shock` = the lead time. |
| `dim_date` | 4,018 | Calendar for 2015–2025: year, month, quarter, week of year, and season (Winter Dec–Feb, Summer Mar–May, Monsoon Jun–Sep, Post-monsoon Oct–Nov). Two flags: `arrivals_reported` and `arrival_month_complete`, which is "No" for Dec 2023, Jun 2024, Jul 2024 and Nov–Dec 2025 (after the data ends), so arrival measures skip those months. |
| `dim_commodity` | 3 | Vegetable, storable (Yes/No), typical storage months (onion 5, potato 8, tomato not storable) |
| `dim_state` | 36 | State/UT name and region (North, North-East, South, East, West, Central) |
| `dim_cpi` | 11 | See 2.2 |

⚠ **Not documented:**
- **The Python cleaning script or notebook is not in the project files or the repo.** Only its outputs and the written description survive. The course rubric awards marks for "quality of data cleaning, transformation", and the 11 Dec review (D4) already flagged this. If anyone in the group still has the notebook, add it to the data zip.
- The proposal and `data/README.md` say "10,601 without arrivals". That figure is from before step 5. After step 5 the total is 10,947.
- How the 15-day rolling median was centred (trailing or centred window) isn't recorded.

### ⚠ The submitted file uses an earlier version of the data

The final report in the GitHub repo loads CSVs that differ from the project's `data/` folder in two ways. The arrival blanking (step 5) is not one of them: it is in the submitted data. National arrivals for Jun–Jul 2024 are blank, and the 10,947 rows without arrivals already include the 346 blanked values.

1. **Inverted min/max (step 3) is not applied in the repo.** The repo's `fact_state_daily.csv` still has 171 rows where min > max. The swap was done on 9 Dec, after the teammate's build. It affects only min/max (the price spread), not modal price, so the headline numbers don't change.
2. **Weekly norm start.** The repo's `fact_weekly_signal.csv` computes the weekly norm from Jan 2016, using 1–2 prior years until 3 exist. The project copy (9 Dec) starts in 2018 with a full 3 years. That changes the early-warning counts:

| | Repo (submitted report) | Project data folder (2018+ norm) |
|---|---|---|
| Onion: AMBER → shock | 6 of 8 (75%) | 5 of 7 (71%) |
| Tomato | 11 of 25 | 8 of 21 (38%) |
| Potato | 3 of 8 | 2 of 7 (29%) |

The infographic should quote the repo numbers (6 of 8 and so on), because those are the numbers the report shows. But it shouldn't then also say "3-year norm, from 2018" for the weekly signal. The daily DAX norm does start in 2018 (see 4.2), so that wording is only right for the daily measures.

---

## 4. Transformations inside Power BI

### 4.1 Power Query (M)

Every table loads from a CSV in a folder set by one text parameter, `DataFolder`. Each query does the same three steps: **CSV → Promoted Headers → Changed Type** (dates as `date`, ids as whole numbers, prices and arrivals as decimals, locale en-US). These are the only extra steps:

| Table | Added in Power Query |
|---|---|
| `dim_date` | `month_start = Date.StartOfMonth([date])`; `ym_key = year×100 + month_no` (a sort key); `year_month = "MMM yyyy"` text, sorted by `ym_key`. `month` is sorted by `month_no`. |
| `dim_commodity` | `hindi_name`: Pyaaz, Aloo, Tamatar |
| `dim_state` | `map_location = state & ", India"` (for the map) |

No rows are filtered, merged or appended in Power Query. ⚠ **Check:** an earlier version of the project (9 Dec) also swapped inverted min/max in Power Query as a safety net. The teammate's final model doesn't have that step, so the 171 inverted rows reach the report unchanged (see the note above section 4).

⚠ The `DataFolder` parameter points to a local folder on the PC that built the report. The .pbix opens with its saved data, but a Refresh on another computer needs this parameter changed first.

### 4.2 Model

- **Star schema.** Facts: `fact_national_daily`, `fact_state_daily`, `fact_weekly_signal`. Dimensions: `dim_date`, `dim_commodity`, `dim_state`.
- **7 relationships**, all one-to-many and single-direction: both daily facts and the weekly fact → `dim_date` (on date / week_start) and → `dim_commodity`; `fact_state_daily` → `dim_state`.
- **`dim_cpi` has no relationship.** Measures read it by year with `LOOKUPVALUE`.
- **Auto date/time is off**, and implicit measures are discouraged. All 352 measures live in one `_Measures` table.

### 4.3 Calculated columns (DAX), on `fact_weekly_signal`

| Column | Logic |
|---|---|
| `shock_start` | 1 in the first week of a run of consecutive shock weeks (`in_shock` = 1 this week, not last week) |
| `shock_length_wks` | On the first week of a shock, how many consecutive weeks it lasted |
| `escalation_trigger` | 1 in the week a RED run reaches 2 consecutive weeks (used for the contract escalation clause) |

### 4.4 Calculated and what-if tables (DAX)

| Table | Purpose |
|---|---|
| `Outlets` (10–500, default 150) | Number of kitchens |
| `Tomato kg per outlet-day` (5–50, default 15), `Onion-Potato kg per outlet-day` (5–50, default 20) | Daily volume per kitchen |
| `Storage loss %` (0–50), `Storage cost per qtl-month` (₹0–150) | Storage simulator inputs |
| `Freight per qtl` (₹0–100, default ₹30 per 100 km) | Freight base rate |
| `Buy Month`, `Use Month` | Storage simulator months |
| `Source State` | State list for the landed-cost ranking (all states except All-India) |
| `State Route` | Distance between every pair of states: the straight-line (haversine) distance between state centres × 1.3 to approximate road distance |
| `Freight Band` | Freight multiplier by distance: 1× to 300 km, 1.5× to 700, 2.5× to 1,200, 4× to 1,800, 6× beyond |
| `Price Band` | Bands of price vs norm: 20%+ below, 0–20% below, 0–20% above, AMBER (20–50%), Shock (50%+) |
| `Shock Events` | The six real-world events with sources (see 2.3) |

The kitchen count, volumes, freight, storage costs and distances are **assumptions** that users can adjust in the report. They are not observed data.

---

## 5. Load-bearing dimensions

| Dimension | Column(s) | Why it carries weight |
|---|---|---|
| **Date** | `date`, `year`, `month_no`/`month`, `season`, `year_month` | Every price is compared with the same month in earlier years. Season drives When to Buy. Year drives Risk Trend and the CPI lookup. |
| | `arrival_month_complete` | Keeps the blanked arrival months out of arrival norms |
| **Vegetable** | `vegetable`, `commodity_id` | Every page is filtered to one vegetable. Shocks differ by vegetable. Tomato uses 15 kg/day; onion and potato use 20. |
| | `storable`, `typical_storage_months` | Storage only applies to onion and potato |
| **State** | `state`, `region` | Where to Buy, landed cost, the map and the State Detail drill-through (Agmarknet only) |
| **Week** (in `fact_weekly_signal`) | `week_start`, `week_of_year` | The grain of the early-warning test |
| **CPI year** | `dim_cpi[year]` | Links CPI to prices by calendar year |

## 6. Load-bearing measures

### 6.1 Agmarknet (price and arrivals)

| Measure | Definition | Used for |
|---|---|---|
| **Avg Price (₹/qtl)** / (₹/kg) | Average of the daily modal price (All-India) | The base of nearly every other measure |
| **Seasonal Norm Price** | Average price for the same calendar month over the previous 3 years. Blank before 2018. | "Normal" price |
| **Price vs Norm %** | Price ÷ norm − 1 | Alert level, shocks |
| **Alert Level** | GREEN below +20%, **AMBER** at +20% or more, **RED (shock)** at +50% or more | Price Pressure, Action Plan |
| **Shock Days** | Days with price ≥ 1.5 × norm | Q4 frequency |
| **Seasonal Index** / Avg Seasonal Index | Month price ÷ that year's average (1.00 = average) | When to Buy (for example, onion 0.65 in May to 1.45 in Nov) |
| Cheapest / Costliest Month, Peak-to-Trough Swing | From the seasonal index | When to Buy headline |
| **Arrivals per Day (t)**, Arrivals vs Norm % | Average daily arrivals; blank in the gap months | Early Warning, July 2023 |
| **State Avg Price**, **State Volatility (CV)**, Arrival Share % | Per state | Where to Buy |
| **Landed Price incl. Freight** (`Src Landed Price`) | Source-state price + band-based freight from the home state | Where to Buy, Best and Backup Source |
| Saving per Tonne vs Home (₹) | (Home price − landed price) × 10 | Where to Buy |
| **Trigger Weeks / Trigger Hits / Trigger Hit Rate %** | AMBER crossings; how many reached +50% within 8 weeks | Early Warning (onion 6 of 8 in the report) |
| **Base Shock Rate %**, Trigger Odds Multiplier | Chance of a shock within 8 weeks from any normal week, and how much an AMBER crossing raises it | Early Warning |
| Median Warning Weeks | Median lead time from AMBER to RED | Early Warning |
| Shock Weeks, Shock Episodes, Median / Longest Shock (wks) | From the weekly flags | Cost of Shocks, Risk Trend |
| Arrival-Price Correlation | Same-week correlation of arrivals vs norm with price vs norm (about −0.4) | Supply dips arrive in the same week as the spike, so they give no early warning |
| **Extra Cost in Shock Days (₹)** / Extra Cost (₹ cr) | Sum over shock days of (price − norm) × daily kg × kitchens | Cost of Shocks (₹2.2 cr in 2024) |
| Spend at Mandi Price, Shock Cost % of Spend | Total spend on tomato, onion and potato; shock cost as a share of it | 28% in 2024 |
| Risk Buffer per Plate-Day (₹) | Shock cost ÷ (kitchens × days from Jan 2018 to the last price date). Shocks can only be counted from 2018, so earlier days are left out. ⚠ It is per kitchen-day, despite the name. | ₹173, Action Plan budget rule |
| Storage Gain %, Years Storage Paid Off, Storage Win Rate | Buy-month price + storage cost and loss vs use-month price, year by year | Storage simulator |
| **Price Volatility (CV)**, Volatility 2015-17 vs 2022-24, Max/Min Price Ratio | Standard deviation ÷ mean of daily prices | Risk Trend |
| Action Call / Action This Month | Buy, hold, stock up or substitute, from alert level and season | Action Plan |

### 6.2 CPI

| Measure | Definition | Result |
|---|---|---|
| **Real Avg Price (2015 ₹/qtl)** | For each year, average price × 100 ÷ `cpi_2015_100`, then averaged across years | Prices in 2015 rupees |
| **Nominal Change 2022-24 vs 2015-17 %** | Average price 2022–24 ÷ 2015–17 − 1 | Onion +36%, tomato +43%, potato +89% |
| **Real Change 2022-24 vs 2015-17 %** | The same, on real prices | **Onion −5%, tomato +1%, potato +33%** |
| Txt Trend Gap Note | Yearly CPI growth over the selected years (about 5% a year) | Risk Trend chart note |

**What CPI shows:** most of the rise in onion and tomato prices is general inflation. Only potato became dearer in real terms. The budget problem is the swings, with the worst years in 2019, 2023 and 2024. (The nominal and real figures are from the 30 Nov analysis and match the report as reviewed on 9 Dec.)

### 6.3 Fixed thresholds and assumptions behind the measures

| Setting | Value |
|---|---|
| Seasonal norm | Same month, previous 3 years (daily DAX). Weekly signal: see the version note in section 3. |
| AMBER / RED | +20% / +50% over the norm |
| Look-ahead window | 8 weeks |
| Default operator | 150 kitchens; 15 kg tomato, 20 kg each of onion and potato per kitchen per day |
| Freight | ₹30/qtl per 100 km base rate, stepped by distance band |
| Price proxy | Modal mandi (wholesale) price stands in for the caterer's purchase price |

---

## 7. Limitations to state on the infographic

- Mandi modal price is a proxy for the caterer's actual buying price. APMC markets only.
- State figures are simple averages across reporting mandis.
- CPI is all-items, national and annual, so it deflates by general inflation, not by food prices or by state.
- Arrival data is missing for Jun–Jul 2024 and part of Dec 2023. Those months are left blank, not counted as zero.
- The early-warning results are associations on small samples (8 onion, 25 tomato and 8 potato triggers in the submitted report), not forecasts.
- Kitchen count, volumes, freight, storage costs and distances are adjustable assumptions.

---

## 8. Check against the infographics (re-checked 14 Dec)

Both infographics are built from scripts in `documents/infographic/scripts/`: the one-page hand-in (`build_infographic.py`) and the two-page version (`build_infographic_2page.py`). Both now carry a "How the numbers were built" card. Checked against this document:

| Infographic says | This document | Verdict |
|---|---|---|
| 282,579 daily mandi records | 11,845 + 270,734 = 282,579 | Matches (both used to say 282,578) |
| 1,331 rows fixed: 194 price and 130 arrival outliers blanked, 1,007 modal prices corrected | 194 + 1,007 + 130 changes touch 1,331 distinct rows | Matches |
| 346 broken arrivals blanked and flagged | Step 5; in the submitted data | Matches |
| Min/max swap | Not in the submitted data | Correctly left out |
| Normal = same month, previous 3 years; AMBER +20%, RED +50% | Daily DAX norm, from 2018 | Matches |
| Weekly normal = same week, up to 3 past years | Repo weekly signal, from 2016 | Matches |
| World Bank CPI, FP.CPI.TOTL, rebased 2015 = 100 | Section 2.2 | Matches |
| Matches agmarknet.gov.in (r 0.82–0.94) | Section 2.1 | Matches |
| Onion 6 of 8, tomato 11 of 25, potato 3 of 8 | Repo weekly signal | Matches the submitted report |
| Arrivals missing Jun–Jul 2024 and part of Dec 2023, left blank | Section 3, step 5 | Matches |
| Shock cost ₹7.4 cr in 2018–2025, ₹2.2 cr in 2024 | 2024 figure matches section 6.1. The ₹7.4 cr total is the sum of the report's yearly figures and wasn't re-checked here. | Not re-checked |
