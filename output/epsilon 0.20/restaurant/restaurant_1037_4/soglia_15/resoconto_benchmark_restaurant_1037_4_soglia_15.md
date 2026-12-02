# Benchmark RENUVER — restaurant_1037_4, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1037_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1037_4.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1037_4_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1310 | -651 (33.2%) |
| Precision | 0.4070 | 0.4033 | -0.0037 |
| Recall | 0.1456 | 0.1427 | -0.0029 |
| F1-Score | 0.2145 | 0.2108 | -0.0037 |
| Tempo (s) | 2265.65 | 1536.28 | -32.2% |
| Speedup | — | +32.2% | — |
| Pruning Ratio | — | 33.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1037 | 1037 |
| Celle imputate | 371 | 367 |
| Celle corrette | 151 | 148 |

## Lettura del risultato

A soglia 15 il pruning elimina 651 regole su 1961 (33.2%). La Precision passa da 0.4070 a 0.4033, la Recall da 0.1456 a 0.1427, l'F1 da 0.2145 a 0.2108. Il tempo passa da 2265.65 s a 1536.28 s (Speedup +32.2%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
