# Benchmark RENUVER — restaurant_2074_1, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_2074_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_2074_1.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_3_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_2074_1_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 25 | 21 | -4 (16.0%) |
| Precision | 0.6000 | 0.4595 | -0.1405 |
| Recall | 0.0145 | 0.0082 | -0.0063 |
| F1-Score | 0.0282 | 0.0161 | -0.0121 |
| Tempo (s) | 7.75 | 5.77 | -25.6% |
| Speedup | — | +25.6% | — |
| Pruning Ratio | — | 16.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 2074 | 2074 |
| Celle imputate | 50 | 37 |
| Celle corrette | 30 | 17 |

## Lettura del risultato

A soglia 3 il pruning elimina 4 regole su 25 (16.0%). La Precision passa da 0.6000 a 0.4595, la Recall da 0.0145 a 0.0082, l'F1 da 0.0282 a 0.0161. Il tempo passa da 7.75 s a 5.77 s (Speedup +25.6%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
