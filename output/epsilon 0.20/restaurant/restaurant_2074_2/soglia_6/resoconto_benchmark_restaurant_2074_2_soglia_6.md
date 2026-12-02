# Benchmark RENUVER — restaurant_2074_2, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_2074_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_2074_2.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_2074_2_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 110 | -14 (11.3%) |
| Precision | 0.6970 | 0.7031 | +0.0062 |
| Recall | 0.0222 | 0.0217 | -0.0005 |
| F1-Score | 0.0430 | 0.0421 | -0.0009 |
| Tempo (s) | 33.39 | 27.44 | -17.8% |
| Speedup | — | +17.8% | — |
| Pruning Ratio | — | 11.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 2074 | 2074 |
| Celle imputate | 66 | 64 |
| Celle corrette | 46 | 45 |

## Lettura del risultato

A soglia 6 il pruning elimina 14 regole su 124 (11.3%). La Precision passa da 0.6970 a 0.7031, la Recall da 0.0222 a 0.0217, l'F1 da 0.0430 a 0.0421. Il tempo passa da 33.39 s a 27.44 s (Speedup +17.8%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
