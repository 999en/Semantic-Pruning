# Benchmark RENUVER — restaurant_1037_3, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1037_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1037_3.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1037_3_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 295 | -150 (33.7%) |
| Precision | 0.7049 | 0.6949 | -0.0100 |
| Recall | 0.0829 | 0.0791 | -0.0039 |
| F1-Score | 0.1484 | 0.1420 | -0.0064 |
| Tempo (s) | 140.05 | 64.08 | -54.2% |
| Speedup | — | +54.2% | — |
| Pruning Ratio | — | 33.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1037 | 1037 |
| Celle imputate | 122 | 118 |
| Celle corrette | 86 | 82 |

## Lettura del risultato

A soglia 9 il pruning elimina 150 regole su 445 (33.7%). La Precision passa da 0.7049 a 0.6949, la Recall da 0.0829 a 0.0791, l'F1 da 0.1484 a 0.1420. Il tempo passa da 140.05 s a 64.08 s (Speedup +54.2%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
