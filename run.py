import threading
import webbrowser
from app import db
from app.server import app

if __name__ == "__main__":
    if not db.DB.exists():
        print("First run: building database, please wait...")
        print(db.load_csv(db.SEED), "rows loaded")
    url = "http://127.0.0.1:5000"
    print("Open", url, "(Ctrl+C to stop)")
    threading.Timer(1, webbrowser.open, [url]).start()
    app.run(host="127.0.0.1", port=5000)
