# Benchmark RENUVER — restaurant_155_1, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_1.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_1_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 932 | -1029 (52.5%) |
| Precision | 0.3051 | 0.2881 | -0.0169 |
| Recall | 0.1161 | 0.1097 | -0.0065 |
| F1-Score | 0.1682 | 0.1589 | -0.0093 |
| Tempo (s) | 1414.34 | 847.92 | -40.0% |
| Speedup | — | +40.0% | — |
| Pruning Ratio | — | 52.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 59 | 59 |
| Celle corrette | 18 | 17 |

## Lettura del risultato

A soglia 15 il pruning elimina 1029 regole su 1961 (52.5%). La Precision passa da 0.3051 a 0.2881, la Recall da 0.1161 a 0.1097, l'F1 da 0.1682 a 0.1589. Il tempo passa da 1414.34 s a 847.92 s (Speedup +40.0%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
