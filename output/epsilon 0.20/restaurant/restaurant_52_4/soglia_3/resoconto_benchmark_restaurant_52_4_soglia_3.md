# Benchmark RENUVER — restaurant_52_4, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_52_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_52_4.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_52_4_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 19 | -6 (24.0%) |
| Precision | 0.5000 | 0.5000 | +0.0000 |
| Recall | 0.0192 | 0.0192 | +0.0000 |
| F1-Score | 0.0370 | 0.0370 | +0.0000 |
| Tempo (s) | 9.01 | 5.82 | -35.4% |
| Speedup | — | +35.4% | — |
| Pruning Ratio | — | 24.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 52 | 52 |
| Celle imputate | 2 | 2 |
| Celle corrette | 1 | 1 |

## Lettura del risultato

A soglia 3 il pruning elimina 6 regole su 25 (24.0%). La Precision passa da 0.5000 a 0.5000, la Recall da 0.0192 a 0.0192, l'F1 da 0.0370 a 0.0370. Il tempo passa da 9.01 s a 5.82 s (Speedup +35.4%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
