# Benchmark RENUVER — restaurant_1555_4, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1555_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1555_4.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1555_4_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1172 | -789 (40.2%) |
| Precision | 0.4795 | 0.4755 | -0.0040 |
| Recall | 0.1582 | 0.1563 | -0.0019 |
| F1-Score | 0.2379 | 0.2352 | -0.0027 |
| Tempo (s) | 2355.28 | 1431.85 | -39.2% |
| Speedup | — | +39.2% | — |
| Pruning Ratio | — | 40.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1555 | 1555 |
| Celle imputate | 513 | 511 |
| Celle corrette | 246 | 243 |

## Lettura del risultato

A soglia 15 il pruning elimina 789 regole su 1961 (40.2%). La Precision passa da 0.4795 a 0.4755, la Recall da 0.1582 a 0.1563, l'F1 da 0.2379 a 0.2352. Il tempo passa da 2355.28 s a 1431.85 s (Speedup +39.2%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
