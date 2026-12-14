# Dashboard per previsione e riordino

Caso dimostrativo di un piccolo e-commerce di accessori. I dati dei quattro articoli sono sintetici.

## Avvio

Con Python 3.10 o successivo, dalla cartella del progetto:

```sh
python app.py
```

Aprire http://127.0.0.1:8000. Selezionare un articolo per vedere storico e previsione. La tabella riepiloga le proposte e il pulsante esporta il CSV. Il server ascolta solo in locale. Serve la libreria standard di Python.

## Dati e calcoli

- `dati/articoli.csv` contiene anagrafica, scorte, tempi di consegna e confezioni.
- `dati/vendite.csv` contiene 210 giorni di vendite per prodotto. `python genera_dati.py` ricrea entrambi i CSV.
- `calcoli.py` seleziona il metodo per SKU in base al MAE nei 28 giorni di validazione. Calcola MAE e bias a un giorno sui 28 giorni successivi. Le previsioni di test si aggiornano a ogni nuova osservazione. Il modello usato per il riordino proietta l'intero orizzonte a partire dall'ultimo dato disponibile.
- Il riordino usa sette giorni di revisione più il tempo di consegna. L'obiettivo somma la domanda prevista arrotondata per eccesso e una riserva dimostrativa del 10%, anch'essa arrotondata per eccesso. Si sottrae la posizione di inventario, si applica un minimo di zero e si arrotonda al multiplo di confezione superiore.
- I CSV inclusi sono letti dal server all'avvio delle richieste. L'interfaccia propone una simulazione con parametri per articolo fissati nei file.

Per ripetere il collaudo con Python: `python verifica.py`.
