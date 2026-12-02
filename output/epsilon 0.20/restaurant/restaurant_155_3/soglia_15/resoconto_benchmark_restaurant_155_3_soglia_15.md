# Benchmark RENUVER — restaurant_155_3, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_3.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_3_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1344 | -617 (31.5%) |
| Precision | 0.4000 | 0.3934 | -0.0066 |
| Recall | 0.1548 | 0.1548 | +0.0000 |
| F1-Score | 0.2233 | 0.2222 | -0.0010 |
| Tempo (s) | 642.40 | 419.45 | -34.7% |
| Speedup | — | +34.7% | — |
| Pruning Ratio | — | 31.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 60 | 61 |
| Celle corrette | 24 | 24 |

## Lettura del risultato

A soglia 15 il pruning elimina 617 regole su 1961 (31.5%). La Precision passa da 0.4000 a 0.3934, la Recall da 0.1548 a 0.1548, l'F1 da 0.2233 a 0.2222. Il tempo passa da 642.40 s a 419.45 s (Speedup +34.7%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
