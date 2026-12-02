# Benchmark RENUVER — restaurant_1555_5, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1555_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1555_5.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1555_5_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 91 | -33 (26.6%) |
| Precision | 0.7250 | 0.7162 | -0.0088 |
| Recall | 0.0373 | 0.0341 | -0.0032 |
| F1-Score | 0.0709 | 0.0651 | -0.0059 |
| Tempo (s) | 36.56 | 16.85 | -53.9% |
| Speedup | — | +53.9% | — |
| Pruning Ratio | — | 26.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1555 | 1555 |
| Celle imputate | 80 | 74 |
| Celle corrette | 58 | 53 |

## Lettura del risultato

A soglia 6 il pruning elimina 33 regole su 124 (26.6%). La Precision passa da 0.7250 a 0.7162, la Recall da 0.0373 a 0.0341, l'F1 da 0.0709 a 0.0651. Il tempo passa da 36.56 s a 16.85 s (Speedup +53.9%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
