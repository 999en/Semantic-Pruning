# Benchmark RENUVER — restaurant_155_4, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_4.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_4_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 947 | -315 (25.0%) |
| Precision | 0.6818 | 0.6591 | -0.0227 |
| Recall | 0.1935 | 0.1871 | -0.0065 |
| F1-Score | 0.3015 | 0.2915 | -0.0101 |
| Tempo (s) | 496.75 | 400.70 | -19.3% |
| Speedup | — | +19.3% | — |
| Pruning Ratio | — | 25.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 44 | 44 |
| Celle corrette | 30 | 29 |

## Lettura del risultato

A soglia 12 il pruning elimina 315 regole su 1262 (25.0%). La Precision passa da 0.6818 a 0.6591, la Recall da 0.1935 a 0.1871, l'F1 da 0.3015 a 0.2915. Il tempo passa da 496.75 s a 400.70 s (Speedup +19.3%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
