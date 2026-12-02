# Benchmark RENUVER — restaurant_259_1, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_259_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_259_1.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_259_1_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 250 | -195 (43.8%) |
| Precision | 0.7917 | 0.7917 | +0.0000 |
| Recall | 0.1467 | 0.1467 | +0.0000 |
| F1-Score | 0.2476 | 0.2476 | +0.0000 |
| Tempo (s) | 135.98 | 46.21 | -66.0% |
| Speedup | — | +66.0% | — |
| Pruning Ratio | — | 43.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 259 | 259 |
| Celle imputate | 48 | 48 |
| Celle corrette | 38 | 38 |

## Lettura del risultato

A soglia 9 il pruning elimina 195 regole su 445 (43.8%). La Precision passa da 0.7917 a 0.7917, la Recall da 0.1467 a 0.1467, l'F1 da 0.2476 a 0.2476. Il tempo passa da 135.98 s a 46.21 s (Speedup +66.0%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
