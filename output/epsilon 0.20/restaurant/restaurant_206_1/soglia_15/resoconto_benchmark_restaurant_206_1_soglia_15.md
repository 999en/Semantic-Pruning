# Benchmark RENUVER — restaurant_206_1, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_206_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_206_1.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_206_1_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1237 | -724 (36.9%) |
| Precision | 0.3462 | 0.3544 | +0.0083 |
| Recall | 0.1311 | 0.1359 | +0.0049 |
| F1-Score | 0.1901 | 0.1965 | +0.0064 |
| Tempo (s) | 1160.64 | 711.82 | -38.7% |
| Speedup | — | +38.7% | — |
| Pruning Ratio | — | 36.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 206 | 206 |
| Celle imputate | 78 | 79 |
| Celle corrette | 27 | 28 |

## Lettura del risultato

A soglia 15 il pruning elimina 724 regole su 1961 (36.9%). La Precision passa da 0.3462 a 0.3544, la Recall da 0.1311 a 0.1359, l'F1 da 0.1901 a 0.1965. Il tempo passa da 1160.64 s a 711.82 s (Speedup +38.7%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
