# Benchmark RENUVER — restaurant_518_2, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_518_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_518_2.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_518_2_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 18 | -7 (28.0%) |
| Precision | 0.6000 | 0.5238 | -0.0762 |
| Recall | 0.0290 | 0.0212 | -0.0077 |
| F1-Score | 0.0552 | 0.0408 | -0.0144 |
| Tempo (s) | 11.85 | 8.70 | -26.6% |
| Speedup | — | +26.6% | — |
| Pruning Ratio | — | 28.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 518 | 518 |
| Celle imputate | 25 | 21 |
| Celle corrette | 15 | 11 |

## Lettura del risultato

A soglia 3 il pruning elimina 7 regole su 25 (28.0%). La Precision passa da 0.6000 a 0.5238, la Recall da 0.0290 a 0.0212, l'F1 da 0.0552 a 0.0408. Il tempo passa da 11.85 s a 8.70 s (Speedup +26.6%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
