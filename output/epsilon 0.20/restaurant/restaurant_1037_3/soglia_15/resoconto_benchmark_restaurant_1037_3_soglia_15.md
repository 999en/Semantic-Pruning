# Benchmark RENUVER — restaurant_1037_3, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1037_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1037_3.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1037_3_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1335 | -626 (31.9%) |
| Precision | 0.4377 | 0.4309 | -0.0068 |
| Recall | 0.1591 | 0.1562 | -0.0029 |
| F1-Score | 0.2334 | 0.2293 | -0.0041 |
| Tempo (s) | 2297.08 | 1561.87 | -32.0% |
| Speedup | — | +32.0% | — |
| Pruning Ratio | — | 31.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1037 | 1037 |
| Celle imputate | 377 | 376 |
| Celle corrette | 165 | 162 |

## Lettura del risultato

A soglia 15 il pruning elimina 626 regole su 1961 (31.9%). La Precision passa da 0.4377 a 0.4309, la Recall da 0.1591 a 0.1562, l'F1 da 0.2334 a 0.2293. Il tempo passa da 2297.08 s a 1561.87 s (Speedup +32.0%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
