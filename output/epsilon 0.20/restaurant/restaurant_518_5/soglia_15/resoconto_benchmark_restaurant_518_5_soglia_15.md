# Benchmark RENUVER — restaurant_518_5, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_518_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_518_5.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_518_5_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1314 | -647 (33.0%) |
| Precision | 0.3892 | 0.3817 | -0.0075 |
| Recall | 0.1390 | 0.1371 | -0.0019 |
| F1-Score | 0.2048 | 0.2017 | -0.0031 |
| Tempo (s) | 1789.74 | 1243.12 | -30.5% |
| Speedup | — | +30.5% | — |
| Pruning Ratio | — | 33.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 518 | 518 |
| Celle imputate | 185 | 186 |
| Celle corrette | 72 | 71 |

## Lettura del risultato

A soglia 15 il pruning elimina 647 regole su 1961 (33.0%). La Precision passa da 0.3892 a 0.3817, la Recall da 0.1390 a 0.1371, l'F1 da 0.2048 a 0.2017. Il tempo passa da 1789.74 s a 1243.12 s (Speedup +30.5%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
