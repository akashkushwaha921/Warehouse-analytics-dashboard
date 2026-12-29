"""Data layer: load a CSV into SQLite and run filtered queries."""
import sqlite3
from contextlib import closing
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "data" / "warehouse.db"
SEED = ROOT / "data" / "WAREHOUSE.csv.gz"
NUM = ["retail_sales", "retail_transfers", "warehouse_sales"]
TEXT = ["supplier", "item_code", "item_description", "item_type"]
NON_PRODUCT = ("DUNNAGE", "REF", "STR_SUPPLIES")


def load_csv(src):
    """Clean a CSV and replace the database. Raises ValueError on bad input."""
    df = pd.read_csv(src, dtype=str)
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    need = ["year", "month"] + TEXT + NUM
    missing = set(need) - set(df.columns)
    if missing:
        raise ValueError("Missing columns: " + ", ".join(sorted(missing)))
    if df.empty:
        raise ValueError("The file has no rows")
    df = df[need].copy()
    for c in NUM:
        df[c] = pd.to_numeric(df[c].str.replace(",", ""), errors="coerce").fillna(0)
    df["year"] = df.year.astype(int)
    df["month"] = df.month.astype(int)
    if not df.month.between(1, 12).all():
        raise ValueError("MONTH must be 1-12")
    for c in TEXT:
        df[c] = df[c].fillna("UNKNOWN").str.strip()
    df["ym"] = df.year.astype(str) + "-" + df.month.astype(str).str.zfill(2)
    with closing(sqlite3.connect(DB)) as con, con:
        df.to_sql("sales", con, if_exists="replace", index=False, chunksize=20000)
        con.execute("CREATE INDEX ix ON sales(year, item_type, supplier)")
    return len(df)


def query(sql, args=()):
    with closing(sqlite3.connect(DB)) as con:
        return pd.read_sql_query(sql, con, params=list(args))


def where(f):
    """Parameterised WHERE clause from request filters."""
    parts, args = ["item_type NOT IN (?,?,?)"], list(NON_PRODUCT)
    for col in ("year", "item_type", "supplier"):
        if f.get(col):
            parts.append(f"{col} = ?")
            args.append(int(f[col]) if col == "year" else f[col])
    if f.get("search"):
        parts.append("item_description LIKE ?")
        args.append(f"%{f['search']}%")
    return " WHERE " + " AND ".join(parts), args
