# Benchmark RENUVER — restaurant_2074_3, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_2074_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_2074_3.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_2074_3_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 84 | -40 (32.3%) |
| Precision | 0.6508 | 0.6667 | +0.0159 |
| Recall | 0.0198 | 0.0193 | -0.0005 |
| F1-Score | 0.0384 | 0.0375 | -0.0009 |
| Tempo (s) | 34.71 | 22.13 | -36.2% |
| Speedup | — | +36.2% | — |
| Pruning Ratio | — | 32.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 2074 | 2074 |
| Celle imputate | 63 | 60 |
| Celle corrette | 41 | 40 |

## Lettura del risultato

A soglia 6 il pruning elimina 40 regole su 124 (32.3%). La Precision passa da 0.6508 a 0.6667, la Recall da 0.0198 a 0.0193, l'F1 da 0.0384 a 0.0375. Il tempo passa da 34.71 s a 22.13 s (Speedup +36.2%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
