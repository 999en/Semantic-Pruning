# Benchmark RENUVER — restaurant_1037_2, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1037_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1037_2.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1037_2_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1344 | -617 (31.5%) |
| Precision | 0.4327 | 0.4271 | -0.0057 |
| Recall | 0.1581 | 0.1553 | -0.0029 |
| F1-Score | 0.2316 | 0.2277 | -0.0039 |
| Tempo (s) | 2216.48 | 1522.69 | -31.3% |
| Speedup | — | +31.3% | — |
| Pruning Ratio | — | 31.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1037 | 1037 |
| Celle imputate | 379 | 377 |
| Celle corrette | 164 | 161 |

## Lettura del risultato

A soglia 15 il pruning elimina 617 regole su 1961 (31.5%). La Precision passa da 0.4327 a 0.4271, la Recall da 0.1581 a 0.1553, l'F1 da 0.2316 a 0.2277. Il tempo passa da 2216.48 s a 1522.69 s (Speedup +31.3%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
