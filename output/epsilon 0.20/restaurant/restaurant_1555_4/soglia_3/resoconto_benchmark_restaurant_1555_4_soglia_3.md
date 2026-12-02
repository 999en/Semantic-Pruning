# Benchmark RENUVER — restaurant_1555_4, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1555_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1555_4.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1555_4_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 18 | -7 (28.0%) |
| Precision | 0.5833 | 0.5833 | +0.0000 |
| Recall | 0.0225 | 0.0225 | +0.0000 |
| F1-Score | 0.0433 | 0.0433 | +0.0000 |
| Tempo (s) | 8.66 | 7.87 | -9.1% |
| Speedup | — | +9.1% | — |
| Pruning Ratio | — | 28.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1555 | 1555 |
| Celle imputate | 60 | 60 |
| Celle corrette | 35 | 35 |

## Lettura del risultato

A soglia 3 il pruning elimina 7 regole su 25 (28.0%). La Precision passa da 0.5833 a 0.5833, la Recall da 0.0225 a 0.0225, l'F1 da 0.0433 a 0.0433. Il tempo passa da 8.66 s a 7.87 s (Speedup +9.1%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
