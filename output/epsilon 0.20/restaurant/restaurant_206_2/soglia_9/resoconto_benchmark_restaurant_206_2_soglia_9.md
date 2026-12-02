# Benchmark RENUVER — restaurant_206_2, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_206_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_206_2.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_206_2_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 284 | -161 (36.2%) |
| Precision | 0.9048 | 0.9048 | +0.0000 |
| Recall | 0.1845 | 0.1845 | +0.0000 |
| F1-Score | 0.3065 | 0.3065 | +0.0000 |
| Tempo (s) | 132.68 | 48.09 | -63.8% |
| Speedup | — | +63.8% | — |
| Pruning Ratio | — | 36.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 206 | 206 |
| Celle imputate | 42 | 42 |
| Celle corrette | 38 | 38 |

## Lettura del risultato

A soglia 9 il pruning elimina 161 regole su 445 (36.2%). La Precision passa da 0.9048 a 0.9048, la Recall da 0.1845 a 0.1845, l'F1 da 0.3065 a 0.3065. Il tempo passa da 132.68 s a 48.09 s (Speedup +63.8%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
