# Benchmark RENUVER — restaurant_1555_5, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1555_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1555_5.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1555_5_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 914 | -348 (27.6%) |
| Precision | 0.6657 | 0.6648 | -0.0009 |
| Recall | 0.1537 | 0.1518 | -0.0019 |
| F1-Score | 0.2497 | 0.2471 | -0.0026 |
| Tempo (s) | 1103.43 | 808.78 | -26.7% |
| Speedup | — | +26.7% | — |
| Pruning Ratio | — | 27.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1555 | 1555 |
| Celle imputate | 359 | 355 |
| Celle corrette | 239 | 236 |

## Lettura del risultato

A soglia 12 il pruning elimina 348 regole su 1262 (27.6%). La Precision passa da 0.6657 a 0.6648, la Recall da 0.1537 a 0.1518, l'F1 da 0.2497 a 0.2471. Il tempo passa da 1103.43 s a 808.78 s (Speedup +26.7%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
