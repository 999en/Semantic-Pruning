# Benchmark RENUVER — restaurant_52_5, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_52_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_52_5.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_52_5_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1284 | -677 (34.5%) |
| Precision | 0.3889 | 0.3889 | +0.0000 |
| Recall | 0.1346 | 0.1346 | +0.0000 |
| F1-Score | 0.2000 | 0.2000 | +0.0000 |
| Tempo (s) | 468.21 | 250.18 | -46.6% |
| Speedup | — | +46.6% | — |
| Pruning Ratio | — | 34.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 52 | 52 |
| Celle imputate | 18 | 18 |
| Celle corrette | 7 | 7 |

## Lettura del risultato

A soglia 15 il pruning elimina 677 regole su 1961 (34.5%). La Precision passa da 0.3889 a 0.3889, la Recall da 0.1346 a 0.1346, l'F1 da 0.2000 a 0.2000. Il tempo passa da 468.21 s a 250.18 s (Speedup +46.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
