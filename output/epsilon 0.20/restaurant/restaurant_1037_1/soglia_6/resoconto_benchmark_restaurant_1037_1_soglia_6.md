# Benchmark RENUVER — restaurant_1037_1, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1037_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1037_1.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1037_1_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 72 | -52 (41.9%) |
| Precision | 0.6633 | 0.6633 | +0.0000 |
| Recall | 0.0627 | 0.0627 | +0.0000 |
| F1-Score | 0.1145 | 0.1145 | +0.0000 |
| Tempo (s) | 45.67 | 19.96 | -56.3% |
| Speedup | — | +56.3% | — |
| Pruning Ratio | — | 41.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1037 | 1037 |
| Celle imputate | 98 | 98 |
| Celle corrette | 65 | 65 |

## Lettura del risultato

A soglia 6 il pruning elimina 52 regole su 124 (41.9%). La Precision passa da 0.6633 a 0.6633, la Recall da 0.0627 a 0.0627, l'F1 da 0.1145 a 0.1145. Il tempo passa da 45.67 s a 19.96 s (Speedup +56.3%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
