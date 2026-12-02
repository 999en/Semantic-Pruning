# Benchmark RENUVER — restaurant_2074_2, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_2074_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_2074_2.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_2074_2_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1579 | -382 (19.5%) |
| Precision | 0.5062 | 0.5039 | -0.0023 |
| Recall | 0.1581 | 0.1572 | -0.0010 |
| F1-Score | 0.2410 | 0.2396 | -0.0014 |
| Tempo (s) | 2291.98 | 2102.94 | -8.2% |
| Speedup | — | +8.2% | — |
| Pruning Ratio | — | 19.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 2074 | 2074 |
| Celle imputate | 648 | 647 |
| Celle corrette | 328 | 326 |

## Lettura del risultato

A soglia 15 il pruning elimina 382 regole su 1961 (19.5%). La Precision passa da 0.5062 a 0.5039, la Recall da 0.1581 a 0.1572, l'F1 da 0.2410 a 0.2396. Il tempo passa da 2291.98 s a 2102.94 s (Speedup +8.2%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
