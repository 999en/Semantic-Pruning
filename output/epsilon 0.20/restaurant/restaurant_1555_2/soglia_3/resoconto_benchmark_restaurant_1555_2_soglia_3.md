# Benchmark RENUVER — restaurant_1555_2, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1555_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1555_2.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1555_2_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 19 | -6 (24.0%) |
| Precision | 0.5439 | 0.5357 | -0.0081 |
| Recall | 0.0199 | 0.0193 | -0.0006 |
| F1-Score | 0.0385 | 0.0372 | -0.0012 |
| Tempo (s) | 8.74 | 7.46 | -14.7% |
| Speedup | — | +14.7% | — |
| Pruning Ratio | — | 24.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1555 | 1555 |
| Celle imputate | 57 | 56 |
| Celle corrette | 31 | 30 |

## Lettura del risultato

A soglia 3 il pruning elimina 6 regole su 25 (24.0%). La Precision passa da 0.5439 a 0.5357, la Recall da 0.0199 a 0.0193, l'F1 da 0.0385 a 0.0372. Il tempo passa da 8.74 s a 7.46 s (Speedup +14.7%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
