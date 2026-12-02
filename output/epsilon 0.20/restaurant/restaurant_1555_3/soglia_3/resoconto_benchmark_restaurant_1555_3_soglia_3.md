# Benchmark RENUVER — restaurant_1555_3, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1555_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1555_3.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1555_3_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 22 | -3 (12.0%) |
| Precision | 0.6441 | 0.6441 | +0.0000 |
| Recall | 0.0244 | 0.0244 | +0.0000 |
| F1-Score | 0.0471 | 0.0471 | +0.0000 |
| Tempo (s) | 8.95 | 8.30 | -7.2% |
| Speedup | — | +7.2% | — |
| Pruning Ratio | — | 12.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1555 | 1555 |
| Celle imputate | 59 | 59 |
| Celle corrette | 38 | 38 |

## Lettura del risultato

A soglia 3 il pruning elimina 3 regole su 25 (12.0%). La Precision passa da 0.6441 a 0.6441, la Recall da 0.0244 a 0.0244, l'F1 da 0.0471 a 0.0471. Il tempo passa da 8.95 s a 8.30 s (Speedup +7.2%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
