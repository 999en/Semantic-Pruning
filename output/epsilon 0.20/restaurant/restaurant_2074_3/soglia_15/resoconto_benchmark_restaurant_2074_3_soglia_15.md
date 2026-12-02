# Benchmark RENUVER — restaurant_2074_3, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_2074_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_2074_3.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_2074_3_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1354 | -607 (31.0%) |
| Precision | 0.4682 | 0.4681 | -0.0001 |
| Recall | 0.1384 | 0.1379 | -0.0005 |
| F1-Score | 0.2136 | 0.2130 | -0.0006 |
| Tempo (s) | 2593.48 | 1793.68 | -30.8% |
| Speedup | — | +30.8% | — |
| Pruning Ratio | — | 31.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 2074 | 2074 |
| Celle imputate | 613 | 611 |
| Celle corrette | 287 | 286 |

## Lettura del risultato

A soglia 15 il pruning elimina 607 regole su 1961 (31.0%). La Precision passa da 0.4682 a 0.4681, la Recall da 0.1384 a 0.1379, l'F1 da 0.2136 a 0.2130. Il tempo passa da 2593.48 s a 1793.68 s (Speedup +30.8%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
