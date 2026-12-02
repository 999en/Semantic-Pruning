# Benchmark RENUVER — restaurant_52_3, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_52_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_52_3.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_52_3_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1357 | -604 (30.8%) |
| Precision | 0.2778 | 0.2778 | +0.0000 |
| Recall | 0.0962 | 0.0962 | +0.0000 |
| F1-Score | 0.1429 | 0.1429 | +0.0000 |
| Tempo (s) | 419.67 | 359.55 | -14.3% |
| Speedup | — | +14.3% | — |
| Pruning Ratio | — | 30.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 52 | 52 |
| Celle imputate | 18 | 18 |
| Celle corrette | 5 | 5 |

## Lettura del risultato

A soglia 15 il pruning elimina 604 regole su 1961 (30.8%). La Precision passa da 0.2778 a 0.2778, la Recall da 0.0962 a 0.0962, l'F1 da 0.1429 a 0.1429. Il tempo passa da 419.67 s a 359.55 s (Speedup +14.3%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
