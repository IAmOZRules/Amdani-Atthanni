# Aamdani Atthanni

A Power BI report on onion, potato and tomato price shocks in India from 2015 to 2025. It is built for the Head of Procurement at a restaurant chain, who has to decide when and where to buy, how to spot a price shock early, and how much shocks cost the business.

## Questions the report answers

1. **When to buy.** Which months are cheapest and most expensive for each vegetable?
2. **Where to buy.** Which states are cheaper and more stable once freight is included?
3. **Early warning.** Do prices running above their seasonal norm reliably come before a shock, and how much notice do they give?
4. **Cost of shocks.** How much do shocks add to spend, how long do they last, and does storing onion and potato pay off?
5. **Risk trend.** Are prices and volatility rising after inflation?

## Report pages

| Page | Purpose |
|---|---|
| Price Pressure | Overview: current status, shock days and extra cost |
| When to Buy | Seasonal price index and peak season by vegetable |
| Where to Buy | State price map, price vs volatility scatter, landed cost table |
| Early Warning | GREEN / AMBER / RED signal and how often AMBER led to a shock |
| Cost of Shocks | Extra spend, shock length, escalation triggers and a storage simulator |
| Risk Trend | Real (CPI-adjusted) prices and volatility over time |
| July 2023 Case | Five-step bookmark story of the 2023 tomato crisis |
| Action Plan | This month's buying plan and the year's calendar |
| Wider Impact | Price trends from the view of farmers and policymakers |
| State Detail | Drill-through: one state's prices, outlier range and supply pattern |

## Data

- **Prices and arrivals:** Agmarknet (Directorate of Marketing and Inspection), via CEDA, January 2015 to October 2025. About 270,000 daily state-level records.
- **Inflation:** Consumer Price Index from the World Bank, used to convert prices to real terms.
- **Map:** state boundaries for India in TopoJSON (`maps/india_states.json`).

Cleaning (outlier removal, min/max price correction and a cross-check of CEDA against Agmarknet) was done before loading into Power BI. The `data` folder holds the cleaned tables:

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
data/                                 Cleaned CSV inputs
maps/                                 State boundary map
All_DAX_Measures.md                   Reference list of DAX measures
BUILD_GUIDE.md                        Notes on how the report was built
PROPOSAL_REVIEW.md                    Review of the report against the proposal, with change log
```

The project is saved in Power BI Project (.pbip) format, so the report and model are plain text and changes can be tracked in Git.

## How to open

1. Install Power BI Desktop (a recent version that supports .pbip projects).
2. In Power BI Desktop, go to Options > Preview features and turn on **Shape map visual**, which the Where to Buy page uses.
3. Open `C_G33_AamdaniAtthanni.pbip`.
4. Point the model at your copy of the data: Transform data > Edit parameters, then set **DataFolder** to the full path of the `data` folder, ending with a backslash.
5. Select Refresh.

## Limitations

- The modal mandi price stands in for the price a buyer actually pays.
- Arrivals data is missing for June to July 2024 and part of December 2023. Those months are left blank, not counted as zero.
- The early warning results show an association, not a forecast, and rest on small samples (8 onion, 25 tomato and 8 potato trigger episodes).
- The storage simulator only handles buy and use months within the same calendar year.
