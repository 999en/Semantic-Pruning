# Benchmark RENUVER — restaurant_2074_1, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_2074_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_2074_1.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_2074_1_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1392 | -569 (29.0%) |
| Precision | 0.4975 | 0.4959 | -0.0016 |
| Recall | 0.1451 | 0.1461 | +0.0010 |
| F1-Score | 0.2247 | 0.2257 | +0.0010 |
| Tempo (s) | 2376.74 | 1687.65 | -29.0% |
| Speedup | — | +29.0% | — |
| Pruning Ratio | — | 29.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 2074 | 2074 |
| Celle imputate | 605 | 611 |
| Celle corrette | 301 | 303 |

## Lettura del risultato

A soglia 15 il pruning elimina 569 regole su 1961 (29.0%). La Precision passa da 0.4975 a 0.4959, la Recall da 0.1451 a 0.1461, l'F1 da 0.2247 a 0.2257. Il tempo passa da 2376.74 s a 1687.65 s (Speedup +29.0%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
