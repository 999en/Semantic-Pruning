# Benchmark RENUVER — restaurant_1555_4, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1555_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1555_4.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1555_4_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 64 | -60 (48.4%) |
| Precision | 0.6344 | 0.6196 | -0.0148 |
| Recall | 0.0379 | 0.0367 | -0.0013 |
| F1-Score | 0.0716 | 0.0692 | -0.0024 |
| Tempo (s) | 38.79 | 15.54 | -59.9% |
| Speedup | — | +59.9% | — |
| Pruning Ratio | — | 48.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1555 | 1555 |
| Celle imputate | 93 | 92 |
| Celle corrette | 59 | 57 |

## Lettura del risultato

A soglia 6 il pruning elimina 60 regole su 124 (48.4%). La Precision passa da 0.6344 a 0.6196, la Recall da 0.0379 a 0.0367, l'F1 da 0.0716 a 0.0692. Il tempo passa da 38.79 s a 15.54 s (Speedup +59.9%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
