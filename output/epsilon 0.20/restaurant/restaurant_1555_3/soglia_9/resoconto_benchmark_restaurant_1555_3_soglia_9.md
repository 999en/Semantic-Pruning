# Benchmark RENUVER — restaurant_1555_3, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1555_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1555_3.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1555_3_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 267 | -178 (40.0%) |
| Precision | 0.6667 | 0.6496 | -0.0171 |
| Recall | 0.0514 | 0.0489 | -0.0026 |
| F1-Score | 0.0955 | 0.0909 | -0.0046 |
| Tempo (s) | 116.42 | 60.62 | -47.9% |
| Speedup | — | +47.9% | — |
| Pruning Ratio | — | 40.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1555 | 1555 |
| Celle imputate | 120 | 117 |
| Celle corrette | 80 | 76 |

## Lettura del risultato

A soglia 9 il pruning elimina 178 regole su 445 (40.0%). La Precision passa da 0.6667 a 0.6496, la Recall da 0.0514 a 0.0489, l'F1 da 0.0955 a 0.0909. Il tempo passa da 116.42 s a 60.62 s (Speedup +47.9%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
