# Benchmark RENUVER — restaurant_1037_2, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1037_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1037_2.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1037_2_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 295 | -150 (33.7%) |
| Precision | 0.7419 | 0.7403 | -0.0017 |
| Recall | 0.1109 | 0.1099 | -0.0010 |
| F1-Score | 0.1930 | 0.1914 | -0.0015 |
| Tempo (s) | 147.31 | 68.66 | -53.4% |
| Speedup | — | +53.4% | — |
| Pruning Ratio | — | 33.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1037 | 1037 |
| Celle imputate | 155 | 154 |
| Celle corrette | 115 | 114 |

## Lettura del risultato

A soglia 9 il pruning elimina 150 regole su 445 (33.7%). La Precision passa da 0.7419 a 0.7403, la Recall da 0.1109 a 0.1099, l'F1 da 0.1930 a 0.1914. Il tempo passa da 147.31 s a 68.66 s (Speedup +53.4%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
