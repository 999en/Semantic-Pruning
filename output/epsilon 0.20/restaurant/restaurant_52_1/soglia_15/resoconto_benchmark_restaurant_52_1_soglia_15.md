# Benchmark RENUVER — restaurant_52_1, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_52_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_52_1.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_52_1_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1127 | -834 (42.5%) |
| Precision | 0.4348 | 0.4348 | +0.0000 |
| Recall | 0.1923 | 0.1923 | +0.0000 |
| F1-Score | 0.2667 | 0.2667 | +0.0000 |
| Tempo (s) | 353.18 | 254.03 | -28.1% |
| Speedup | — | +28.1% | — |
| Pruning Ratio | — | 42.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 52 | 52 |
| Celle imputate | 23 | 23 |
| Celle corrette | 10 | 10 |

## Lettura del risultato

A soglia 15 il pruning elimina 834 regole su 1961 (42.5%). La Precision passa da 0.4348 a 0.4348, la Recall da 0.1923 a 0.1923, l'F1 da 0.2667 a 0.2667. Il tempo passa da 353.18 s a 254.03 s (Speedup +28.1%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
