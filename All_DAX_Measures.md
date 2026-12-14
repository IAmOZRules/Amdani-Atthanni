# All DAX measures (C_G33 Aamdani Atthanni)

These are the exact measures inside the Power BI project (table `_Measures`). Use this file only if you need to rebuild by hand: Modeling → New measure → paste.


## 0 Core

```DAX
Avg Price (₹/qtl) = AVERAGE ( fact_national_daily[modal_price] )
```
Format: `"₹"#,0` · All-India average of daily modal mandi price, Rs per quintal (100 kg)

```DAX
Avg Price (₹/kg) = DIVIDE ( [Avg Price (₹/qtl)], 100 )
```
Format: `"₹"#,0.0`

```DAX
Arrivals per Day (t) = AVERAGE ( fact_national_daily[arrival_qty] )
```
Format: `#,0` · Average daily arrivals in tonnes; skips the blanked Jun-Jul 2024 days instead of counting them as zero

```DAX
Seasonal Norm Price =
-- 'normal' price = same calendar month, previous 3 years (needs 3 full years, so from 2018)
VAR y = MAX ( dim_date[year] )
VAR m = MAX ( dim_date[month_no] )
RETURN
    IF (
        y >= 2018,
        CALCULATE (
            [Avg Price (₹/qtl)],
            REMOVEFILTERS ( dim_date ),
            dim_date[year] >= y - 3,
            dim_date[year] <= y - 1,
            dim_date[month_no] = m
        )
    )
```
Format: `"₹"#,0` · Average price for the same month over the previous 3 years

```DAX
Price vs Norm % =
VAR n = [Seasonal Norm Price]
RETURN IF ( NOT ISBLANK ( n ), DIVIDE ( [Avg Price (₹/qtl)], n ) - 1 )
```
Format: `+0%;-0%;0%`

```DAX
Arrivals Norm per Day (t) =
VAR y = MAX ( dim_date[year] )
VAR m = MAX ( dim_date[month_no] )
RETURN
    IF (
        y >= 2018,
        CALCULATE (
            [Arrivals per Day (t)],
            REMOVEFILTERS ( dim_date ),
            dim_date[year] >= y - 3,
            dim_date[year] <= y - 1,
            dim_date[month_no] = m,
            dim_date[arrival_month_complete] = "Yes"
        )
    )
```
Format: `#,0`

```DAX
Arrivals vs Norm % =
VAR n = [Arrivals Norm per Day (t)]
RETURN IF ( NOT ISBLANK ( n ), DIVIDE ( [Arrivals per Day (t)], n ) - 1 )
```
Format: `+0%;-0%;0%` · Blank (not -100%) in months with no arrival data

```DAX
Amber Line = 0.2
```
Format: `+0%;-0%;0%` · AMBER trigger: price 20% above its seasonal norm

```DAX
Red Line = 0.5
```
Format: `+0%;-0%;0%` · RED / shock: price 50% above its seasonal norm

```DAX
Alert Level =
VAR p = [Price vs Norm %]
RETURN
    SWITCH (
        TRUE (),
        ISBLANK ( p ), "No norm yet",
        p >= 0.5, "RED · Shock",
        p >= 0.2, "AMBER · Warning",
        "GREEN · Normal"
    )
```
```DAX
Alert Colour =
VAR p = [Price vs Norm %]
RETURN
    SWITCH (
        TRUE (),
        ISBLANK ( p ), "#9E9E9E",
        p >= 0.5, "#C0392B",
        p >= 0.2, "#E67E22",
        "#2E8B57"
    )
```
```DAX
Selected Vegetable =
VAR v = SELECTEDVALUE ( dim_commodity[vegetable] )
RETURN IF ( ISBLANK ( v ), "All three vegetables", v & " (" & SELECTEDVALUE ( dim_commodity[hindi_name] ) & ")" )
```

## 1 Home status

```DAX
Status Date = CALCULATE ( MAX ( fact_national_daily[date] ), REMOVEFILTERS ( dim_commodity ) )
```
Format: `dd mmm yyyy` · Latest day with data inside the selected period

