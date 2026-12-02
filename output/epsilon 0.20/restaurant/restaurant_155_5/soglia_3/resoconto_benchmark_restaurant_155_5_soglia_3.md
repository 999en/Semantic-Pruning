# Benchmark RENUVER — restaurant_155_5, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_5.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_5_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 22 | -3 (12.0%) |
| Precision | 0.5556 | 0.5556 | +0.0000 |
| Recall | 0.0323 | 0.0323 | +0.0000 |
| F1-Score | 0.0610 | 0.0610 | +0.0000 |
| Tempo (s) | 8.83 | 6.63 | -24.9% |
| Speedup | — | +24.9% | — |
| Pruning Ratio | — | 12.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 9 | 9 |
| Celle corrette | 5 | 5 |

## Lettura del risultato

A soglia 3 il pruning elimina 3 regole su 25 (12.0%). La Precision passa da 0.5556 a 0.5556, la Recall da 0.0323 a 0.0323, l'F1 da 0.0610 a 0.0610. Il tempo passa da 8.83 s a 6.63 s (Speedup +24.9%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
