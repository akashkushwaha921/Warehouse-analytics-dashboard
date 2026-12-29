"""Filtered Excel, PDF and CSV reports."""
from io import BytesIO
from xml.sax.saxutils import escape
import pandas as pd
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle
from .analytics import group, products, summary


def safe(df):
    """Stop spreadsheet apps from running text cells as formulas."""
    df = df.copy()
    for c in df.columns:
        if not pd.api.types.is_numeric_dtype(df[c]):
            df[c] = df[c].map(lambda v: "'" + v if str(v).startswith(("=", "+", "-", "@")) else v)
    return df


def excel(f):
    out = BytesIO()
    with pd.ExcelWriter(out, engine="openpyxl") as xl:
        sheets = {
            "KPIs": pd.DataFrame(summary(f)["kpis"].items(), columns=["KPI", "Value"]),
            "Monthly": group(f, "ym", "ym"), "Item Types": group(f, "item_type"),
            "Suppliers": group(f, "supplier"), "Top 1000 Products": products(f).head(1000),
        }
        for name, df in sheets.items():
            safe(df).round(2).to_excel(xl, sheet_name=name, index=False)
            ws = xl.sheets[name]
            ws.freeze_panes = "A2"
            for col in "ABCDEFGH":
                ws.column_dimensions[col].width = 26
    return out.getvalue()


def pdf(f):
    out, st = BytesIO(), getSampleStyleSheet()
    used = ", ".join(f"{k}: {v}" for k, v in f.items() if v) or "All data"
    s = summary(f)

    def table(rows):
        t = Table(rows, repeatRows=1, hAlign="LEFT")
        t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), .4, colors.grey),
                               ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#d6e6ee"))]))
        return t

    story = [Paragraph("Sales Report", st["Title"]), Paragraph("Filters: " + escape(used), st["Normal"]),
             Spacer(1, 12), table([["KPI", "Value"]] + [[k, f"{v:,.2f}"] for k, v in s["kpis"].items()])]
    for title, key, col in [("Top suppliers", "suppliers", "supplier"), ("Item types", "types", "item_type"),
                            ("Monthly trend", "monthly", "ym")]:
        story += [Paragraph(title, st["Heading2"]), table([["Name", "Retail", "Warehouse", "Total"]] + [
            [str(r[col])[:40], f"{r['retail']:,.0f}", f"{r['warehouse']:,.0f}", f"{r['total']:,.0f}"]
            for r in s[key]])]
    SimpleDocTemplate(out).build(story)
    return out.getvalue()


def csv(f):
    return safe(products(f)).to_csv(index=False).encode("utf-8-sig")