```DAX
Status Month = FORMAT ( [Status Date], "mmm yyyy" )
```
```DAX
Status Price (₹/kg) =
VAR d = [Status Date]
RETURN CALCULATE ( [Avg Price (₹/kg)], REMOVEFILTERS ( dim_date ), dim_date[year] = YEAR ( d ), dim_date[month_no] = MONTH ( d ) )
```
Format: `"₹"#,0.0`

```DAX
Status Price vs Norm % =
VAR d = [Status Date]
RETURN CALCULATE ( [Price vs Norm %], REMOVEFILTERS ( dim_date ), dim_date[year] = YEAR ( d ), dim_date[month_no] = MONTH ( d ) )
```
Format: `+0%;-0%;0%`

```DAX
Status Alert =
VAR d = [Status Date]
RETURN CALCULATE ( [Alert Level], REMOVEFILTERS ( dim_date ), dim_date[year] = YEAR ( d ), dim_date[month_no] = MONTH ( d ) )
```
```DAX
Status Colour =
VAR d = [Status Date]
RETURN CALCULATE ( [Alert Colour], REMOVEFILTERS ( dim_date ), dim_date[year] = YEAR ( d ), dim_date[month_no] = MONTH ( d ) )
```
```DAX
Status Headline =
VAR p = [Status Price vs Norm %]
VAR v = SELECTEDVALUE ( dim_commodity[vegetable], "TOP" )
RETURN
    v & " in " & [Status Month] & ": " & FORMAT ( [Status Price (₹/kg)], "₹0.0" ) & "/kg, "
        & IF ( ISBLANK ( p ), "no seasonal norm yet",
              FORMAT ( ABS ( p ), "0%" ) & IF ( p >= 0, " above", " below" ) & " its seasonal norm" )
```
```DAX
Shock Days =
COUNTROWS (
    FILTER (
        VALUES ( dim_date[date] ),
        VAR n = [Seasonal Norm Price]
        VAR p = [Avg Price (₹/qtl)]
        RETURN n > 0 && p >= 1.5 * n
    )
)
```
Format: `#,0` · Days on which the price was 50% or more above its seasonal norm (select one vegetable)


## 2 Q1 When to buy

```DAX
Seasonal Index =
-- month price / that year's average price: 1.00 = average, 0.65 = 35% cheaper
DIVIDE (
    [Avg Price (₹/qtl)],
    CALCULATE ( [Avg Price (₹/qtl)], REMOVEFILTERS ( dim_date ), VALUES ( dim_date[year] ) )
)
```
Format: `0.00`

```DAX
Avg Seasonal Index = AVERAGEX ( VALUES ( dim_date[year] ), [Seasonal Index] )
```
Format: `0.00` · Average across years of each year's seasonal index (use with month on the axis)

```DAX
Typical Seasonal Index = CALCULATE ( [Avg Seasonal Index], dim_date[year] >= 2015, dim_date[year] <= 2024 )
```
Format: `0.00` · Seasonal index over the 10 complete years 2015-2024, ignoring the year slicer

```DAX
Heat Colour =
VAR i = [Seasonal Index]
RETURN
    SWITCH (
        TRUE (),
        ISBLANK ( i ), BLANK (),
        i <= 0.75, "#1E7B4A",
        i <= 0.90, "#8CCB9B",
        i < 1.10, "#FBF3DC",
        i < 1.30, "#F4A582",
        "#C0392B"
    )
```
```DAX
Heat Font Colour =
VAR i = [Seasonal Index]
RETURN IF ( i <= 0.75 || i >= 1.30, "#FFFFFF", "#191919" )
```
```DAX
Index Bar Colour =
VAR i = [Avg Seasonal Index]
RETURN SWITCH ( TRUE (), i <= 0.9, "#2E8B57", i >= 1.1, "#C0392B", "#C9B79C" )
```
```DAX
Cheapest Month =
VAR t = ADDCOLUMNS ( VALUES ( dim_date[month] ), "@i", [Avg Seasonal Index] )
RETURN MAXX ( TOPN ( 1, t, [@i], ASC ), dim_date[month] )
```
```DAX
Costliest Month =
VAR t = ADDCOLUMNS ( VALUES ( dim_date[month] ), "@i", [Avg Seasonal Index] )
RETURN MAXX ( TOPN ( 1, t, [@i], DESC ), dim_date[month] )
```
```DAX
Cheapest Month Index = MINX ( VALUES ( dim_date[month] ), [Avg Seasonal Index] )
```
Format: `0.00`

