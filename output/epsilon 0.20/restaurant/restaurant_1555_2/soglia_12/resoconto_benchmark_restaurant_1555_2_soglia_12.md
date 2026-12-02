# Benchmark RENUVER — restaurant_1555_2, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1555_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1555_2.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1555_2_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 786 | -476 (37.7%) |
| Precision | 0.6484 | 0.6519 | +0.0035 |
| Recall | 0.1601 | 0.1614 | +0.0013 |
| F1-Score | 0.2568 | 0.2588 | +0.0019 |
| Tempo (s) | 1089.77 | 695.87 | -36.1% |
| Speedup | — | +36.1% | — |
| Pruning Ratio | — | 37.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1555 | 1555 |
| Celle imputate | 384 | 385 |
| Celle corrette | 249 | 251 |

## Lettura del risultato

A soglia 12 il pruning elimina 476 regole su 1262 (37.7%). La Precision passa da 0.6484 a 0.6519, la Recall da 0.1601 a 0.1614, l'F1 da 0.2568 a 0.2588. Il tempo passa da 1089.77 s a 695.87 s (Speedup +36.1%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
