"""Generate a realistic synthetic e-commerce dataset for calendar 2025.

Fixed seed, invented customers/products, and deliberately planted patterns
the analysis is supposed to find: a November/December holiday peak, a
January dip, a small group of loyal repeat customers who order far more
often than everyone else, and two categories that carry the revenue.
Clearly synthetic — it imitates the *shape* of a real store's data, it is
not any store's data.
"""
import csv
import os
import random
from datetime import date, timedelta

SEED = 20251225
YEAR = 2025

CATEGORIES = [
    # (category, #products, price range, popularity weight)
    ("Electronics", 10, (20, 320), 1.25),
    ("Home & Kitchen", 10, (12, 150), 1.10),
    ("Apparel", 10, (18, 110), 1.00),
    ("Fitness", 10, (12, 160), 0.85),
    ("Beauty", 10, (8, 70), 0.80),
    ("Books", 10, (8, 40), 0.60),
]
PRODUCT_WORDS = {
    "Electronics": ["Wireless Earbuds", "USB-C Hub", "Bluetooth Speaker", "Webcam",
                    "Mechanical Keyboard", "Smart Plug", "Phone Stand", "HDMI Cable",
                    "Portable Charger", "LED Desk Lamp"],
    "Home & Kitchen": ["Air Fryer", "Knife Set", "Espresso Maker", "Storage Bins",
                       "Nonstick Pan", "Electric Kettle", "Cutting Board", "Food Scale",
                       "Vacuum Flask", "Spice Rack"],
    "Apparel": ["Hoodie", "Running Shoes", "Denim Jacket", "Yoga Leggings",
                "Cotton T-Shirt", "Winter Scarf", "Baseball Cap", "Chino Pants",
                "Puffer Vest", "Wool Socks 3-Pack"],
    "Fitness": ["Resistance Bands", "Yoga Mat", "Dumbbell Pair", "Foam Roller",
                "Jump Rope", "Water Bottle", "Gym Duffel", "Massage Gun",
                "Pull-Up Bar", "Ankle Weights"],
    "Beauty": ["Vitamin C Serum", "Moisturiser", "Lip Balm Set", "Hair Oil",
               "Face Mask Pack", "Nail Kit", "Body Lotion", "Clay Cleanser",
               "Sunscreen SPF50", "Bath Salts"],
    "Books": ["Data Engineering Handbook", "Python in Practice", "The Silent Patient",
              "Atomic Habits", "Deep Work", "Sapiens", "The Alchemist",
              "Clean Code", "Thinking Fast and Slow", "Project Hail Mary"],
}
# Seasonal order-volume weight per month: Jan dip, Nov/Dec holiday peak.
MONTH_WEIGHTS = [0.78, 0.82, 0.90, 0.94, 0.98, 1.00, 0.96, 0.97, 1.02, 1.08, 1.28, 1.42]
FIRST = ["Ava", "Liam", "Priya", "Noah", "Mei", "Omar", "Sofia", "Ethan", "Ananya",
         "Lucas", "Fatima", "Mason", "Isabella", "Arjun", "Mia", "James", "Layla",
         "Henry", "Zoe", "Ravi", "Ella", "David", "Nina", "Carlos", "Grace"]
LAST = ["Sharma", "Johnson", "Patel", "Garcia", "Kim", "Nguyen", "Brown", "Khan",
        "Lee", "Martinez", "Singh", "Davis", "Chen", "Ali", "Wilson", "Kaur",
        "Lopez", "Taylor", "Rao", "Anderson"]


def generate(out_dir, n_customers=4000, base_orders_per_month=380):
    rng = random.Random(SEED)
    os.makedirs(out_dir, exist_ok=True)

    products, pid = [], 100
    for cat, _n, (lo, hi), cat_w in CATEGORIES:
        for name in PRODUCT_WORDS[cat]:
            pid += 1
            products.append({
                "product_id": pid, "product_name": name, "category": cat,
                "base_price": round(rng.uniform(lo, hi), 2),
                "popularity": round(cat_w * rng.betavariate(2, 4) * 2, 4),
            })

    customers = []
    for cid in range(1, n_customers + 1):
        # ~10% "loyal" customers order several times more often than the
        # rest — a real repeat-buyer core, without making repeat purchases
        # the norm (most customers still buy only once or twice).
        loyal = rng.random() < 0.10
        customers.append({
            "customer_id": cid,
            "full_name": f"{rng.choice(FIRST)} {rng.choice(LAST)}",
            "signup_month": rng.randint(1, 12),
            "weight": 5.0 if loyal else 1.0,
        })

    orders, oid = [], 100000
    cust_weights = [c["weight"] for c in customers]
    prod_weights = [p["popularity"] for p in products]
    for month in range(1, 13):
        n_orders = int(base_orders_per_month * MONTH_WEIGHTS[month - 1]
                       * rng.uniform(0.95, 1.05))
        days_in_month = (date(YEAR, month % 12 + 1, 1) - date(YEAR, month, 1)).days \
            if month < 12 else 31
        for _ in range(n_orders):
            oid += 1
            cust = rng.choices(customers, weights=cust_weights)[0]
            prod = rng.choices(products, weights=prod_weights)[0]
            qty = rng.choices([1, 2, 3], weights=[0.78, 0.17, 0.05])[0]
            price = round(prod["base_price"] * rng.uniform(0.92, 1.08), 2)
            discount = rng.choice([0, 0, 0, 0.05, 0.10, 0.15])
            revenue = round(qty * price * (1 - discount), 2)
            orders.append({
                "order_id": oid,
                "customer_id": cust["customer_id"],
                "product_id": prod["product_id"],
                "order_date": (date(YEAR, month, 1)
                               + timedelta(days=rng.randint(0, days_in_month - 1))).isoformat(),
                "quantity": qty,
                "unit_price": price,
                "discount_pct": discount,
                "revenue": revenue,
            })

    _write(os.path.join(out_dir, "customers.csv"), customers,
           ["customer_id", "full_name", "signup_month", "weight"])
    _write(os.path.join(out_dir, "products.csv"), products,
           ["product_id", "product_name", "category", "base_price", "popularity"])
    _write(os.path.join(out_dir, "orders.csv"), orders,
           ["order_id", "customer_id", "product_id", "order_date", "quantity",
            "unit_price", "discount_pct", "revenue"])
    return {"customers": len(customers), "products": len(products), "orders": len(orders)}


def _write(path, rows, fields):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    print(generate(os.path.join(os.path.dirname(__file__), "..", "data", "raw")))
