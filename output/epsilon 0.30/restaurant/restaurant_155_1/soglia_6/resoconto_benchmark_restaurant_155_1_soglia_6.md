# Benchmark RENUVER — restaurant_155_1, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_1.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_1_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 58 | -66 (53.2%) |
| Precision | 0.7619 | 0.7619 | +0.0000 |
| Recall | 0.1032 | 0.1032 | +0.0000 |
| F1-Score | 0.1818 | 0.1818 | +0.0000 |
| Tempo (s) | 59.91 | 35.58 | -40.6% |
| Speedup | — | +40.6% | — |
| Pruning Ratio | — | 53.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 21 | 21 |
| Celle corrette | 16 | 16 |

## Lettura del risultato

A soglia 6 il pruning elimina 66 regole su 124 (53.2%). La Precision passa da 0.7619 a 0.7619, la Recall da 0.1032 a 0.1032, l'F1 da 0.1818 a 0.1818. Il tempo passa da 59.91 s a 35.58 s (Speedup +40.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
