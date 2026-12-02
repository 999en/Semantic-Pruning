# Benchmark RENUVER — restaurant_155_3, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_3.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_3_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 873 | -389 (30.8%) |
| Precision | 0.9000 | 0.8627 | -0.0373 |
| Recall | 0.2903 | 0.2839 | -0.0065 |
| F1-Score | 0.4390 | 0.4272 | -0.0118 |
| Tempo (s) | 396.60 | 282.51 | -28.8% |
| Speedup | — | +28.8% | — |
| Pruning Ratio | — | 30.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 50 | 51 |
| Celle corrette | 45 | 44 |

## Lettura del risultato

A soglia 12 il pruning elimina 389 regole su 1262 (30.8%). La Precision passa da 0.9000 a 0.8627, la Recall da 0.2903 a 0.2839, l'F1 da 0.4390 a 0.4272. Il tempo passa da 396.60 s a 282.51 s (Speedup +28.8%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
