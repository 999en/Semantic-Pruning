# Benchmark RENUVER — restaurant_206_2, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_206_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_206_2.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_206_2_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 86 | -38 (30.6%) |
| Precision | 0.9118 | 0.9118 | +0.0000 |
| Recall | 0.1505 | 0.1505 | +0.0000 |
| F1-Score | 0.2583 | 0.2583 | +0.0000 |
| Tempo (s) | 54.43 | 21.43 | -60.6% |
| Speedup | — | +60.6% | — |
| Pruning Ratio | — | 30.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 206 | 206 |
| Celle imputate | 34 | 34 |
| Celle corrette | 31 | 31 |

## Lettura del risultato

A soglia 6 il pruning elimina 38 regole su 124 (30.6%). La Precision passa da 0.9118 a 0.9118, la Recall da 0.1505 a 0.1505, l'F1 da 0.2583 a 0.2583. Il tempo passa da 54.43 s a 21.43 s (Speedup +60.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
