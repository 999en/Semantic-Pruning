# Benchmark RENUVER — restaurant_155_4, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_4.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_4_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 322 | -123 (27.6%) |
| Precision | 0.8889 | 0.8889 | +0.0000 |
| Recall | 0.1548 | 0.1548 | +0.0000 |
| F1-Score | 0.2637 | 0.2637 | +0.0000 |
| Tempo (s) | 112.03 | 75.42 | -32.7% |
| Speedup | — | +32.7% | — |
| Pruning Ratio | — | 27.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 27 | 27 |
| Celle corrette | 24 | 24 |

## Lettura del risultato

A soglia 9 il pruning elimina 123 regole su 445 (27.6%). La Precision passa da 0.8889 a 0.8889, la Recall da 0.1548 a 0.1548, l'F1 da 0.2637 a 0.2637. Il tempo passa da 112.03 s a 75.42 s (Speedup +32.7%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
