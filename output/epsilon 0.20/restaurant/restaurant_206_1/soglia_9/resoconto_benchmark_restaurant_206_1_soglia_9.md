# Benchmark RENUVER — restaurant_206_1, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_206_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_206_1.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_206_1_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 240 | -205 (46.1%) |
| Precision | 0.8065 | 0.8065 | +0.0000 |
| Recall | 0.1214 | 0.1214 | +0.0000 |
| F1-Score | 0.2110 | 0.2110 | +0.0000 |
| Tempo (s) | 121.66 | 32.87 | -73.0% |
| Speedup | — | +73.0% | — |
| Pruning Ratio | — | 46.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 206 | 206 |
| Celle imputate | 31 | 31 |
| Celle corrette | 25 | 25 |

## Lettura del risultato

A soglia 9 il pruning elimina 205 regole su 445 (46.1%). La Precision passa da 0.8065 a 0.8065, la Recall da 0.1214 a 0.1214, l'F1 da 0.2110 a 0.2110. Il tempo passa da 121.66 s a 32.87 s (Speedup +73.0%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
