# Rework proposal: less text, more dashboard

**Status:** done 14 Dec with option A and all the cuts in 3.3. The Takeaway lines were reworded in plain language; the final text is in the `Txt <Page> Takeaway` measures. The storage assumption stayed on the Cost of Shocks banner because the report has no Data Notes page.
**Trigger:** team feedback that the report reads like a document turned into Power BI: too much text, and the same point repeated in the headline, the chart subtitle and three boxes at the bottom.
**Goal:** a reader gets the main point of each page in 5–10 seconds, and the analysis stays as it is.

---

## 1. What is on the pages today

Every story page (1–8) and both annex pages (A, B) use the same frame:

| Band | Position (px, page 1440 × 810) | Content |
|---|---|---|
| Title bar | y 0–84 | Page name, chapter, data range, then a sentence-long headline (`Txt … Header`) |
| Controls | y 92–190 | Year slicer, vegetable buttons, settings |
| Charts and cards | y 190–682 | Main visuals and KPI cards |
| **Bottom row** | **y 690–802** | **Three boxes: Observation, Insight, Recommendation**, each a frame plus a measure-driven table |

Count across the 10 pages: about 95 text boxes, 57 text measures, and 30 bottom-row boxes. The bottom row is the main reason the pages feel like a report: three paragraphs on every page, and often they restate the headline and a KPI card.

## 2. The proposal in one line

**Replace the three bottom boxes with one Takeaway strip that says what to do, and cut the remaining text by one notch.** Do not touch the charts, the analysis, the slicers or the sidebar.

## 3. Changes

### 3.1 One Takeaway strip per page (the main change)

- Delete the Insight and Recommendation frames and their tables (`oiaInsight*`, `oiaAction*`, `dyn*Insight`, `dyn*Action/Rec`).
- Widen the Observation frame to the full content width (x 170, w 1260) and rename its label to **TAKEAWAY**.
- Bind it to a single new measure per page, `Txt <Page> Takeaway`, mostly built from the existing Recommendation measure. Larger font (about 16 pt), one line where possible, two at most.
- The numbers the old Observation and Insight boxes carried are already on the KPI cards or the charts, so nothing is lost. Where a number exists only in the old text, it goes into the Takeaway line.

**Layout option (team to pick):**

| Option | What happens to the freed space | Effort and risk |
|---|---|---|
| **A. Same footprint (recommended for today)** | The strip keeps the 112 px band; one big line instead of three paragraphs | Low. No chart moves |
| B. Slimmer strip | Strip shrinks to about 56 px and the main chart on each page grows by about 50 px | Medium. Every page needs a visual check for overlaps |

### 3.2 Proposed Takeaway line per page

Dynamic text stays dynamic; the examples show onion at default filters.

