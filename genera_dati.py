import csv
from datetime import date, timedelta
from pathlib import Path
from random import Random

DATA = Path(__file__).parent / "dati"
START = date(2026, 1, 5)
PRODUCTS = [
    ("A001", "Cavo USB-C", 20, 2, 150, 30, 10, 3, 12),
    ("A002", "Supporto da scrivania", 11, 1, 140, 0, 0, 5, 6),
    ("A003", "Adattatore HDMI", 8, 0, 30, 10, 5, 4, 5),
    ("A004", "Custodia per tablet", 5, 0, 28, 0, 2, 6, 4),
]

def generate():
    with (DATA / "vendite.csv").open("w", newline="", encoding="utf-8") as sales, (DATA / "articoli.csv").open("w", newline="", encoding="utf-8") as items:
        sales_writer, items_writer = csv.writer(sales), csv.writer(items)
        sales_writer.writerow(("data", "sku", "quantita"))
        items_writer.writerow(("sku", "descrizione", "giacenza", "in_arrivo", "arretrati", "consegna", "confezione"))
        for index, (sku, name, level, noise, stock, arriving, pending, lead, pack) in enumerate(PRODUCTS):
            rng = Random(24 + index)
            items_writer.writerow((sku, name, stock, arriving, pending, lead, pack))
            for day in range(210):
                quantity = round(level + rng.gauss(0, noise))
                if sku == "A001":
                    quantity += [0, 1, 2, 2, 5, 9, 7][day % 7]
                elif sku == "A003":
                    quantity += 10 if day >= 182 else 0
                elif sku == "A004":
                    quantity = rng.choice([0, 0, 0, 4, 8])
                sales_writer.writerow((START + timedelta(days=day), sku, max(0, quantity)))

if __name__ == "__main__":
    generate()
