# Benchmark RENUVER — restaurant_52_2, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_52_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_52_2.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_52_2_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 18 | -7 (28.0%) |
| Precision | 1.0000 | 1.0000 | +0.0000 |
| Recall | 0.0192 | 0.0192 | +0.0000 |
| F1-Score | 0.0377 | 0.0377 | +0.0000 |
| Tempo (s) | 8.88 | 5.19 | -41.5% |
| Speedup | — | +41.5% | — |
| Pruning Ratio | — | 28.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 52 | 52 |
| Celle imputate | 1 | 1 |
| Celle corrette | 1 | 1 |

## Lettura del risultato

A soglia 3 il pruning elimina 7 regole su 25 (28.0%). La Precision passa da 1.0000 a 1.0000, la Recall da 0.0192 a 0.0192, l'F1 da 0.0377 a 0.0377. Il tempo passa da 8.88 s a 5.19 s (Speedup +41.5%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
