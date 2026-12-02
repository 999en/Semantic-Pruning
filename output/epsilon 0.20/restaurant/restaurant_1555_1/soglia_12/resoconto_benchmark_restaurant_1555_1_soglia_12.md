# Benchmark RENUVER — restaurant_1555_1, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1555_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1555_1.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1555_1_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 851 | -411 (32.6%) |
| Precision | 0.6477 | 0.6324 | -0.0153 |
| Recall | 0.1537 | 0.1505 | -0.0032 |
| F1-Score | 0.2484 | 0.2431 | -0.0053 |
| Tempo (s) | 1189.82 | 807.42 | -32.1% |
| Speedup | — | +32.1% | — |
| Pruning Ratio | — | 32.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1555 | 1555 |
| Celle imputate | 369 | 370 |
| Celle corrette | 239 | 234 |

## Lettura del risultato

A soglia 12 il pruning elimina 411 regole su 1262 (32.6%). La Precision passa da 0.6477 a 0.6324, la Recall da 0.1537 a 0.1505, l'F1 da 0.2484 a 0.2431. Il tempo passa da 1189.82 s a 807.42 s (Speedup +32.1%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
