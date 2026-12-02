# Benchmark RENUVER — restaurant_518_5, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_518_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_518_5.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_518_5_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 73 | -51 (41.1%) |
| Precision | 0.7407 | 0.7407 | +0.0000 |
| Recall | 0.0772 | 0.0772 | +0.0000 |
| F1-Score | 0.1399 | 0.1399 | +0.0000 |
| Tempo (s) | 45.10 | 23.86 | -47.1% |
| Speedup | — | +47.1% | — |
| Pruning Ratio | — | 41.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 518 | 518 |
| Celle imputate | 54 | 54 |
| Celle corrette | 40 | 40 |

## Lettura del risultato

A soglia 6 il pruning elimina 51 regole su 124 (41.1%). La Precision passa da 0.7407 a 0.7407, la Recall da 0.0772 a 0.0772, l'F1 da 0.1399 a 0.1399. Il tempo passa da 45.10 s a 23.86 s (Speedup +47.1%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
