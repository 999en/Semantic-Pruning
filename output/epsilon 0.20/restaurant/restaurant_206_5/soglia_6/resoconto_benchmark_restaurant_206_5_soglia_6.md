# Benchmark RENUVER — restaurant_206_5, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_206_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_206_5.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_206_5_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 63 | -61 (49.2%) |
| Precision | 0.6875 | 0.7097 | +0.0222 |
| Recall | 0.1068 | 0.1068 | +0.0000 |
| F1-Score | 0.1849 | 0.1857 | +0.0008 |
| Tempo (s) | 54.73 | 16.65 | -69.6% |
| Speedup | — | +69.6% | — |
| Pruning Ratio | — | 49.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 206 | 206 |
| Celle imputate | 32 | 31 |
| Celle corrette | 22 | 22 |

## Lettura del risultato

A soglia 6 il pruning elimina 61 regole su 124 (49.2%). La Precision passa da 0.6875 a 0.7097, la Recall da 0.1068 a 0.1068, l'F1 da 0.1849 a 0.1857. Il tempo passa da 54.73 s a 16.65 s (Speedup +69.6%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
