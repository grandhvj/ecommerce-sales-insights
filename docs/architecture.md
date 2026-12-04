# Architecture — E-Commerce Sales Insights

## Design goals
1. **Analyst workflow, end to end** — raw orders in, decisions out: KPIs,
   trends, segments, charts, and a written report, in one runnable pipeline.
2. **Every number traceable** — each figure in the insights report comes
   from a named SQL file in `queries/` or from the segmentation module, and
   can be reproduced by re-running `run_analysis.py`.
3. **Honest data** — the dataset is synthetic and labelled as such
   everywhere. Its patterns (seasonality, a loyal core, category
   concentration) are planted deliberately so the analysis has something
   real to find — and the report only claims what the code computed.

## Data flow
```
generate_data.py -> data/raw/*.csv       (synthetic customers/products/orders)
store.py         -> data/sales.db        (SQLite analysis store)
kpis.py          -> queries/*.sql        (KPIs, trends, top products, categories)
segmentation.py  -> RFM-lite tiers       (per-customer R/F/M + rule-based tier)
charts.py        -> analysis/charts/*.png
run_analysis.py  -> output/ + examples/  (kpi_summary.json, segments CSV)
```

## Decisions and trade-offs
- **SQL first, Python second:** aggregations live in named `.sql` files —
  the same queries an analyst would run in a BI tool — while Python handles
  orchestration, segmentation rules, and charting.
- **RFM-lite instead of full RFM quintiles:** rule-based tiers
  (Champions = 5+ orders and 2x median spend, etc.) are explainable to a
  stakeholder in one sentence each. Quintile scoring is more standard in
  large CRM teams; it is on the roadmap.
- **Charts are data products, not screenshots:** they are regenerated from
  the computed KPIs on every run (matplotlib, with a pure-Python SVG
  fallback), so they can never drift from the numbers in the report.
- **SQLite store:** one file, zero setup, and the SQL is portable to any
  warehouse dialect with minimal changes.

## Reading the results
Start with `analysis/insights_report.md` for the story, then
`examples/kpi_summary.json` for the full metric set and
`examples/sample_segments.csv` for what the segment output looks like at
row level.
