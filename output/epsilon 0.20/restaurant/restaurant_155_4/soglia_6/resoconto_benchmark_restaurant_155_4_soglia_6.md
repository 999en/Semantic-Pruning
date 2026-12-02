# Benchmark RENUVER — restaurant_155_4, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_4.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_4_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 99 | -25 (20.2%) |
| Precision | 0.8148 | 0.8148 | +0.0000 |
| Recall | 0.1419 | 0.1419 | +0.0000 |
| F1-Score | 0.2418 | 0.2418 | +0.0000 |
| Tempo (s) | 51.39 | 39.22 | -23.7% |
| Speedup | — | +23.7% | — |
| Pruning Ratio | — | 20.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 27 | 27 |
| Celle corrette | 22 | 22 |

## Lettura del risultato

A soglia 6 il pruning elimina 25 regole su 124 (20.2%). La Precision passa da 0.8148 a 0.8148, la Recall da 0.1419 a 0.1419, l'F1 da 0.2418 a 0.2418. Il tempo passa da 51.39 s a 39.22 s (Speedup +23.7%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
