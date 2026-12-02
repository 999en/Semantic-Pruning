# Benchmark RENUVER — restaurant_155_2, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_2.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_2_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 15 | -10 (40.0%) |
| Precision | 0.5385 | 0.5385 | +0.0000 |
| Recall | 0.0452 | 0.0452 | +0.0000 |
| F1-Score | 0.0833 | 0.0833 | +0.0000 |
| Tempo (s) | 9.16 | 8.09 | -11.7% |
| Speedup | — | +11.7% | — |
| Pruning Ratio | — | 40.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 13 | 13 |
| Celle corrette | 7 | 7 |

## Lettura del risultato

A soglia 3 il pruning elimina 10 regole su 25 (40.0%). La Precision passa da 0.5385 a 0.5385, la Recall da 0.0452 a 0.0452, l'F1 da 0.0833 a 0.0833. Il tempo passa da 9.16 s a 8.09 s (Speedup +11.7%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
