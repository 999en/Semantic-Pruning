# Benchmark RENUVER — restaurant_206_3, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_206_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_206_3.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_206_3_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 291 | -154 (34.6%) |
| Precision | 0.8667 | 0.8667 | +0.0000 |
| Recall | 0.1893 | 0.1893 | +0.0000 |
| F1-Score | 0.3108 | 0.3108 | +0.0000 |
| Tempo (s) | 132.93 | 49.66 | -62.6% |
| Speedup | — | +62.6% | — |
| Pruning Ratio | — | 34.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 206 | 206 |
| Celle imputate | 45 | 45 |
| Celle corrette | 39 | 39 |

## Lettura del risultato

A soglia 9 il pruning elimina 154 regole su 445 (34.6%). La Precision passa da 0.8667 a 0.8667, la Recall da 0.1893 a 0.1893, l'F1 da 0.3108 a 0.3108. Il tempo passa da 132.93 s a 49.66 s (Speedup +62.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
