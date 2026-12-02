# Benchmark RENUVER — restaurant_155_4, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_4.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_4_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 22 | -3 (12.0%) |
| Precision | 0.6667 | 0.6667 | +0.0000 |
| Recall | 0.0387 | 0.0387 | +0.0000 |
| F1-Score | 0.0732 | 0.0732 | +0.0000 |
| Tempo (s) | 10.25 | 9.29 | -9.4% |
| Speedup | — | +9.4% | — |
| Pruning Ratio | — | 12.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 9 | 9 |
| Celle corrette | 6 | 6 |

## Lettura del risultato

A soglia 3 il pruning elimina 3 regole su 25 (12.0%). La Precision passa da 0.6667 a 0.6667, la Recall da 0.0387 a 0.0387, l'F1 da 0.0732 a 0.0732. Il tempo passa da 10.25 s a 9.29 s (Speedup +9.4%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
