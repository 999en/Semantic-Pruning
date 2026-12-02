# Benchmark RENUVER — restaurant_155_2, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_2.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_2_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 882 | -1079 (55.0%) |
| Precision | 0.3438 | 0.3030 | -0.0407 |
| Recall | 0.1419 | 0.1290 | -0.0129 |
| F1-Score | 0.2009 | 0.1810 | -0.0199 |
| Tempo (s) | 971.01 | 446.11 | -54.1% |
| Speedup | — | +54.1% | — |
| Pruning Ratio | — | 55.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 64 | 66 |
| Celle corrette | 22 | 20 |

## Lettura del risultato

A soglia 15 il pruning elimina 1079 regole su 1961 (55.0%). La Precision passa da 0.3438 a 0.3030, la Recall da 0.1419 a 0.1290, l'F1 da 0.2009 a 0.1810. Il tempo passa da 971.01 s a 446.11 s (Speedup +54.1%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