```DAX
Costliest Month Index = MAXX ( VALUES ( dim_date[month] ), [Avg Seasonal Index] )
```
Format: `0.00`

```DAX
Peak-to-Trough Swing = DIVIDE ( [Costliest Month Index], [Cheapest Month Index] )
```
Format: `0.0"x"` · How many times dearer the costliest month is than the cheapest

```DAX
Cheapest Month (typical) = CALCULATE ( [Cheapest Month], dim_date[year] >= 2015, dim_date[year] <= 2024 )
```
```DAX
Costliest Month (typical) = CALCULATE ( [Costliest Month], dim_date[year] >= 2015, dim_date[year] <= 2024 )
```
```DAX
Swing (typical) = CALCULATE ( [Peak-to-Trough Swing], dim_date[year] >= 2015, dim_date[year] <= 2024 )
```
Format: `0.0"x"`


## 3 Q2 Where to buy

```DAX
State Avg Price (₹/qtl) = AVERAGE ( fact_state_daily[modal_price] )
```
Format: `"₹"#,0`

```DAX
State Arrivals (t) = SUM ( fact_state_daily[arrival_qty] )
```
Format: `#,0`

```DAX
Arrival Share % = DIVIDE ( [State Arrivals (t)], CALCULATE ( [State Arrivals (t)], REMOVEFILTERS ( dim_state ) ) )
```
Format: `0.0%` · State's share of all-India arrivals in the selected period

```DAX
Is Major Source = IF ( [Arrival Share %] >= 0.01, 1, 0 )
```
Format: `0` · 1 if the state handles at least 1% of arrivals (used as a visual filter)

```DAX
State vs National % = DIVIDE ( [State Avg Price (₹/qtl)], [Avg Price (₹/qtl)] ) - 1
```
Format: `+0%;-0%;0%`

```DAX
State Volatility (CV) =
VAR d = ADDCOLUMNS ( VALUES ( dim_date[date] ), "@p", [State Avg Price (₹/qtl)] )
VAR f = FILTER ( d, NOT ISBLANK ( [@p] ) )
RETURN DIVIDE ( STDEVX.P ( f, [@p] ), AVERAGEX ( f, [@p] ) )
```
Format: `0%` · Coefficient of variation of daily prices: lower = more stable

```DAX
Freight Value = SELECTEDVALUE ( 'Freight per qtl'[Freight per qtl], 250 )
```
Format: `"₹"#,0`

```DAX
Home State Price (₹/qtl) =
VAR h = SELECTEDVALUE ( 'Home State'[Home State] )
RETURN
    IF (
        ISBLANK ( h ),
        [Avg Price (₹/qtl)],
        CALCULATE ( [State Avg Price (₹/qtl)], REMOVEFILTERS ( dim_state ), dim_state[state] = h )
    )
```
Format: `"₹"#,0` · Local wholesale price where the kitchens are (national average if no home state is picked)

```DAX
Landed Price incl. Freight =
VAR s = SELECTEDVALUE ( dim_state[state] )
VAR h = SELECTEDVALUE ( 'Home State'[Home State] )
VAR p = [State Avg Price (₹/qtl)]
RETURN IF ( NOT ISBLANK ( p ), p + IF ( s = h, 0, [Freight Value] ) )
```
Format: `"₹"#,0` · Mandi price plus freight (no freight if the state is your home state)

```DAX
Landed vs Home % = DIVIDE ( [Landed Price incl. Freight], [Home State Price (₹/qtl)] ) - 1
```
Format: `+0%;-0%;0%`

