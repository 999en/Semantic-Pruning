# Benchmark RENUVER — restaurant_206_5, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_206_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_206_5.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_206_5_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1304 | -657 (33.5%) |
| Precision | 0.3947 | 0.3418 | -0.0530 |
| Recall | 0.1456 | 0.1311 | -0.0146 |
| F1-Score | 0.2128 | 0.1895 | -0.0233 |
| Tempo (s) | 1094.86 | 695.02 | -36.5% |
| Speedup | — | +36.5% | — |
| Pruning Ratio | — | 33.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 206 | 206 |
| Celle imputate | 76 | 79 |
| Celle corrette | 30 | 27 |

## Lettura del risultato

A soglia 15 il pruning elimina 657 regole su 1961 (33.5%). La Precision passa da 0.3947 a 0.3418, la Recall da 0.1456 a 0.1311, l'F1 da 0.2128 a 0.1895. Il tempo passa da 1094.86 s a 695.02 s (Speedup +36.5%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
