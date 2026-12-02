# Benchmark RENUVER — restaurant_155_3, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_3.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_3_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1171 | -790 (40.3%) |
| Precision | 0.4000 | 0.3833 | -0.0167 |
| Recall | 0.1548 | 0.1484 | -0.0065 |
| F1-Score | 0.2233 | 0.2140 | -0.0093 |
| Tempo (s) | 946.44 | 499.95 | -47.2% |
| Speedup | — | +47.2% | — |
| Pruning Ratio | — | 40.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 60 | 60 |
| Celle corrette | 24 | 23 |

## Lettura del risultato

A soglia 15 il pruning elimina 790 regole su 1961 (40.3%). La Precision passa da 0.4000 a 0.3833, la Recall da 0.1548 a 0.1484, l'F1 da 0.2233 a 0.2140. Il tempo passa da 946.44 s a 499.95 s (Speedup +47.2%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
