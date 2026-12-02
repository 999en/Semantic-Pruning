# Benchmark RENUVER — restaurant_155_1, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_1.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_1_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 18 | -7 (28.0%) |
| Precision | 0.6000 | 0.6000 | +0.0000 |
| Recall | 0.0387 | 0.0387 | +0.0000 |
| F1-Score | 0.0727 | 0.0727 | +0.0000 |
| Tempo (s) | 8.79 | 7.67 | -12.8% |
| Speedup | — | +12.8% | — |
| Pruning Ratio | — | 28.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 10 | 10 |
| Celle corrette | 6 | 6 |

## Lettura del risultato

A soglia 3 il pruning elimina 7 regole su 25 (28.0%). La Precision passa da 0.6000 a 0.6000, la Recall da 0.0387 a 0.0387, l'F1 da 0.0727 a 0.0727. Il tempo passa da 8.79 s a 7.67 s (Speedup +12.8%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
