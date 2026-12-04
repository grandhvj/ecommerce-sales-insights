"""Load the raw synthetic CSVs into a small SQLite analysis store."""
import csv
import os
import sqlite3

SCHEMA = """
CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY, full_name TEXT, signup_month INTEGER);
CREATE TABLE products (
    product_id INTEGER PRIMARY KEY, product_name TEXT, category TEXT,
    base_price REAL);
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY, customer_id INTEGER REFERENCES customers,
    product_id INTEGER REFERENCES products, order_date TEXT,
    quantity INTEGER, unit_price REAL, discount_pct REAL, revenue REAL);
CREATE INDEX idx_orders_date ON orders(order_date);
CREATE INDEX idx_orders_customer ON orders(customer_id);
"""


def _read(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def build_store(raw_dir, db_path):
    if os.path.exists(db_path):
        os.remove(db_path)
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.executescript(SCHEMA)
    for c in _read(os.path.join(raw_dir, "customers.csv")):
        conn.execute("INSERT INTO customers VALUES (?,?,?)",
                     (int(c["customer_id"]), c["full_name"], int(c["signup_month"])))
    for p in _read(os.path.join(raw_dir, "products.csv")):
        conn.execute("INSERT INTO products VALUES (?,?,?,?)",
                     (int(p["product_id"]), p["product_name"], p["category"],
                      float(p["base_price"])))
    for o in _read(os.path.join(raw_dir, "orders.csv")):
        conn.execute("INSERT INTO orders VALUES (?,?,?,?,?,?,?,?)",
                     (int(o["order_id"]), int(o["customer_id"]), int(o["product_id"]),
                      o["order_date"], int(o["quantity"]), float(o["unit_price"]),
                      float(o["discount_pct"]), float(o["revenue"])))
    conn.commit()
    counts = {t: conn.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
              for t in ("customers", "products", "orders")}
    conn.close()
    return counts
