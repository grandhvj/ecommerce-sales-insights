"""KPI + trend computation, driven by the named SQL files in queries/."""
import os
import sqlite3

QUERY_FILES = ["kpi_summary.sql", "monthly_trends.sql",
               "top_products.sql", "category_performance.sql"]


def _run_file(conn, path):
    with open(path, encoding="utf-8") as fh:
        cur = conn.execute(fh.read())
    cols = [d[0] for d in cur.description]
    return [dict(zip(cols, row)) for row in cur.fetchall()]


def compute_kpis(db_path, queries_dir):
    conn = sqlite3.connect(db_path)
    out = {}
    for name in QUERY_FILES:
        rows = _run_file(conn, os.path.join(queries_dir, name))
        out[name.replace(".sql", "")] = rows[0] if name == "kpi_summary.sql" else rows

    total_customers = conn.execute("SELECT COUNT(*) FROM customers").fetchone()[0]
    repeat_buyers = conn.execute(
        """SELECT COUNT(*) FROM (SELECT customer_id FROM orders
           GROUP BY customer_id HAVING COUNT(*) >= 2)""").fetchone()[0]
    buying = out["kpi_summary"]["buying_customers"]
    out["repeat_customer_rate"] = round(repeat_buyers / buying, 4) if buying else 0
    out["repeat_buyers"] = repeat_buyers
    out["total_customers"] = total_customers
    months = out["monthly_trends"]
    out["peak_month"] = max(months, key=lambda m: m["revenue"])
    out["slowest_month"] = min(months, key=lambda m: m["revenue"])
    q4 = sum(m["revenue"] for m in months if m["month"] >= "2025-10")
    out["q4_revenue_share"] = round(q4 / out["kpi_summary"]["total_revenue"], 4)
    conn.close()
    return out
