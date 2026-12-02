# Benchmark RENUVER — restaurant_104_3, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_104_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_104_3.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_104_3_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 15 | -10 (40.0%) |
| Precision | 0.6667 | 0.6667 | +0.0000 |
| Recall | 0.0192 | 0.0192 | +0.0000 |
| F1-Score | 0.0374 | 0.0374 | +0.0000 |
| Tempo (s) | 8.90 | 7.19 | -19.1% |
| Speedup | — | +19.1% | — |
| Pruning Ratio | — | 40.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 104 | 104 |
| Celle imputate | 3 | 3 |
| Celle corrette | 2 | 2 |

## Lettura del risultato

A soglia 3 il pruning elimina 10 regole su 25 (40.0%). La Precision passa da 0.6667 a 0.6667, la Recall da 0.0192 a 0.0192, l'F1 da 0.0374 a 0.0374. Il tempo passa da 8.90 s a 7.19 s (Speedup +19.1%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
