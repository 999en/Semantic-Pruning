# Benchmark RENUVER — restaurant_1037_5, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1037_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1037_5.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1037_5_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 81 | -43 (34.7%) |
| Precision | 0.6854 | 0.6818 | -0.0036 |
| Recall | 0.0588 | 0.0579 | -0.0010 |
| F1-Score | 0.1083 | 0.1067 | -0.0017 |
| Tempo (s) | 43.71 | 23.14 | -47.1% |
| Speedup | — | +47.1% | — |
| Pruning Ratio | — | 34.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1037 | 1037 |
| Celle imputate | 89 | 88 |
| Celle corrette | 61 | 60 |

## Lettura del risultato

A soglia 6 il pruning elimina 43 regole su 124 (34.7%). La Precision passa da 0.6854 a 0.6818, la Recall da 0.0588 a 0.0579, l'F1 da 0.1083 a 0.1067. Il tempo passa da 43.71 s a 23.14 s (Speedup +47.1%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
