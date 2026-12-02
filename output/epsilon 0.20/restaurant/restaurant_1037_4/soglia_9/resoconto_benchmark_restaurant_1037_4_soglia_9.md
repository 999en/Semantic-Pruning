# Benchmark RENUVER — restaurant_1037_4, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1037_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1037_4.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1037_4_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 268 | -177 (39.8%) |
| Precision | 0.7456 | 0.7339 | -0.0117 |
| Recall | 0.0820 | 0.0771 | -0.0048 |
| F1-Score | 0.1477 | 0.1396 | -0.0081 |
| Tempo (s) | 128.17 | 53.61 | -58.2% |
| Speedup | — | +58.2% | — |
| Pruning Ratio | — | 39.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1037 | 1037 |
| Celle imputate | 114 | 109 |
| Celle corrette | 85 | 80 |

## Lettura del risultato

A soglia 9 il pruning elimina 177 regole su 445 (39.8%). La Precision passa da 0.7456 a 0.7339, la Recall da 0.0820 a 0.0771, l'F1 da 0.1477 a 0.1396. Il tempo passa da 128.17 s a 53.61 s (Speedup +58.2%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
