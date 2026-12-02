# Benchmark RENUVER — restaurant_1037_4, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1037_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1037_4.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1037_4_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 21 | -4 (16.0%) |
| Precision | 0.6279 | 0.5429 | -0.0850 |
| Recall | 0.0260 | 0.0183 | -0.0077 |
| F1-Score | 0.0500 | 0.0354 | -0.0146 |
| Tempo (s) | 9.56 | 7.50 | -21.6% |
| Speedup | — | +21.6% | — |
| Pruning Ratio | — | 16.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1037 | 1037 |
| Celle imputate | 43 | 35 |
| Celle corrette | 27 | 19 |

## Lettura del risultato

A soglia 3 il pruning elimina 4 regole su 25 (16.0%). La Precision passa da 0.6279 a 0.5429, la Recall da 0.0260 a 0.0183, l'F1 da 0.0500 a 0.0354. Il tempo passa da 9.56 s a 7.50 s (Speedup +21.6%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