```DAX
Saving per Tonne vs Home (₹) = ( [Home State Price (₹/qtl)] - [Landed Price incl. Freight] ) * 10
```
Format: `"₹"#,0;-"₹"#,0`

```DAX
Landed Bar Colour =
VAR x = [Landed vs Home %]
RETURN SWITCH ( TRUE (), ISBLANK ( x ), "#9E9E9E", x <= -0.05, "#2E8B57", x < 0.05, "#C9B79C", "#C0392B" )
```
```DAX
Best Source State =
VAR t =
    FILTER (
        ADDCOLUMNS ( VALUES ( dim_state[state] ), "@l", [Landed Price incl. Freight], "@s", [Arrival Share %] ),
        [@s] >= 0.01 && NOT ISBLANK ( [@l] )
    )
RETURN MAXX ( TOPN ( 1, t, [@l], ASC ), dim_state[state] )
```
Cheapest landed source among states with at least 1% of arrivals

```DAX
Best Source Saving % =
VAR t =
    FILTER (
        ADDCOLUMNS ( VALUES ( dim_state[state] ), "@l", [Landed Price incl. Freight], "@s", [Arrival Share %] ),
        [@s] >= 0.01 && NOT ISBLANK ( [@l] )
    )
RETURN DIVIDE ( MINX ( t, [@l] ), [Home State Price (₹/qtl)] ) - 1
```
Format: `+0%;-0%;0%`

```DAX
Highest-Paying State =
VAR t =
    FILTER (
        ADDCOLUMNS ( VALUES ( dim_state[state] ), "@p", [State Avg Price (₹/qtl)], "@s", [Arrival Share %] ),
        [@s] >= 0.01 && NOT ISBLANK ( [@p] )
    )
RETURN MAXX ( TOPN ( 1, t, [@p], DESC ), dim_state[state] )
```
For farmers / FPOs: the major market paying the most

```DAX
State Seasonal Index =
DIVIDE (
    [State Avg Price (₹/qtl)],
    CALCULATE ( [State Avg Price (₹/qtl)], REMOVEFILTERS ( dim_date ), VALUES ( dim_date[year] ) )
)
```
Format: `0.00`

```DAX
State Avg Seasonal Index = AVERAGEX ( VALUES ( dim_date[year] ), [State Seasonal Index] )
```
Format: `0.00`

```DAX
Drill State Title = "State detail: " & SELECTEDVALUE ( dim_state[state], "pick a state" ) & " · " & [Selected Vegetable]
```

## 4 Q3 Early warning

```DAX
Wk Price (₹/qtl) = AVERAGE ( fact_weekly_signal[modal_price] )
```
Format: `"₹"#,0`

```DAX
Wk Norm (₹/qtl) = AVERAGE ( fact_weekly_signal[price_norm] )
```
Format: `"₹"#,0`

```DAX
Wk Price vs Norm % = AVERAGE ( fact_weekly_signal[price_vs_norm] )
```
Format: `+0%;-0%;0%`

```DAX
Wk Arrivals vs Norm % = AVERAGE ( fact_weekly_signal[arrivals_vs_norm] )
```
Format: `+0%;-0%;0%`

```DAX
Wk Arrivals per Day (t) = AVERAGE ( fact_weekly_signal[arrivals_per_day] )
```
Format: `#,0`

```DAX
Wk Alert Level =
VAR p = [Wk Price vs Norm %]
RETURN SWITCH ( TRUE (), ISBLANK ( p ), BLANK (), p >= 0.5, "RED · Shock", p >= 0.2, "AMBER · Warning", "GREEN · Normal" )
```
```DAX
Wk Alert Colour =
VAR p = [Wk Price vs Norm %]
RETURN SWITCH ( TRUE (), ISBLANK ( p ), "#9E9E9E", p >= 0.5, "#C0392B", p >= 0.2, "#E67E22", "#2E8B57" )
```
```DAX
Trigger Weeks = SUM ( fact_weekly_signal[is_trigger_week] )
```
Format: `0` · Weeks in which the price first crossed +20% over its norm (without already being in shock)

