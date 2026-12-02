# Benchmark RENUVER — restaurant_1555_1, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1555_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1555_1.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1555_1_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1282 | -679 (34.6%) |
| Precision | 0.4932 | 0.4902 | -0.0030 |
| Recall | 0.1633 | 0.1608 | -0.0026 |
| F1-Score | 0.2454 | 0.2421 | -0.0033 |
| Tempo (s) | 2452.60 | 1540.10 | -37.2% |
| Speedup | — | +37.2% | — |
| Pruning Ratio | — | 34.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1555 | 1555 |
| Celle imputate | 515 | 510 |
| Celle corrette | 254 | 250 |

## Lettura del risultato

A soglia 15 il pruning elimina 679 regole su 1961 (34.6%). La Precision passa da 0.4932 a 0.4902, la Recall da 0.1633 a 0.1608, l'F1 da 0.2454 a 0.2421. Il tempo passa da 2452.60 s a 1540.10 s (Speedup +37.2%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
