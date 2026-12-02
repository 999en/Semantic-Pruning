# Benchmark RENUVER — restaurant_206_1, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_206_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_206_1.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_206_1_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 19 | -6 (24.0%) |
| Precision | 0.8000 | 0.8000 | +0.0000 |
| Recall | 0.0583 | 0.0583 | +0.0000 |
| F1-Score | 0.1086 | 0.1086 | +0.0000 |
| Tempo (s) | 11.83 | 9.81 | -17.0% |
| Speedup | — | +17.0% | — |
| Pruning Ratio | — | 24.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 206 | 206 |
| Celle imputate | 15 | 15 |
| Celle corrette | 12 | 12 |

## Lettura del risultato

A soglia 3 il pruning elimina 6 regole su 25 (24.0%). La Precision passa da 0.8000 a 0.8000, la Recall da 0.0583 a 0.0583, l'F1 da 0.1086 a 0.1086. Il tempo passa da 11.83 s a 9.81 s (Speedup +17.0%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
