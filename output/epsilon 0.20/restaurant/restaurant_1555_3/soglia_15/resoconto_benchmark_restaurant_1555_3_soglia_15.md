# Benchmark RENUVER — restaurant_1555_3, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1555_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1555_3.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1555_3_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1260 | -701 (35.7%) |
| Precision | 0.4634 | 0.4632 | -0.0001 |
| Recall | 0.1505 | 0.1498 | -0.0006 |
| F1-Score | 0.2272 | 0.2264 | -0.0008 |
| Tempo (s) | 2502.58 | 1542.71 | -38.4% |
| Speedup | — | +38.4% | — |
| Pruning Ratio | — | 35.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1555 | 1555 |
| Celle imputate | 505 | 503 |
| Celle corrette | 234 | 233 |

## Lettura del risultato

A soglia 15 il pruning elimina 701 regole su 1961 (35.7%). La Precision passa da 0.4634 a 0.4632, la Recall da 0.1505 a 0.1498, l'F1 da 0.2272 a 0.2264. Il tempo passa da 2502.58 s a 1542.71 s (Speedup +38.4%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
