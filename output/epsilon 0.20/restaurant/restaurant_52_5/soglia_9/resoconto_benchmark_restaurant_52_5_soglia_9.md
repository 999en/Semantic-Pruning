# Benchmark RENUVER — restaurant_52_5, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_52_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_52_5.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_52_5_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 318 | -127 (28.5%) |
| Precision | 1.0000 | 1.0000 | +0.0000 |
| Recall | 0.1538 | 0.1538 | +0.0000 |
| F1-Score | 0.2667 | 0.2667 | +0.0000 |
| Tempo (s) | 79.88 | 21.63 | -72.9% |
| Speedup | — | +72.9% | — |
| Pruning Ratio | — | 28.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 52 | 52 |
| Celle imputate | 8 | 8 |
| Celle corrette | 8 | 8 |

## Lettura del risultato

A soglia 9 il pruning elimina 127 regole su 445 (28.5%). La Precision passa da 1.0000 a 1.0000, la Recall da 0.1538 a 0.1538, l'F1 da 0.2667 a 0.2667. Il tempo passa da 79.88 s a 21.63 s (Speedup +72.9%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
