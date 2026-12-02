# Benchmark RENUVER — restaurant_206_3, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_206_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_206_3.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_206_3_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1316 | -645 (32.9%) |
| Precision | 0.3855 | 0.3810 | -0.0046 |
| Recall | 0.1553 | 0.1553 | +0.0000 |
| F1-Score | 0.2215 | 0.2207 | -0.0008 |
| Tempo (s) | 1043.32 | 695.00 | -33.4% |
| Speedup | — | +33.4% | — |
| Pruning Ratio | — | 32.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 206 | 206 |
| Celle imputate | 83 | 84 |
| Celle corrette | 32 | 32 |

## Lettura del risultato

A soglia 15 il pruning elimina 645 regole su 1961 (32.9%). La Precision passa da 0.3855 a 0.3810, la Recall da 0.1553 a 0.1553, l'F1 da 0.2215 a 0.2207. Il tempo passa da 1043.32 s a 695.00 s (Speedup +33.4%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
