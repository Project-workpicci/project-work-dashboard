import csv
import io
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from calcoli import calculate

FIELDS = ["sku", "descrizione", "metodo", "mae", "bias", "orizzonte", "domanda", "riserva",
          "obiettivo", "posizione", "fabbisogno", "confezione", "ordine"]

class DashboardHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            data = Path(__file__).with_name("dashboard.html").read_bytes()
            content_type = "text/html; charset=utf-8"
        elif self.path == "/risultati.json":
            data = json.dumps(calculate(), ensure_ascii=False).encode()
            content_type = "application/json; charset=utf-8"
        elif self.path == "/risultati.csv":
            output = io.StringIO()
            writer = csv.DictWriter(output, fieldnames=FIELDS, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(calculate())
            data = output.getvalue().encode("utf-8-sig")
            content_type = "text/csv; charset=utf-8"
        else:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        if self.path == "/risultati.csv":
            self.send_header("Content-Disposition", 'attachment; filename="risultati.csv"')
        self.end_headers()
        self.wfile.write(data)

if __name__ == "__main__":
    address = ("127.0.0.1", 8000)
    print("Dashboard disponibile su http://127.0.0.1:8000", flush=True)
    ThreadingHTTPServer(address, DashboardHandler).serve_forever()
