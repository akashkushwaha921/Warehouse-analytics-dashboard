import pytest
from app import db
from app.server import app

CSV = ("YEAR,MONTH,SUPPLIER,ITEM CODE,ITEM DESCRIPTION,ITEM TYPE,RETAIL SALES,RETAIL TRANSFERS,WAREHOUSE SALES\n"
       '2026,1,ACME,1,TEST BEER,BEER,10,10,"1,000"\n2026,2,ACME,2,TEST WINE,WINE,5,4,0\n')


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(db, "DB", tmp_path / "t.db")
    src = tmp_path / "s.csv"
    src.write_text(CSV)
    db.load_csv(src)
    return app.test_client()


def test_kpis(client):
    k = client.get("/api/summary").get_json()["kpis"]
    assert k["Total Sales"] == 1015 and k["Months"] == 2


def test_filters_and_reports(client):
    assert client.get("/api/products?item_type=WINE").get_json()["total"] == 1
    assert client.get("/api/summary?supplier=NOBODY").status_code == 200
    for kind in ("pdf", "excel", "csv"):
        assert client.get(f"/api/report/{kind}").status_code == 200


def test_upload_needs_header(client):
    assert client.post("/api/upload").status_code == 403
