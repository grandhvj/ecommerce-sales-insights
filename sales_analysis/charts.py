"""Charts from the real computed data (matplotlib, Agg backend).

Falls back to hand-built SVG if matplotlib is ever unavailable, so the
pipeline never depends on a plotting library to finish.
"""
import os

COLORS = ["#2563eb", "#16a34a", "#f59e0b", "#dc2626", "#7c3aed", "#0891b2"]


def make_charts(kpis, segment_summary, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    months = kpis["monthly_trends"]
    cats = kpis["category_performance"]
    try:
        paths = _matplotlib_charts(months, cats, segment_summary, out_dir)
    except ImportError:
        paths = _svg_charts(months, cats, segment_summary, out_dir)
    return paths


def _matplotlib_charts(months, cats, segments, out_dir):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    paths = []
    # 1 — monthly revenue trend
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.plot([m["month"] for m in months], [m["revenue"] for m in months],
            marker="o", color=COLORS[0], linewidth=2)
    ax.set_title("Monthly revenue — 2025 (synthetic data)")
    ax.set_ylabel("Revenue ($)")
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    fig.tight_layout()
    p = os.path.join(out_dir, "monthly_revenue.png")
    fig.savefig(p, dpi=130)
    plt.close(fig)
    paths.append(p)

    # 2 — revenue by category
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.bar([c["category"] for c in cats], [c["revenue"] for c in cats],
           color=COLORS[:len(cats)])
    ax.set_title("Revenue by category — 2025")
    ax.set_ylabel("Revenue ($)")
    plt.setp(ax.get_xticklabels(), rotation=20, ha="right")
    fig.tight_layout()
    p = os.path.join(out_dir, "category_revenue.png")
    fig.savefig(p, dpi=130)
    plt.close(fig)
    paths.append(p)

    # 3 — revenue share by customer segment
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.barh([s["tier"] for s in segments][::-1],
            [s["revenue_share_pct"] for s in segments][::-1],
            color=COLORS[:len(segments)])
    ax.set_title("Revenue share by customer segment (%)")
    ax.set_xlabel("Share of revenue (%)")
    fig.tight_layout()
    p = os.path.join(out_dir, "segment_revenue_share.png")
    fig.savefig(p, dpi=130)
    plt.close(fig)
    paths.append(p)
    return paths


def _svg_bar(path, title, labels, values, color_offset=0):
    w, h, base, top = 880, 420, 360, 60
    vmax = max(values) or 1
    bw = (w - 80) / len(values)
    bars = []
    for i, (lab, val) in enumerate(zip(labels, values)):
        bh = (base - top) * val / vmax
        x = 50 + i * bw
        bars.append(
            f'<rect x="{x:.0f}" y="{base - bh:.0f}" width="{bw * 0.7:.0f}" '
            f'height="{bh:.0f}" fill="{COLORS[(i + color_offset) % len(COLORS)]}"/>'
            f'<text x="{x + bw * 0.35:.0f}" y="{base + 18}" font-size="12" '
            f'text-anchor="middle">{lab}</text>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">'
           f'<text x="{w // 2}" y="30" font-size="18" text-anchor="middle">{title}</text>'
           + "".join(bars) + "</svg>")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(svg)
    return path


def _svg_charts(months, cats, segments, out_dir):
    return [
        _svg_bar(os.path.join(out_dir, "monthly_revenue.svg"),
                 "Monthly revenue 2025 (synthetic)",
                 [m["month"][5:] for m in months], [m["revenue"] for m in months]),
        _svg_bar(os.path.join(out_dir, "category_revenue.svg"),
                 "Revenue by category",
                 [c["category"] for c in cats], [c["revenue"] for c in cats], 1),
        _svg_bar(os.path.join(out_dir, "segment_revenue_share.svg"),
                 "Revenue share by segment (%)",
                 [s["tier"] for s in segments],
                 [s["revenue_share_pct"] for s in segments], 2),
    ]
