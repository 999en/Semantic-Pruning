# Benchmark RENUVER — restaurant_155_3, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_3.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_3_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 83 | -41 (33.1%) |
| Precision | 0.8462 | 0.8400 | -0.0062 |
| Recall | 0.1419 | 0.1355 | -0.0065 |
| F1-Score | 0.2431 | 0.2333 | -0.0098 |
| Tempo (s) | 74.35 | 30.54 | -58.9% |
| Speedup | — | +58.9% | — |
| Pruning Ratio | — | 33.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 26 | 25 |
| Celle corrette | 22 | 21 |

## Lettura del risultato

A soglia 6 il pruning elimina 41 regole su 124 (33.1%). La Precision passa da 0.8462 a 0.8400, la Recall da 0.1419 a 0.1355, l'F1 da 0.2431 a 0.2333. Il tempo passa da 74.35 s a 30.54 s (Speedup +58.9%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
