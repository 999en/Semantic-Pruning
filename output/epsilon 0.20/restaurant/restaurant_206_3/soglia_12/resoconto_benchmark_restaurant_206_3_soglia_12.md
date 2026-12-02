# Benchmark RENUVER — restaurant_206_3, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_206_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_206_3.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_206_3_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 863 | -399 (31.6%) |
| Precision | 0.7101 | 0.7101 | +0.0000 |
| Recall | 0.2379 | 0.2379 | +0.0000 |
| F1-Score | 0.3564 | 0.3564 | +0.0000 |
| Tempo (s) | 622.41 | 416.75 | -33.0% |
| Speedup | — | +33.0% | — |
| Pruning Ratio | — | 31.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 206 | 206 |
| Celle imputate | 69 | 69 |
| Celle corrette | 49 | 49 |

## Lettura del risultato

A soglia 12 il pruning elimina 399 regole su 1262 (31.6%). La Precision passa da 0.7101 a 0.7101, la Recall da 0.2379 a 0.2379, l'F1 da 0.3564 a 0.3564. Il tempo passa da 622.41 s a 416.75 s (Speedup +33.0%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