```DAX
Trigger Hits = CALCULATE ( SUM ( fact_weekly_signal[shock_next_8w] ), fact_weekly_signal[is_trigger_week] = 1 )
```
Format: `0`

```DAX
Trigger Hit Rate % = DIVIDE ( [Trigger Hits], [Trigger Weeks] )
```
Format: `0%` · Share of AMBER triggers followed by a full shock (+50%) within 8 weeks

```DAX
Base Shock Rate % = CALCULATE ( AVERAGE ( fact_weekly_signal[shock_next_8w] ), fact_weekly_signal[in_shock] = 0 )
```
Format: `0%` · Chance of a shock within 8 weeks from any normal week

```DAX
Trigger Odds Multiplier = DIVIDE ( [Trigger Hit Rate %], [Base Shock Rate %] )
```
Format: `0.0"x"`

```DAX
Median Warning Weeks = CALCULATE ( MEDIAN ( fact_weekly_signal[weeks_to_shock] ), fact_weekly_signal[is_trigger_week] = 1 )
```
Format: `0" wks"`

```DAX
Shock Weeks = SUM ( fact_weekly_signal[in_shock] )
```
Format: `0`

```DAX
Arrival-Price Correlation =
VAR t =
    FILTER (
        fact_weekly_signal,
        NOT ISBLANK ( fact_weekly_signal[price_vs_norm] ) && NOT ISBLANK ( fact_weekly_signal[arrivals_vs_norm] )
    )
VAR mx = AVERAGEX ( t, fact_weekly_signal[arrivals_vs_norm] )
VAR my = AVERAGEX ( t, fact_weekly_signal[price_vs_norm] )
VAR cov = SUMX ( t, ( fact_weekly_signal[arrivals_vs_norm] - mx ) * ( fact_weekly_signal[price_vs_norm] - my ) )
VAR vx = SUMX ( t, ( fact_weekly_signal[arrivals_vs_norm] - mx ) ^ 2 )
VAR vy = SUMX ( t, ( fact_weekly_signal[price_vs_norm] - my ) ^ 2 )
RETURN DIVIDE ( cov, SQRT ( vx * vy ) )
```
Format: `0.00` · Same-week correlation between arrival shortfall and price deviation (negative = less supply, higher price)


## 5 Q4 Cost and storage

```DAX
Outlets Value = SELECTEDVALUE ( Outlets[Outlets], 150 )
```
Format: `0`

```DAX
Tomato kg Value = SELECTEDVALUE ( 'Tomato kg per outlet-day'[Tomato kg per outlet-day], 15 )
```
Format: `0`

```DAX
Onion Potato kg Value = SELECTEDVALUE ( 'Onion-Potato kg per outlet-day'[Onion-Potato kg per outlet-day], 20 )
```
Format: `0`

```DAX
Extra Cost in Shock Days (₹) =
-- for each vegetable, each shock day: (price - norm) x daily need
SUMX (
    VALUES ( dim_commodity[commodity_id] ),
    VAR kg = IF ( CALCULATE ( SELECTEDVALUE ( dim_commodity[vegetable] ) ) = "Tomato", [Tomato kg Value], [Onion Potato kg Value] )
    VAR needKg = kg * [Outlets Value]
    RETURN
        SUMX (
            VALUES ( dim_date[date] ),
            VAR n = [Seasonal Norm Price]
            VAR p = [Avg Price (₹/qtl)]
            RETURN IF ( n > 0 && p >= 1.5 * n, ( p - n ) / 100 * needKg )
        )
)
```
Format: `"₹"#,0` · Extra spend versus the seasonal norm on shock days, for the chain size set by the sliders

```DAX
Spend at Mandi Price (₹) =
SUMX (
    VALUES ( dim_commodity[commodity_id] ),
    VAR kg = IF ( CALCULATE ( SELECTEDVALUE ( dim_commodity[vegetable] ) ) = "Tomato", [Tomato kg Value], [Onion Potato kg Value] )
    RETURN CALCULATE ( SUM ( fact_national_daily[modal_price] ) ) / 100 * kg * [Outlets Value]
)
```
Format: `"₹"#,0`

