# Benchmark RENUVER — restaurant_155_5, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_5.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_5_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 831 | -431 (34.2%) |
| Precision | 0.7708 | 0.7083 | -0.0625 |
| Recall | 0.2387 | 0.2194 | -0.0194 |
| F1-Score | 0.3645 | 0.3350 | -0.0296 |
| Tempo (s) | 377.03 | 224.94 | -40.3% |
| Speedup | — | +40.3% | — |
| Pruning Ratio | — | 34.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 48 | 48 |
| Celle corrette | 37 | 34 |

## Lettura del risultato

A soglia 12 il pruning elimina 431 regole su 1262 (34.2%). La Precision passa da 0.7708 a 0.7083, la Recall da 0.2387 a 0.2194, l'F1 da 0.3645 a 0.3350. Il tempo passa da 377.03 s a 224.94 s (Speedup +40.3%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