| Page | Takeaway (proposed) | Built from |
|---|---|---|
| 1 Price Pressure | "Shocks hit in [X] of [Y] years, and with fixed per-plate fees each one comes straight out of margin." | `Txt Home Insight Static` |
| 2 Cost of Shocks | "Build ₹123 per kitchen a day into client prices. [Storage verdict]" | `Txt Cost Rec` (KPI cards keep ₹7.4 cr, 13%, ₹123, 9 of 11 years) |
| 3 Risk Trend | "After inflation onion costs about the same, but swings more. [Contract or market rule]" | `Txt Trend Insight` + `Txt Trend Rec`, shortened |
| 4 When to Buy | "Build onion stock in [cheap season] to cover the [dear season] peak." | `Txt When Rec` (already matches the team's example) |
| 5 Where to Buy | "Buy onion from [best state] on landed cost; keep [backup] as the backup supplier." | `Txt Where Rec` |
| 6 Early Warning | "After AMBER you have about 3 weeks: draw on contracts, use stored stock, switch recipes." | `Txt Warn Action Static` (cards keep 6 of 8, 5.2x, 3 weeks) |
| 7 July 2023 Case | "An early warning is useful only when the response is agreed in advance." | New static text (team wording) |
| 8 Action Plan | "[Month]: buy extra onion to store; lock tomato contracts; …" | `Txt Desk Rec` |
| A Wider Impact | "FPOs: store for a [dear month] sale. Government: release buffers at AMBER." | `Txt Value Rec` |
| B Sourcing Method | "[State] pays off while freight stays under ₹X/qtl per 100 km. Check quotes against it." | `Txt Method Rec` |

### 3.3 Smaller text cuts

| Where | Today | Proposed |
|---|---|---|
| Title bar, all pages | "Mandi data Jan 2015 to Oct 2025 · headline and strip follow your filters" | Drop the second half; keep the data range |
| Chart subtitles (`Txt … Sub`) | Often a full sentence | Units and period only, e.g. "₹/qtl, monthly, CPI-adjusted" |
| 1 Price Pressure | Donut note under the chart (`homeHotNote`) | One short line or remove; the donut labels already show the %s |
| 2 Cost of Shocks | Storage banner: "Test storage (onion, potato): buy in one month, use later · spoilage and storage cost are assumed" | "Storage test" label; the assumption moves to Data Notes |
| 3 Risk Trend | Gap note on the area chart (`trendGapNote`) | Move to Data Notes or the chart tooltip |
| 7 July 2023 Case | Each of the 5 step panels has date, status, number, a sentence and a response | Keep date, status, number and response; drop the middle sentence |
| 8 Action Plan | "WHY THIS PLAN" line and rule cards | Keep the calendar as the hero; one line per rule card |
| B Sourcing Method | Five-step method box | Keep (this annex is the supporting detail) |

### 3.4 Not in this round

| Team suggestion | Why not now |
|---|---|
| Info icons and tooltips for definitions on every page | Fiddly to add on 10 pages and test on deadline day. Definitions already sit on Data Notes and Annex B. Can be added later page by page |
| Home or Reset Filters button | Needs bookmarks on every page; low value for the evaluator |
| Standardise fonts, colours, slicer positions | Already driven by one theme and one page frame. Fix only what the review below turns up |
| Change any chart, measure logic or number | Out of scope. The analysis stays exactly as it is |

## 4. Effort and order of work

| Step | Who | Time |
|---|---|---|
| 1. Team agrees the Takeaway lines (section 3.2) and layout option A or B | Team | 15 min |
| 2. Add the 10 Takeaway measures; edit the bottom row on 10 pages; apply the cuts in 3.3 (Power BI closed) | Claude | about 1 hour |
| 3. Open, refresh, check every page; list fixes | Shreyaans | 30–45 min |
| 4. Fix round | Claude | 15–30 min |
| 5. Update `FEEDBACK_REVIEW.md` and `PROPOSAL_REVIEW.md`, re-save the standalone `.pbix`, commit | Claude, Shreyaans | 20 min |

Total: about 2.5–3 hours with option A; add about an hour for option B.

## 5. Risks and safeguards

- **Deadline day.** The committed version is complete and can be submitted as is. Each step above is committed separately, so any step can be dropped.
- **Layout breakage.** Option A changes only the bottom band and text; charts do not move.
- **Lost evidence.** Before deleting any Observation or Insight text, check that its number appears on a card or chart on the same page. If not, it goes into the Takeaway line.
- **Infographic.** Not affected. It uses the same numbers and is built separately.

## 6. Review checklist (per page, after the change)

- [ ] The main point is clear within 5–10 seconds, from the headline and the Takeaway alone
- [ ] No sentence repeats the headline or a KPI card
- [ ] Takeaway fits on one line (two at most) and changes with the vegetable buttons where it should
- [ ] No gap or overlap where the old boxes were
- [ ] Every definition removed from the page is still on Data Notes or Annex B
- [ ] Sidebar, slicers and chart positions unchanged
