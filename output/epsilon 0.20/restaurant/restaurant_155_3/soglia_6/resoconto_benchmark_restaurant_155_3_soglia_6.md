# Benchmark RENUVER — restaurant_155_3, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_3.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_3_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 85 | -39 (31.5%) |
| Precision | 0.8462 | 0.8462 | +0.0000 |
| Recall | 0.1419 | 0.1419 | +0.0000 |
| F1-Score | 0.2431 | 0.2431 | +0.0000 |
| Tempo (s) | 42.47 | 22.10 | -48.0% |
| Speedup | — | +48.0% | — |
| Pruning Ratio | — | 31.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 26 | 26 |
| Celle corrette | 22 | 22 |

## Lettura del risultato

A soglia 6 il pruning elimina 39 regole su 124 (31.5%). La Precision passa da 0.8462 a 0.8462, la Recall da 0.1419 a 0.1419, l'F1 da 0.2431 a 0.2431. Il tempo passa da 42.47 s a 22.10 s (Speedup +48.0%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
