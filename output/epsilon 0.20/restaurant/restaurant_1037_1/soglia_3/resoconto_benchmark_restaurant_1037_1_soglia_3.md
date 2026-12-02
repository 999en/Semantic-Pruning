# Benchmark RENUVER — restaurant_1037_1, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1037_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1037_1.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1037_1_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 20 | -5 (20.0%) |
| Precision | 0.6552 | 0.6552 | +0.0000 |
| Recall | 0.0366 | 0.0366 | +0.0000 |
| F1-Score | 0.0694 | 0.0694 | +0.0000 |
| Tempo (s) | 9.99 | 8.29 | -17.1% |
| Speedup | — | +17.1% | — |
| Pruning Ratio | — | 20.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1037 | 1037 |
| Celle imputate | 58 | 58 |
| Celle corrette | 38 | 38 |

## Lettura del risultato

A soglia 3 il pruning elimina 5 regole su 25 (20.0%). La Precision passa da 0.6552 a 0.6552, la Recall da 0.0366 a 0.0366, l'F1 da 0.0694 a 0.0694. Il tempo passa da 9.99 s a 8.29 s (Speedup +17.1%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
