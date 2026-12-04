# Insights Report — E-Commerce Sales, 2025

*All figures below are computed by `run_analysis.py` from the project's
synthetic dataset (4,561 orders, generated with a fixed seed — see the
README's disclaimer). Nothing here is estimated or rounded into a story;
every number can be reproduced from `examples/kpi_summary.json` and the
SQL in `queries/`.*

## The year in one paragraph
The store took **$466,396.71 across 4,561 orders** from **2,389 buying
customers**, at an **average order value of $102.26** and 5,796 units sold.
It is really two businesses in one: an **Electronics store** (54.6% of
revenue) with a small general store attached — and a **holiday business**,
with Q4 alone contributing **31.6% of the year's revenue**.

## 1. Seasonality is the business
December was the biggest month at **$56,526.42 (542 orders)** and November
second at **$51,497.16**; February was the slowest at **$29,712.10** —
December revenue is **1.9x February's**. AOV barely moves across the year
($97.42 in February vs $104.29 in December), so the holiday peak is a
*volume* story, not a basket-size story: marketing and inventory should be
planned around order throughput in November–December, not around bigger
baskets.

![Monthly revenue](charts/monthly_revenue.png)

## 2. Electronics carries the store — concentration risk included
Electronics produced **$254,788.41 (54.6% of revenue)** at a **$239.46
AOV**, roughly 3.6x the AOV of Home & Kitchen ($66.19). The next categories
— Apparel ($64,528.72, 13.8%) and Fitness ($62,716.22, 13.4%) — are close to
each other and far behind. The top 3 products are all Electronics:
**Wireless Earbuds ($61,642.83 — 13.2% of *all* revenue on its own)**,
LED Desk Lamp ($55,393.74) and Webcam ($49,648.14). One product driving an
eighth of revenue is a strength and a fragility: a stock-out or a strong
competitor for Wireless Earbuds is the single biggest revenue risk in
this catalogue.

![Revenue by category](charts/category_revenue.png)

## 3. A small loyal core pays for a lot of the year
**44.4% of buyers (1,060 of 2,389) bought more than once.** Segmentation
(RFM-lite) shows where the money actually sits:

| Tier | Customers | Revenue | Share | Avg spend |
|---|---|---|---|---|
| Champions | 153 | $103,222.05 | 22.1% | $674.65 |
| Loyal | 341 | $110,934.50 | 23.8% | $325.32 |
| Promising | 399 | $87,287.81 | 18.7% | $218.77 |
| At Risk | 167 | $34,891.32 | 7.5% | $208.93 |
| One-time | 963 | $90,208.01 | 19.3% | $93.67 |
| Lost | 366 | $39,853.02 | 8.5% | $108.89 |

**Champions + Loyal are 20.7% of buyers but 45.9% of revenue.** Meanwhile
963 one-time buyers (40.3% of buyers) contributed 19.3% — the biggest
single lever in this business is converting one-time buyers into second
purchases, not acquiring more first-time buyers.

![Revenue share by segment](charts/segment_revenue_share.png)

## 4. The quiet problem: 533 customers drifting away
**167 At Risk** customers (repeat buyers, last order 150+ days ago) and
**366 Lost** one-time buyers from early in the year together represent
**$74,744.34 of historical spend** that has gone quiet. A win-back campaign
aimed at the At Risk tier — only 167 people, averaging $208.93 in past
spend — is the cheapest revenue action available: it needs a small,
targeted offer, not a site-wide discount (the average discount is already
5.0%).

## Recommendations
1. **Protect the peak:** staff and stock for ~1.9x February volume in
   December, with Wireless Earbuds inventory treated as critical.
2. **Second-purchase programme:** target the 963 one-time buyers with a
   time-boxed second-order incentive; even a 10% conversion adds roughly
   96 repeat buyers at Loyal-tier spend patterns.
3. **Win back At Risk first:** 167 customers, $208.93 average past spend —
   personalised outreach before any broad discounting.
4. **De-risk concentration:** grow the Apparel/Fitness mid-tier (already
   ~$63–65k each) rather than adding more Electronics SKUs, to bring the
   top category's share down from 54.6% over time.

## Method & limits
Synthetic data with deliberately planted patterns (holiday seasonality, a
loyal core, category concentration); RFM tiers are rule-based ("RFM-lite"),
not quintile-scored; revenue is net of the recorded discount. See
`docs/architecture.md` for the full method.
