# Benchmark RENUVER — restaurant_518_1, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_518_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_518_1.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_518_1_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 68 | -56 (45.2%) |
| Precision | 0.8261 | 0.8209 | -0.0052 |
| Recall | 0.1100 | 0.1062 | -0.0039 |
| F1-Score | 0.1942 | 0.1880 | -0.0062 |
| Tempo (s) | 57.06 | 24.37 | -57.3% |
| Speedup | — | +57.3% | — |
| Pruning Ratio | — | 45.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 518 | 518 |
| Celle imputate | 69 | 67 |
| Celle corrette | 57 | 55 |

## Lettura del risultato

A soglia 6 il pruning elimina 56 regole su 124 (45.2%). La Precision passa da 0.8261 a 0.8209, la Recall da 0.1100 a 0.1062, l'F1 da 0.1942 a 0.1880. Il tempo passa da 57.06 s a 24.37 s (Speedup +57.3%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
