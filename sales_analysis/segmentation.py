"""RFM-lite customer segmentation.

Every customer gets Recency (days since last order, from 2025-12-31),
Frequency (order count) and Monetary (total spend), then a plain-English
rule-based tier. Rules are deliberately simple and auditable — the point
of "lite" is that a stakeholder can read them, not that they are clever.
"""
import sqlite3
from datetime import date

REFERENCE_DATE = date(2025, 12, 31)

TIER_ORDER = ["Champions", "Loyal", "Promising", "At Risk", "One-time", "Lost"]


def _tier(recency, frequency, monetary, median_monetary):
    if frequency >= 5 and monetary >= 2 * median_monetary:
        return "Champions"
    if frequency >= 3:
        return "Loyal"
    if recency > 150 and frequency >= 2:
        return "At Risk"
    if frequency == 1 and recency > 240:
        return "Lost"
    if frequency == 1:
        return "One-time"
    return "Promising"


def segment_customers(db_path):
    conn = sqlite3.connect(db_path)
    rows = conn.execute(
        """SELECT c.customer_id, c.full_name, MAX(o.order_date),
                  COUNT(o.order_id), ROUND(SUM(o.revenue), 2)
           FROM customers c JOIN orders o ON o.customer_id = c.customer_id
           GROUP BY c.customer_id""").fetchall()
    conn.close()

    monetaries = sorted(r[4] for r in rows)
    median_monetary = monetaries[len(monetaries) // 2] if monetaries else 0

    customers = []
    for cid, name, last_order, freq, monetary in rows:
        last = date.fromisoformat(last_order)
        recency = (REFERENCE_DATE - last).days
        customers.append({
            "customer_id": cid, "full_name": name, "recency_days": recency,
            "frequency": freq, "monetary": monetary,
            "tier": _tier(recency, freq, monetary, median_monetary),
        })

    summary = []
    total_revenue = sum(c["monetary"] for c in customers) or 1
    for tier in TIER_ORDER:
        members = [c for c in customers if c["tier"] == tier]
        if not members:
            continue
        revenue = round(sum(c["monetary"] for c in members), 2)
        summary.append({
            "tier": tier, "customers": len(members), "revenue": revenue,
            "revenue_share_pct": round(100 * revenue / total_revenue, 1),
            "avg_monetary": round(revenue / len(members), 2),
        })
    return customers, summary