```DAX
Extra Cost (₹ cr) = DIVIDE ( [Extra Cost in Shock Days (₹)], 10000000 )
```
Format: `"₹"#,0.00" cr"`

```DAX
Spend (₹ cr) = DIVIDE ( [Spend at Mandi Price (₹)], 10000000 )
```
Format: `"₹"#,0.00" cr"`

```DAX
Shock Cost % of Spend = DIVIDE ( [Extra Cost in Shock Days (₹)], [Spend at Mandi Price (₹)] )
```
Format: `0%`

```DAX
Risk Buffer per Plate-Day (₹) =
-- shock cost spread over every kitchen-day that can have a shock: from 2018 (first year with a norm) to the last price date
VAR lastD = CALCULATE ( MAX ( fact_national_daily[date] ), REMOVEFILTERS ( dim_commodity ), REMOVEFILTERS ( dim_date ) )
VAR days = COUNTROWS ( FILTER ( VALUES ( dim_date[date] ), dim_date[date] >= DATE ( 2018, 1, 1 ) && dim_date[date] <= lastD ) )
RETURN DIVIDE ( [Extra Cost in Shock Days (₹)], [Outlets Value] * days )
```
Format: `"₹"#,0` · Shock cost per kitchen per day, 2018 to the last price date (shocks can only be counted from 2018)

```DAX
Buy Month No = SELECTEDVALUE ( 'Buy Month'[buy_month_no], 4 )
```
Format: `0`

```DAX
Use Month No = SELECTEDVALUE ( 'Use Month'[use_month_no], 10 )
```
Format: `0`

```DAX
Storage Loss Value = SELECTEDVALUE ( 'Storage loss %'[Storage loss %], 30 )
```
Format: `0`

```DAX
Storage Cost Value = SELECTEDVALUE ( 'Storage cost per qtl-month'[Storage cost per qtl-month], 50 )
```
Format: `0`

```DAX
Months Held =
VAR b = [Buy Month No]
VAR u = [Use Month No]
RETURN IF ( u > b, u - b )
```
Format: `0`

```DAX
Buy Price =
VAR b = [Buy Month No]
RETURN CALCULATE ( [Avg Price (₹/qtl)], REMOVEFILTERS ( dim_date ), VALUES ( dim_date[year] ), dim_date[month_no] = b )
```
Format: `"₹"#,0`

```DAX
Use Price =
VAR u = [Use Month No]
RETURN CALCULATE ( [Avg Price (₹/qtl)], REMOVEFILTERS ( dim_date ), VALUES ( dim_date[year] ), dim_date[month_no] = u )
```
Format: `"₹"#,0`

```DAX
Effective Stored Cost =
VAR h = [Months Held]
RETURN
    IF (
        NOT ISBLANK ( h ) && SELECTEDVALUE ( dim_commodity[storable] ) = "Yes",
        DIVIDE ( [Buy Price], 1 - [Storage Loss Value] / 100 ) + [Storage Cost Value] * h
    )
```
Format: `"₹"#,0` · Buy price grossed up for storage loss, plus storage cost for the months held

```DAX
Storage Gain % = DIVIDE ( [Use Price], [Effective Stored Cost] ) - 1
```
Format: `+0%;-0%;0%`

```DAX
Saving per Tonne (₹) = IF ( NOT ISBLANK ( [Effective Stored Cost] ), ( [Use Price] - [Effective Stored Cost] ) * 10 )
```
Format: `"₹"#,0;-"₹"#,0`

```DAX
Storage Gain Colour = IF ( [Storage Gain %] > 0, "#2E8B57", "#C0392B" )
```
```DAX
Years Storage Paid Off = COUNTROWS ( FILTER ( VALUES ( dim_date[year] ), [Storage Gain %] > 0 ) )
```
Format: `0`

```DAX
Years Tested = COUNTROWS ( FILTER ( VALUES ( dim_date[year] ), NOT ISBLANK ( [Storage Gain %] ) ) )
```
Format: `0`

