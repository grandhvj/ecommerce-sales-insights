"""Entry point: generate -> load -> KPIs -> segmentation -> charts -> exports.

    python run_analysis.py

All data is synthetic (generated locally with a fixed seed). The written
insights report (analysis/insights_report.md) is generated separately from
the numbers this script produces, so every figure in it is traceable.
"""
import csv
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sales_analysis.generate_data import generate
from sales_analysis.store import build_store
from sales_analysis.kpis import compute_kpis
from sales_analysis.segmentation import segment_customers
from sales_analysis.charts import make_charts

BASE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(BASE, "data", "raw")
DB = os.path.join(BASE, "data", "sales.db")
QUERIES = os.path.join(BASE, "queries")
OUT = os.path.join(BASE, "output")
EXAMPLES = os.path.join(BASE, "examples")
CHARTS = os.path.join(BASE, "analysis", "charts")


def main():
    counts = generate(RAW)
    print(f"[1/5] Generated synthetic dataset: {counts}")
    store_counts = build_store(RAW, DB)
    print(f"[2/5] Loaded analysis store: {store_counts}")

    kpis = compute_kpis(DB, QUERIES)
    customers, segment_summary = segment_customers(DB)
    kpis["segments"] = segment_summary
    print(f"[3/5] KPIs: revenue ${kpis['kpi_summary']['total_revenue']:,.2f} | "
          f"AOV ${kpis['kpi_summary']['avg_order_value']} | "
          f"repeat rate {kpis['repeat_customer_rate']:.1%}")
    print(f"[4/5] Segments: {[(s['tier'], s['customers']) for s in segment_summary]}")

    chart_paths = make_charts(kpis, segment_summary, CHARTS)
    print(f"[5/5] Charts written: {[os.path.basename(p) for p in chart_paths]}")

    os.makedirs(OUT, exist_ok=True)
    os.makedirs(EXAMPLES, exist_ok=True)
    for dest in (os.path.join(OUT, "kpi_summary.json"),
                 os.path.join(EXAMPLES, "kpi_summary.json")):
        with open(dest, "w", encoding="utf-8") as fh:
            json.dump(kpis, fh, indent=2)

    sample = sorted(customers, key=lambda c: -c["monetary"])[:15]
    for dest in (os.path.join(OUT, "customer_segments.csv"),
                 os.path.join(EXAMPLES, "sample_segments.csv")):
        with open(dest, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=["customer_id", "full_name",
                                               "recency_days", "frequency",
                                               "monetary", "tier"])
            w.writeheader()
            w.writerows(sample if "examples" in dest else customers)
    return kpis


if __name__ == "__main__":
    main()
