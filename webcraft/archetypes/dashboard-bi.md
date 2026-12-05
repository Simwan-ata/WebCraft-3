# Dashboards and BI applications

## Focus
Decisions, metric definitions, data quality, chart choice, comparisons, filters, drill-down, trust. Procedure: `workflows/build.md`. Delivery as a single file: `domains/delivery-offline.md`. Persian/RTL numbers, dates and charts: `domains/persian-rtl.md`.

## Key questions (one at a time; use assumptions when the data is supplied)
- Which decisions will this support, and who makes them?
- What is each metric's formula, source, grain, refresh and owner?
- Which comparisons matter (period, target, peer, budget vs actual)?
- How trustworthy is the data, and who signs off on it?

## Metric definition card (required for every KPI)
Name - business question - formula - numerator/denominator - unit (Rial/Toman/%/count) - grain (daily/monthly/project) - source field(s) - filters/exclusions - time basis (Jalali month? fiscal year start?) - owner - known caveats - good/bad direction and thresholds - last-reconciled date.

## Chart selection
| Question | Prefer | Avoid |
|---|---|---|
| Compare categories | Sorted horizontal bars | 3D, pie with > 5 slices |
| Change over time | Line (or columns for few periods) | Stacked areas with many series |
| Part-to-whole | Stacked bar / single treemap; pie only for 2-4 slices | Donuts with tiny slices |
| Distribution | Histogram, box plot | Averages alone |
| Relationship | Scatter (+ labels for outliers) | Dual axes unless clearly labelled |
| Target vs actual | Bullet chart, bar with target marker | Speedometer gauges |
| Detail lookup | Table with sort/search/export | Chart where exact values matter |
| Status across many items | Small multiples / heatmap with labels | Colour-only traffic lights |

## Layout hierarchy
Summary KPIs (<= 6, with target and trend) -> comparisons -> detail table -> definitions/notes. Filters visible with active state shown; every chart has title, unit, period and source; empty/loading/error/stale-data states; "data as of" stamp.

## Performance management specifics (BSC, project control)
Show perspective -> objective -> KPI -> initiative traceability; actual vs target with variance and RAG **plus** a non-colour indicator (icon/label); trend over at least the last N periods; ownership per KPI; explicit handling of KPIs with no data (not zero). EVM-style project control: define PV/EV/AC sources, CPI/SPI formulas and baseline version before charting.

## Pitfalls
Charts before questions; undefined or inconsistent metrics; mixing Rial and Toman; averages of averages; percentages without base; decorative colour; unverified calculations (always reconcile against source and record the check); presenting a partial period as complete.
