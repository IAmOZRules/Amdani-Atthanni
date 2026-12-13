# Aamdani Atthanni

A Power BI report on onion, potato and tomato price shocks in India from 2015 to 2025, built as an eight-chapter story that ends in a procurement plan.

## The problem

Contract caterers run kitchens for schools, offices and hospitals on fixed per-plate fees, usually agreed for a semester or a year. Onion, potato and tomato (TOP) are on almost every menu, and their mandi prices can double or triple within weeks. The caterer cannot pass the increase on to the client and cannot drop the staples from the menu, so every price shock comes straight out of margin.

**Decision-maker:** the Head of Procurement at a caterer running 150 kitchens. The kitchen count and daily volumes are adjustable assumptions, not company data.

**Decisions the report supports:**

1. **When to buy:** which months have historically been cheapest and dearest for each vegetable.
2. **Where to buy:** which state is the cheapest source after freight from the kitchens' home state.
3. **When to act:** which price signals came before past shocks, and how often they turned into one.
4. **How much is at stake:** what shocks cost, how long they lasted, and whether storage would have paid.
5. **Whether it is getting worse:** whether the problem is the price level or the volatility, after inflation.

## The story

**Headline:** price shocks cost the operator crores and show no sign of fading. Three patterns in ten years of mandi data (when to buy, where to buy from, when to act) add up to a procurement plan.

The pages follow one argument: **problem, stakes, diagnosis, three levers, stress test, plan.** Each page answers one question and leads into the next.

| # | Page | Chapter | Question | Leads into |
|---|---|---|---|---|
| 1 | Price Pressure | The problem | Where are prices against normal, and how often do they spike? | ...and that costs money |
| 2 | Cost of Shocks | The stakes | What did shocks cost, in which years, and why? Can storage absorb it? | Storage helps onion and potato, not tomato. Is it getting worse? |
| 3 | Risk Trend | The diagnosis | Is it a price-level problem or a volatility problem? | Waiting it out is not a plan |
| 4 | When to Buy | Lever 1: timing | Which months were reliably cheap or dear? | Timing alone does not beat an expensive local market |
| 5 | Where to Buy | Lever 2: sourcing | Which state is cheapest after freight? | Neither lever helps if you react too late |
| 6 | Early Warning | Lever 3: signals | What came before past shocks, and how often? | Do the levers hold up in a real crisis? |
| 7 | July 2023 Case | Stress test | How would the levers have played out in the tomato crisis? | Only a response agreed in advance works |
| 8 | Action Plan | The plan | What to do this month, and why each rule holds | |
| A | Wider Impact | Appendix | What the same patterns mean for farmers and policymakers | |
| B | Sourcing Method | Annex | How the best and backup sources are ranked, and how freight is charged | |

## The pages

### 1. Price Pressure (the problem)
The opening view. Current price against its seasonal norm for the selected vegetable, the alert level (GREEN, AMBER or RED), the price history with peak and low markers, and a donut of how often prices ran hot (share of months in each band, with the share 20%+ above normal in the centre). The observation box states how many shock days the period had and what they added to cost.

### 2. Cost of Shocks (the stakes)
What shocks cost 150 kitchens. The headline names the worst year, its cost, its share of TOP spend and the real-world cause (for example, Covid disrupting potato supply in 2020, or extreme heat cutting onion and potato output in 2024). A decomposition tree splits the extra spend by vegetable, year and season; hovering a year shows the event behind it. A storage simulator back-tests buying in a cheap month and using in a dear one, year by year. Kitchen count and daily volumes sit behind an "Adjust kitchen setup" button.

### 3. Risk Trend (the diagnosis)
Separates the two possible problems. Nominal vs real (CPI-adjusted) prices show whether TOP has become structurally more expensive; volatility by year shows whether it has become less predictable. A column chart of shock weeks per year marks in red the years with at least twice the usual number, so the few bad years stand out. The recommendation follows from the answer: contract more volume if price or volatility has risen, otherwise keep spot buying for base volume.

