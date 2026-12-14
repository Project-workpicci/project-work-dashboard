import csv
from datetime import date, timedelta
from math import ceil
from pathlib import Path
from statistics import mean

DATA = Path(__file__).parent / "dati"

def read_rows(filename):
    with (DATA / filename).open(newline="", encoding="utf-8") as source:
        return list(csv.DictReader(source))

def weekly(history, day):
    return history[-7 + day % 7]

def moving_average(history, day):
    return mean(history[-7:])

def exponential(history, day):
    level = history[0]
    for quantity in history[1:]:
        level = 0.3 * quantity + 0.7 * level
    return level

METHODS = {"Stesso giorno della settimana": weekly, "Media mobile a 7 giorni": moving_average, "Livellamento esponenziale": exponential}

def errors(history, method, start, end):
    return [history[i] - method(history[:i], 0) for i in range(start, end)]

def calculate():
    items = read_rows("articoli.csv")
    sales = read_rows("vendite.csv")
    results = []
    for item in items:
        records = sorted((date.fromisoformat(row["data"]), int(row["quantita"])) for row in sales if row["sku"] == item["sku"])
        dates, history = zip(*records)
        if len(history) != 210 or min(history) < 0 or any(b - a != timedelta(days=1) for a, b in zip(dates, dates[1:])):
            raise ValueError(f"Serie giornaliera non valida per {item['sku']}")
        scores = {name: mean(map(abs, errors(history, fn, 154, 182))) for name, fn in METHODS.items()}
        selected = min(scores, key=scores.get)
        method = METHODS[selected]
        test = errors(history, method, 182, 210)
        horizon = int(item["consegna"]) + 7
        forecast = [method(history, day) for day in range(horizon)]
        expected = sum(forecast)
        buffer = ceil(expected * 0.10)
        target = ceil(expected) + buffer
        position = int(item["giacenza"]) + int(item["in_arrivo"]) - int(item["arretrati"])
        need = max(0, target - position)
        pack = int(item["confezione"])
        order = ((need + pack - 1) // pack) * pack
        results.append(dict(item, metodo=selected, mae=round(mean(map(abs, test)), 3),
                            bias=round(mean(test), 3), orizzonte=horizon, domanda=round(expected, 3),
                            riserva=buffer, obiettivo=target, posizione=position, fabbisogno=need,
                            ordine=order, date=[str(day) for day in dates], storico=history,
                            previsione=forecast))
    return results
