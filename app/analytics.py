"""KPIs and analysis tables."""
from .db import query, where

SUMS = ("SUM(retail_sales) retail, SUM(warehouse_sales) warehouse, SUM(retail_transfers) transfers, "
        "SUM(retail_sales+warehouse_sales) total")


def group(f, col, order="total DESC"):
    w, a = where(f)
    return query(f"SELECT {col}, {SUMS} FROM sales{w} GROUP BY {col} ORDER BY {order}", a)


def products(f):
    w, a = where(f)
    df = query(f"SELECT item_code, MAX(item_description) item, MAX(item_type) type, {SUMS} "
               f"FROM sales{w} GROUP BY item_code ORDER BY total DESC", a)
    pos = df.total.astype(float).clip(lower=0)
    share = pos.cumsum() / (pos.sum() or 1)
    df["abc"] = "C"
    df.loc[(share <= .95) & (pos > 0), "abc"] = "B"
    df.loc[(share <= .80) & (pos > 0), "abc"] = "A"
    return df


def summary(f):
    w, a = where(f)
    t = query(f"SELECT {SUMS}, COUNT(DISTINCT ym) months, COUNT(DISTINCT item_code) skus, "
              f"COUNT(DISTINCT supplier) suppliers FROM sales{w}", a).iloc[0].fillna(0)
    sup = group(f, "supplier")
    total = float(t.total)
    kpis = {
        "Total Sales": total, "Retail Sales": t.retail, "Warehouse Sales": t.warehouse,
        "Retail Transfers": t.transfers, "Avg Monthly Sales": total / t.months if t.months else 0,
        "Warehouse Share %": t.warehouse / total * 100 if total else 0,
        "Transfer/Retail Ratio": t.transfers / t.retail if t.retail else 0,
        "Top 10 Supplier Share %": sup.total.head(10).sum() / total * 100 if total else 0,
        "Active SKUs": t.skus, "Active Suppliers": t.suppliers, "Months": t.months,
    }
    return {
        "kpis": {k: round(float(v), 2) for k, v in kpis.items()},
        "monthly": group(f, "ym", "ym").to_dict("records"),
        "types": group(f, "item_type").to_dict("records"),
        "suppliers": sup.head(10).to_dict("records"),
    }