```DAX
Storage Win Rate =
VAR t = [Years Tested]
RETURN IF ( t > 0, [Years Storage Paid Off] & " of " & t & " years" )
```
```DAX
Avg Storage Gain % = AVERAGEX ( FILTER ( VALUES ( dim_date[year] ), NOT ISBLANK ( [Storage Gain %] ) ), [Storage Gain %] )
```
Format: `+0%;-0%;0%`

```DAX
Storage Verdict =
VAR st = SELECTEDVALUE ( dim_commodity[storable] )
VAR w = DIVIDE ( [Years Storage Paid Off], [Years Tested] )
RETURN
    SWITCH (
        TRUE (),
        ISBLANK ( st ), "Pick one vegetable",
        st = "No", "Tomato cannot be stored: lock fixed-price contracts in Feb-Apr instead",
        ISBLANK ( [Months Held] ), "Pick a use month later than the buy month",
        w >= 0.7, "Store part of the need (40-60%): it paid off in most years",
        w >= 0.5, "Store a small share only: a coin-flip bet",
        "Do not store for this window: it lost money in most years"
    )
```

## 6 Q5 Trend

```DAX
Real Avg Price (2015 ₹/qtl) =
-- deflate each year's price by CPI so 2015 and 2025 rupees compare fairly
AVERAGEX (
    VALUES ( dim_date[year] ),
    VAR y = dim_date[year]
    VAR cpi = LOOKUPVALUE ( dim_cpi[cpi_2015_100], dim_cpi[year], y )
    RETURN DIVIDE ( CALCULATE ( [Avg Price (₹/qtl)] ) * 100, cpi )
)
```
Format: `"₹"#,0`

```DAX
Nominal Change 2022-24 vs 2015-17 % =
VAR late = CALCULATE ( [Avg Price (₹/qtl)], REMOVEFILTERS ( dim_date ), dim_date[year] IN { 2022, 2023, 2024 } )
VAR early = CALCULATE ( [Avg Price (₹/qtl)], REMOVEFILTERS ( dim_date ), dim_date[year] IN { 2015, 2016, 2017 } )
RETURN DIVIDE ( late, early ) - 1
```
Format: `+0%;-0%;0%`

```DAX
Real Change 2022-24 vs 2015-17 % =
VAR late = CALCULATE ( [Real Avg Price (2015 ₹/qtl)], REMOVEFILTERS ( dim_date ), dim_date[year] IN { 2022, 2023, 2024 } )
VAR early = CALCULATE ( [Real Avg Price (2015 ₹/qtl)], REMOVEFILTERS ( dim_date ), dim_date[year] IN { 2015, 2016, 2017 } )
RETURN DIVIDE ( late, early ) - 1
```
Format: `+0%;-0%;0%`

```DAX
Price Volatility (CV) =
VAR d = ADDCOLUMNS ( VALUES ( dim_date[date] ), "@p", [Avg Price (₹/qtl)] )
VAR f = FILTER ( d, NOT ISBLANK ( [@p] ) )
RETURN DIVIDE ( STDEVX.P ( f, [@p] ), AVERAGEX ( f, [@p] ) )
```
Format: `0%`

```DAX
Max / Min Price Ratio =
VAR d = FILTER ( ADDCOLUMNS ( VALUES ( dim_date[date] ), "@p", [Avg Price (₹/qtl)] ), NOT ISBLANK ( [@p] ) )
RETURN DIVIDE ( MAXX ( d, [@p] ), MINX ( d, [@p] ) )
```
Format: `0.0"x"`

```DAX
Worst Year =
VAR t = ADDCOLUMNS ( VALUES ( dim_date[year] ), "@r", [Max / Min Price Ratio] )
RETURN MAXX ( TOPN ( 1, t, [@r], DESC ), dim_date[year] )
```
Format: `0`

```DAX
Worst Year Ratio = MAXX ( VALUES ( dim_date[year] ), [Max / Min Price Ratio] )
```
Format: `0.0"x"`


