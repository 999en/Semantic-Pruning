# Benchmark RENUVER — restaurant_1555_2, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1555_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1555_2.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1555_2_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1216 | -745 (38.0%) |
| Precision | 0.5202 | 0.5184 | -0.0018 |
| Recall | 0.1743 | 0.1723 | -0.0019 |
| F1-Score | 0.2611 | 0.2587 | -0.0024 |
| Tempo (s) | 2164.32 | 1326.62 | -38.7% |
| Speedup | — | +38.7% | — |
| Pruning Ratio | — | 38.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1555 | 1555 |
| Celle imputate | 521 | 517 |
| Celle corrette | 271 | 268 |

## Lettura del risultato

A soglia 15 il pruning elimina 745 regole su 1961 (38.0%). La Precision passa da 0.5202 a 0.5184, la Recall da 0.1743 a 0.1723, l'F1 da 0.2611 a 0.2587. Il tempo passa da 2164.32 s a 1326.62 s (Speedup +38.7%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
