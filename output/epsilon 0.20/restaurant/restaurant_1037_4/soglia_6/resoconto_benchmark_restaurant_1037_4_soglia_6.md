# Benchmark RENUVER — restaurant_1037_4, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1037_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1037_4.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1037_4_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 79 | -45 (36.3%) |
| Precision | 0.7125 | 0.6933 | -0.0192 |
| Recall | 0.0550 | 0.0501 | -0.0048 |
| F1-Score | 0.1021 | 0.0935 | -0.0085 |
| Tempo (s) | 42.51 | 16.64 | -60.9% |
| Speedup | — | +60.9% | — |
| Pruning Ratio | — | 36.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1037 | 1037 |
| Celle imputate | 80 | 75 |
| Celle corrette | 57 | 52 |

## Lettura del risultato

A soglia 6 il pruning elimina 45 regole su 124 (36.3%). La Precision passa da 0.7125 a 0.6933, la Recall da 0.0550 a 0.0501, l'F1 da 0.1021 a 0.0935. Il tempo passa da 42.51 s a 16.64 s (Speedup +60.9%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
