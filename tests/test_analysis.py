"""Tests for the e-commerce analysis: data, KPIs, segmentation, charts.

Run:  python tests/test_analysis.py   (exits non-zero on failure)
"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from sales_analysis.generate_data import generate
from sales_analysis.store import build_store
from sales_analysis.kpis import compute_kpis
from sales_analysis.segmentation import segment_customers
from sales_analysis.charts import make_charts

BASE = os.path.join(os.path.dirname(__file__), "..")


def main():
    with tempfile.TemporaryDirectory() as tmp:
        raw = os.path.join(tmp, "raw")
        db = os.path.join(tmp, "sales.db")
        counts = generate(raw)
        assert counts["customers"] == 4000 and counts["products"] == 60
        assert counts["orders"] > 4000, counts
        build_store(raw, db)

        kpis = compute_kpis(db, os.path.join(BASE, "queries"))
        k = kpis["kpi_summary"]
        assert k["orders"] == counts["orders"]
        assert k["total_revenue"] > 0
        assert 20 < k["avg_order_value"] < 250, k  # believable AOV band
        assert 0 < kpis["repeat_customer_rate"] < 1
        months = kpis["monthly_trends"]
        assert len(months) == 12
        # planted seasonality: December revenue beats January revenue
        assert months[-1]["revenue"] > months[0]["revenue"]
        assert kpis["peak_month"]["month"] in ("2025-11", "2025-12")
        cats = kpis["category_performance"]
        assert len(cats) == 6
        assert abs(sum(c["revenue_share_pct"] for c in cats) - 100) < 1.0
        assert len(kpis["top_products"]) == 10

        customers, summary = segment_customers(db)
        assert sum(s["customers"] for s in summary) == k["buying_customers"]
        assert abs(sum(s["revenue_share_pct"] for s in summary) - 100) < 1.5
        tiers = {s["tier"] for s in summary}
        assert "Champions" in tiers and "One-time" in tiers, tiers
        for c in customers:
            assert c["frequency"] >= 1 and c["monetary"] > 0 and c["recency_days"] >= 0

        chart_dir = os.path.join(tmp, "charts")
        paths = make_charts(kpis, summary, chart_dir)
        assert len(paths) >= 3 and all(os.path.getsize(p) > 1000 for p in paths)

    print("ALL TESTS PASSED")


if __name__ == "__main__":
    main()
