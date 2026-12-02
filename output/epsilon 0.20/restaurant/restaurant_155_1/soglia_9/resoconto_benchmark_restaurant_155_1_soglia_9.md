# Benchmark RENUVER — restaurant_155_1, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_1.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_1_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 236 | -209 (47.0%) |
| Precision | 0.7586 | 0.7586 | +0.0000 |
| Recall | 0.1419 | 0.1419 | +0.0000 |
| F1-Score | 0.2391 | 0.2391 | +0.0000 |
| Tempo (s) | 89.31 | 47.50 | -46.8% |
| Speedup | — | +46.8% | — |
| Pruning Ratio | — | 47.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 29 | 29 |
| Celle corrette | 22 | 22 |

## Lettura del risultato

A soglia 9 il pruning elimina 209 regole su 445 (47.0%). La Precision passa da 0.7586 a 0.7586, la Recall da 0.1419 a 0.1419, l'F1 da 0.2391 a 0.2391. Il tempo passa da 89.31 s a 47.50 s (Speedup +46.8%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
