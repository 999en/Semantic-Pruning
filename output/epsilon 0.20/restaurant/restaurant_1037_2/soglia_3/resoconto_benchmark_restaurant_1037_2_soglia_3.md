# Benchmark RENUVER — restaurant_1037_2, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1037_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1037_2.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1037_2_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 22 | -3 (12.0%) |
| Precision | 0.6364 | 0.6279 | -0.0085 |
| Recall | 0.0270 | 0.0260 | -0.0010 |
| F1-Score | 0.0518 | 0.0500 | -0.0018 |
| Tempo (s) | 9.38 | 7.81 | -16.7% |
| Speedup | — | +16.7% | — |
| Pruning Ratio | — | 12.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1037 | 1037 |
| Celle imputate | 44 | 43 |
| Celle corrette | 28 | 27 |

## Lettura del risultato

A soglia 3 il pruning elimina 3 regole su 25 (12.0%). La Precision passa da 0.6364 a 0.6279, la Recall da 0.0270 a 0.0260, l'F1 da 0.0518 a 0.0500. Il tempo passa da 9.38 s a 7.81 s (Speedup +16.7%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
