# Benchmark RENUVER — restaurant_52_2, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_52_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_52_2.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_52_2_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 71 | -53 (42.7%) |
| Precision | 0.8571 | 0.8571 | +0.0000 |
| Recall | 0.1154 | 0.1154 | +0.0000 |
| F1-Score | 0.2034 | 0.2034 | +0.0000 |
| Tempo (s) | 44.20 | 6.26 | -85.8% |
| Speedup | — | +85.8% | — |
| Pruning Ratio | — | 42.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 52 | 52 |
| Celle imputate | 7 | 7 |
| Celle corrette | 6 | 6 |

## Lettura del risultato

A soglia 6 il pruning elimina 53 regole su 124 (42.7%). La Precision passa da 0.8571 a 0.8571, la Recall da 0.1154 a 0.1154, l'F1 da 0.2034 a 0.2034. Il tempo passa da 44.20 s a 6.26 s (Speedup +85.8%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