## 7 Case study

```DAX
Peak Weekly Price (₹/kg) = DIVIDE ( MAXX ( VALUES ( fact_weekly_signal[week_start] ), [Wk Price (₹/qtl)] ), 100 )
```
Format: `"₹"#,0`

```DAX
Peak Multiple of Norm = MAXX ( VALUES ( fact_weekly_signal[week_start] ), DIVIDE ( [Wk Price (₹/qtl)], [Wk Norm (₹/qtl)] ) )
```
Format: `0.0"x"`

```DAX
First Amber Week =
VAR t = FILTER ( VALUES ( fact_weekly_signal[week_start] ), [Wk Price vs Norm %] >= 0.2 )
RETURN FORMAT ( MINX ( t, fact_weekly_signal[week_start] ), "dd mmm yyyy" )
```
```DAX
Worst Arrival Drop % = MINX ( VALUES ( fact_weekly_signal[week_start] ), [Wk Arrivals vs Norm %] )
```
Format: `+0%;-0%;0%`


## 8 Decision desk

```DAX
Action Call =
VAR i = [Typical Seasonal Index]
VAR st = SELECTEDVALUE ( dim_commodity[storable] )
RETURN
    SWITCH (
        TRUE (),
        ISBLANK ( i ) || ISBLANK ( st ), BLANK (),
        i <= 0.85 && st = "Yes", "BUY + STORE",
        i <= 0.85, "LOCK CONTRACT",
        i >= 1.20 && st = "Yes", "USE STOCK",
        i >= 1.20, "SUBSTITUTE",
        "BUY SPOT"
    )
```
Monthly playbook from the 2015-2024 seasonal index: <=0.85 cheap, >=1.20 dear

```DAX
Action Colour =
VAR a = [Action Call]
RETURN
    SWITCH (
        a,
        "BUY + STORE", "#1E7B4A",
        "LOCK CONTRACT", "#2E8B57",
        "USE STOCK", "#E67E22",
        "SUBSTITUTE", "#C0392B",
        "BUY SPOT", "#EFE6D6",
        BLANK ()
    )
```
```DAX
Action Font Colour = IF ( [Action Call] = "BUY SPOT", "#4A2C17", "#FFFFFF" )
```
```DAX
Action This Month =
VAR d = [Status Date]
RETURN CALCULATE ( [Action Call], REMOVEFILTERS ( dim_date ), dim_date[month_no] = MONTH ( d ) )
```
```DAX
Next Month Call =
VAR d = EDATE ( [Status Date], 1 )
RETURN FORMAT ( d, "mmm" ) & ": " & CALCULATE ( [Action Call], REMOVEFILTERS ( dim_date ), dim_date[month_no] = MONTH ( d ) )
```
```DAX
Status Alert (per veg) =
VAR d = CALCULATE ( MAX ( fact_national_daily[date] ), REMOVEFILTERS ( dim_date ) )
RETURN CALCULATE ( [Alert Level], REMOVEFILTERS ( dim_date ), dim_date[year] = YEAR ( d ), dim_date[month_no] = MONTH ( d ) )
```
```DAX
Status Colour (per veg) =
VAR d = CALCULATE ( MAX ( fact_national_daily[date] ), REMOVEFILTERS ( dim_date ) )
RETURN CALCULATE ( [Alert Colour], REMOVEFILTERS ( dim_date ), dim_date[year] = YEAR ( d ), dim_date[month_no] = MONTH ( d ) )
```
```DAX
Best Source (last 3 yrs) =
VAR d = CALCULATE ( MAX ( fact_national_daily[date] ), REMOVEFILTERS ( dim_date ) )
RETURN CALCULATE ( [Best Source State], REMOVEFILTERS ( dim_date ), dim_date[year] >= YEAR ( d ) - 2 )
```
```DAX
Shock Odds Note =
"AMBER means a " & FORMAT ( [Trigger Hit Rate %], "0%" ) & " chance of a full shock within 8 weeks (vs "
    & FORMAT ( [Base Shock Rate %], "0%" ) & " normally)"
```