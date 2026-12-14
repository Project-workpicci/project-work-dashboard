import csv
import io
import json
from threading import Thread
from urllib.request import urlopen

from app import DashboardHandler, ThreadingHTTPServer

with ThreadingHTTPServer(("127.0.0.1", 0), DashboardHandler) as server:
    worker = Thread(target=server.serve_forever)
    worker.start()
    base = f"http://127.0.0.1:{server.server_port}"
    try:
        with urlopen(base) as page:
            assert b'id="sku"' in page.read()
        with urlopen(base + "/risultati.json") as response:
            products = json.load(response)
        expected = {"A001": 84, "A002": 12, "A003": 185, "A004": 8}
        assert len(products) == 4
        assert {p["sku"]: p["ordine"] for p in products} == expected
        for product in products:
            assert len(product["storico"]) == 210
            assert len(product["previsione"]) == product["orizzonte"]
            assert product["ordine"] % int(product["confezione"]) == 0
        with urlopen(base + "/risultati.csv") as download:
            assert "attachment" in download.headers["Content-Disposition"]
            rows = csv.DictReader(io.StringIO(download.read().decode("utf-8-sig")))
            assert {row["sku"]: int(row["ordine"]) for row in rows} == expected
    finally:
        server.shutdown()
        worker.join()
print("Verifica superata: pagina, dati di quattro articoli e CSV.")
