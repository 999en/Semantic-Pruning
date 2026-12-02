# Benchmark RENUVER — restaurant_259_2, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_259_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_259_2.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_259_2_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 21 | -4 (16.0%) |
| Precision | 0.7273 | 0.7273 | +0.0000 |
| Recall | 0.0309 | 0.0309 | +0.0000 |
| F1-Score | 0.0593 | 0.0593 | +0.0000 |
| Tempo (s) | 8.88 | 6.66 | -25.0% |
| Speedup | — | +25.0% | — |
| Pruning Ratio | — | 16.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 259 | 259 |
| Celle imputate | 11 | 11 |
| Celle corrette | 8 | 8 |

## Lettura del risultato

A soglia 3 il pruning elimina 4 regole su 25 (16.0%). La Precision passa da 0.7273 a 0.7273, la Recall da 0.0309 a 0.0309, l'F1 da 0.0593 a 0.0593. Il tempo passa da 8.88 s a 6.66 s (Speedup +25.0%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
