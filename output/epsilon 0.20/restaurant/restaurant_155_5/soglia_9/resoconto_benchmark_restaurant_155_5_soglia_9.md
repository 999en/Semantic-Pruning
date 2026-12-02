# Benchmark RENUVER — restaurant_155_5, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_5.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_5_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 257 | -188 (42.2%) |
| Precision | 0.7667 | 0.7586 | -0.0080 |
| Recall | 0.1484 | 0.1419 | -0.0065 |
| F1-Score | 0.2486 | 0.2391 | -0.0095 |
| Tempo (s) | 112.70 | 34.01 | -69.8% |
| Speedup | — | +69.8% | — |
| Pruning Ratio | — | 42.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 30 | 29 |
| Celle corrette | 23 | 22 |

## Lettura del risultato

A soglia 9 il pruning elimina 188 regole su 445 (42.2%). La Precision passa da 0.7667 a 0.7586, la Recall da 0.1484 a 0.1419, l'F1 da 0.2486 a 0.2391. Il tempo passa da 112.70 s a 34.01 s (Speedup +69.8%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
