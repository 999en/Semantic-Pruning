# Benchmark RENUVER — restaurant_206_5, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_206_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_206_5.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_206_5_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 17 | -8 (32.0%) |
| Precision | 0.6667 | 0.6667 | +0.0000 |
| Recall | 0.0485 | 0.0485 | +0.0000 |
| F1-Score | 0.0905 | 0.0905 | +0.0000 |
| Tempo (s) | 10.69 | 9.56 | -10.6% |
| Speedup | — | +10.6% | — |
| Pruning Ratio | — | 32.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 206 | 206 |
| Celle imputate | 15 | 15 |
| Celle corrette | 10 | 10 |

## Lettura del risultato

A soglia 3 il pruning elimina 8 regole su 25 (32.0%). La Precision passa da 0.6667 a 0.6667, la Recall da 0.0485 a 0.0485, l'F1 da 0.0905 a 0.0905. Il tempo passa da 10.69 s a 9.56 s (Speedup +10.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
