# Benchmark RENUVER — restaurant_2074_5, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_2074_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_2074_5.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_2074_5_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1162 | -799 (40.7%) |
| Precision | 0.4670 | 0.4661 | -0.0009 |
| Recall | 0.1533 | 0.1524 | -0.0010 |
| F1-Score | 0.2309 | 0.2297 | -0.0012 |
| Tempo (s) | 2575.75 | 1336.98 | -48.1% |
| Speedup | — | +48.1% | — |
| Pruning Ratio | — | 40.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 2074 | 2074 |
| Celle imputate | 681 | 678 |
| Celle corrette | 318 | 316 |

## Lettura del risultato

A soglia 15 il pruning elimina 799 regole su 1961 (40.7%). La Precision passa da 0.4670 a 0.4661, la Recall da 0.1533 a 0.1524, l'F1 da 0.2309 a 0.2297. Il tempo passa da 2575.75 s a 1336.98 s (Speedup +48.1%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
