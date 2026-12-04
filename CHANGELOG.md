# Changelog

All notable changes to this project are documented here.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/).

## [1.0.0] - 2026-12-03

Initial release.

### Added
- Synthetic e-commerce dataset generator (`sales_analysis/generate_data.py`)
  with a fixed seed: 4,000 fictional customers, 60 products in 6 categories,
  and 4,561 orders across 2025 with planted seasonality (holiday peak,
  January/February dip) and a loyal repeat-buyer core.
- SQLite analysis store (`sales_analysis/store.py`) for customers, products
  and orders.
- KPI computation from named SQL queries under `queries/` (headline KPIs,
  monthly trends, top products, category performance) via
  `sales_analysis/kpis.py`, including repeat-customer rate and Q4 revenue
  share.
- RFM-lite customer segmentation (`sales_analysis/segmentation.py`):
  Champions / Loyal / Promising / At Risk / One-time / Lost tiers from
  recency, frequency and monetary rules.
- Charts (`sales_analysis/charts.py`): monthly revenue, category revenue,
  and segment revenue-share PNGs generated from the computed data
  (matplotlib, with a pure-Python SVG fallback).
- Written insights report (`analysis/insights_report.md`) quoting only the
  figures the code actually produced.
- Exports under `examples/` (KPI summary JSON, sample segment rows), tests
  (`tests/test_analysis.py`), architecture notes under `docs/`, and a GitHub
  Actions CI workflow.
