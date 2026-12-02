# Benchmark RENUVER — restaurant_1555_2, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1555_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1555_2.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1555_2_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 69 | -55 (44.4%) |
| Precision | 0.6061 | 0.5979 | -0.0081 |
| Recall | 0.0386 | 0.0373 | -0.0013 |
| F1-Score | 0.0726 | 0.0702 | -0.0023 |
| Tempo (s) | 37.42 | 14.85 | -60.3% |
| Speedup | — | +60.3% | — |
| Pruning Ratio | — | 44.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1555 | 1555 |
| Celle imputate | 99 | 97 |
| Celle corrette | 60 | 58 |

## Lettura del risultato

A soglia 6 il pruning elimina 55 regole su 124 (44.4%). La Precision passa da 0.6061 a 0.5979, la Recall da 0.0386 a 0.0373, l'F1 da 0.0726 a 0.0702. Il tempo passa da 37.42 s a 14.85 s (Speedup +60.3%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
