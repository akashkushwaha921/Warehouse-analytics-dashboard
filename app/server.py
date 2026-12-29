"""Flask backend: REST API and GUI."""
import os
import tempfile
from io import BytesIO
from flask import Flask, jsonify, request, send_file
from . import analytics, db, reports

app = Flask(__name__, static_folder="static")
app.config["MAX_CONTENT_LENGTH"] = 100 * 1024 * 1024
app.config["TRUSTED_HOSTS"] = ["127.0.0.1", "localhost"]


def filters():
    f = {k: request.args.get(k, "").strip() for k in ("year", "item_type", "supplier", "search")}
    if f["year"] and not f["year"].isdigit():
        f["year"] = ""
    return f


@app.get("/")
def home():
    return app.send_static_file("index.html")


@app.get("/api/filters")
def options():
    return jsonify({c: db.query(f"SELECT DISTINCT {c} v FROM sales ORDER BY 1").v.tolist()
                    for c in ("year", "item_type", "supplier")})


@app.get("/api/summary")
def summary():
    return jsonify(analytics.summary(filters()))


@app.get("/api/products")
def product_list():
    df = analytics.products(filters())
    page = max(request.args.get("page", 1, type=int), 1)
    return jsonify(total=len(df), rows=df.iloc[(page - 1) * 25: page * 25].to_dict("records"))


@app.get("/api/quality")
def quality():
    q = db.query("""SELECT COUNT(*) 'Rows', COUNT(DISTINCT ym) 'Months available',
        SUM(supplier='UNKNOWN') 'Blank suppliers', SUM(item_type='UNKNOWN') 'Blank item types',
        SUM(retail_sales<0 OR warehouse_sales<0 OR retail_transfers<0) 'Rows with negatives' FROM sales""")
    months = db.query("SELECT DISTINCT ym FROM sales ORDER BY ym").ym.tolist()
    return jsonify(checks=q.to_dict("records")[0], months=months)


@app.get("/api/report/<kind>")
def report(kind):
    makers = {"excel": (reports.excel, "xlsx"), "pdf": (reports.pdf, "pdf"), "csv": (reports.csv, "csv")}
    if kind not in makers:
        return jsonify(error="Unknown report type"), 404
    make, ext = makers[kind]
    return send_file(BytesIO(make(filters())), as_attachment=True, download_name=f"sales_report.{ext}")


@app.post("/api/upload")
def upload():
    # The custom header blocks other websites from posting to this local app.
    if request.headers.get("X-App") != "warehouse":
        return jsonify(error="Forbidden"), 403
    file = request.files.get("file")
    if not file or not file.filename.lower().endswith(".csv"):
        return jsonify(error="Choose a .csv file"), 400
    fd, path = tempfile.mkstemp(suffix=".csv")
    os.close(fd)
    try:
        file.save(path)
        return jsonify(rows=db.load_csv(path))
    except (ValueError, KeyError) as e:
        return jsonify(error=str(e)), 400
    finally:
        os.remove(path)