### 4. When to Buy (lever 1: timing)
The seasonal index by month (1.00 = the year's average) and a year-by-month heatmap that shows how consistent the pattern is. The headline gives the gap between the cheapest and dearest month; the insight says in how many years the cheap season held.

### 5. Where to Buy (lever 2: sourcing)
Click a state on the map to set it as the kitchens' home state (default West Bengal). The page then ranks every major producing state by **landed cost**: mandi price plus freight from the home state. Freight rises in steps with distance (0-300 km at the base rate, up to 6x the base rate beyond 1,800 km), so far-off states win only when they are much cheaper. A treemap shows the states that beat the local price, sized by saving per tonne. Cards name the best and backup source. A price-vs-volatility scatter shows which states are cheap and stable.

### 6. Early Warning (lever 3: signals)
Tests the AMBER signal (price 20% above its seasonal norm) against history: how many AMBER crossings turned into a shock (50% above norm) within 8 weeks, compared with normal weeks, and the median lead time. Every rate shows its sample size. The page is explicit that acting at AMBER is a bet on that gap, not a forecast. A pop-up log lists every past trigger.

### 7. July 2023 Case (stress test)
A five-step bookmark walkthrough of the July 2023 tomato crisis, when wholesale prices reached ₹108/kg. AMBER came one week before RED, which shows that only a response agreed in advance could have acted in time.

### 8. Action Plan (the plan)
This month's call for each vegetable (buy, hold, stock up or substitute), the price against normal, the best landed source, and a full-year procurement calendar built from 2015-2025 patterns. A **"Why this plan"** row lists five rules, each with live numbers and each linking to the chapter that proves it:
- **Budget** (chapter 2): the per kitchen-day shock buffer to price into client contracts.
- **Contracts** (chapter 3): which vegetables to fix on 30-40% of volume.
- **Timing** (chapter 4): the cheap season to stock or contract each vegetable.
- **Sourcing** (chapter 5): the best landed source for each vegetable.
- **Signals** (chapter 6): act at AMBER, with the historical hit rate.

### A. Wider Impact (appendix)
The same price patterns from the seller's side: the months mandi prices bottom out and peak, the highest-price markets, and when shocks cluster. Intended for farmer producer organisations and policymakers; it describes mandi prices only and makes no claims about farm income.

### B. Sourcing Method (annex)
Shows the working behind Where to Buy with one fixed example: onion, West Bengal kitchens, 2015-2025, freight ₹30/qtl per 100 km. It lists the five ranking steps, a table of every state with 1%+ of national supply (mandi price, distance, freight, landed cost) with the best, backup and home state tagged, and the freight bands: the base rate per 100 km up to 300 km, then 1.5x to 700 km, 2.5x to 1,200 km, 4x to 1,800 km and 6x beyond. A worked example adds up the freight band by band for the best source, and the strip gives the break-even freight rate above which buying locally wins. Linked from a button on Where to Buy.

### Hidden pages
- **State Detail:** drill-through from the Where to Buy map (right-click a state). One state's price against the national average and its supply pattern by month.
- **Alert tooltip:** a hover card with the alert details.

## How to read a page

- **Top line:** the page title, its chapter ("Chapter 5 of 8 · Lever 2: sourcing") and the data period.
- **Headline sentence:** the page's main finding. It recalculates when you change the vegetable, years or other inputs.
- **Bottom strip:** Observation (what the data shows), Insight (why it matters) and Recommendation (what to do). Each leads with a key figure, coloured green (good), amber (caution), red (bad) or navy (neutral). The text follows your filters.
- **Controls:** vegetable buttons at the top right, and a year range on pages where the period matters.

## Key definitions

| Term | Definition |
|---|---|
| Seasonal norm | Average price for the same month over the previous three years |
| AMBER | Price 20% or more above its seasonal norm |
| RED / shock | Price 50% or more above its seasonal norm |
| Seasonal index | Monthly price divided by that year's average price |
| Volatility | Coefficient of variation of daily prices |
| Real price | Price adjusted to 2015 rupees using CPI |
| Landed cost | Source-state mandi price plus distance-based freight to the home state |
| Extra cost of shocks | Spend on shock days above what the same volume would cost at the seasonal norm |

## Data

- **Prices and arrivals:** Agmarknet (Directorate of Marketing and Inspection), via CEDA, January 2015 to October 2025. About 270,000 daily state-level records.
- **Inflation:** Consumer Price Index from the World Bank, used to convert prices to real terms.
- **Map:** state boundaries for India in TopoJSON (`maps/india_states.json`).
- **Event context:** news and government reports for the shock events named on Cost of Shocks (Bloomberg 2019; PIB 23 Oct 2020 and USDA FAS Sep 2020 for the 2020 onion rains and export ban; Emerald 2021; NBC 2023; Business Today 2024), stored in the `Source` column of `Shock Events`. Each event was checked against a spike in our own data.

Cleaning was done before loading into Power BI: 194 price outliers removed with a 15-day rolling-median rule, 1,007 modal prices outside the min-max range corrected, 130 arrival outliers removed, and CEDA cross-checked against Agmarknet. Missing values are left blank, not imputed. The `data` folder holds the cleaned tables:

| File | Contents |
|---|---|
| `fact_state_daily.csv` | Daily min, max and modal price and arrivals by state and vegetable |
| `fact_national_daily.csv` | Daily national price and arrivals by vegetable |
| `fact_weekly_signal.csv` | Weekly price vs seasonal norm, alert status and shock flags |
| `dim_date.csv`, `dim_commodity.csv`, `dim_state.csv`, `dim_cpi.csv` | Dimension tables |

## Repository layout

```
C_G33_AamdaniAtthanni.pbip            Open this file in Power BI Desktop
C_G33_AamdaniAtthanni.Report/         Report pages and visuals (PBIR JSON)
C_G33_AamdaniAtthanni.SemanticModel/  Data model, relationships and DAX measures (TMDL)
standalone/                           Exported .pbix, data included, opens without setup
data/                                 Cleaned CSV inputs
maps/                                 State boundary map
All_DAX_Measures.md                   Reference list of DAX measures
BUILD_GUIDE.md                        Notes on how the report was built
documents/feedback/PROPOSAL_REVIEW.md Review of the report against the proposal, with change log
documents/feedback/FEEDBACK_REVIEW.md Review of the 11 Dec feedback and the final story plan
documents/infographic/                ChatGPT prompt for the infographic
```

The project is saved in Power BI Project (.pbip) format, so the report and model are plain text and changes can be tracked in Git.

## How to open

**Quick view:** open the `.pbix` in `standalone/`. The data is already imported.

**Editable project:**
1. Install Power BI Desktop (a recent version that supports .pbip projects).
2. In Power BI Desktop, go to Options > Preview features and turn on **Shape map visual**, which the Where to Buy page uses.
3. Open `C_G33_AamdaniAtthanni.pbip`.
4. Point the model at your copy of the data: Transform data > Edit parameters, then set **DataFolder** to the full path of the `data` folder, ending with a backslash.
5. Select Refresh.

## Limitations

- The modal mandi price stands in for the price a buyer actually pays.
- Kitchen count, daily volumes, freight rates and storage costs are illustrative assumptions, adjustable in the report.
- State distances are straight lines between state centres multiplied by 1.3 to approximate road distance.
- Arrivals data is missing for June to July 2024 and part of December 2023. Those months are left blank, not counted as zero.
- The early warning results show an association, not a forecast, and rest on small samples (8 onion, 25 tomato and 8 potato trigger episodes).
- The storage simulator only handles buy and use months within the same calendar year.
