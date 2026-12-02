# Benchmark RENUVER — restaurant_155_1, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_1.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_1_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1146 | -815 (41.6%) |
| Precision | 0.3051 | 0.3051 | +0.0000 |
| Recall | 0.1161 | 0.1161 | +0.0000 |
| F1-Score | 0.1682 | 0.1682 | +0.0000 |
| Tempo (s) | 692.93 | 430.84 | -37.8% |
| Speedup | — | +37.8% | — |
| Pruning Ratio | — | 41.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 59 | 59 |
| Celle corrette | 18 | 18 |

## Lettura del risultato

A soglia 15 il pruning elimina 815 regole su 1961 (41.6%). La Precision passa da 0.3051 a 0.3051, la Recall da 0.1161 a 0.1161, l'F1 da 0.1682 a 0.1682. Il tempo passa da 692.93 s a 430.84 s (Speedup +37.8%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
