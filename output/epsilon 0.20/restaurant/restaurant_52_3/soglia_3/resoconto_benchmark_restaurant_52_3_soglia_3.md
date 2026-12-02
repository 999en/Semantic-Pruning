# Benchmark RENUVER — restaurant_52_3, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_52_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_52_3.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_52_3_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 23 | -2 (8.0%) |
| Precision | 0.3333 | 0.3333 | +0.0000 |
| Recall | 0.0192 | 0.0192 | +0.0000 |
| F1-Score | 0.0364 | 0.0364 | +0.0000 |
| Tempo (s) | 9.08 | 7.69 | -15.3% |
| Speedup | — | +15.3% | — |
| Pruning Ratio | — | 8.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 52 | 52 |
| Celle imputate | 3 | 3 |
| Celle corrette | 1 | 1 |

## Lettura del risultato

A soglia 3 il pruning elimina 2 regole su 25 (8.0%). La Precision passa da 0.3333 a 0.3333, la Recall da 0.0192 a 0.0192, l'F1 da 0.0364 a 0.0364. Il tempo passa da 9.08 s a 7.69 s (Speedup +15.3%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
