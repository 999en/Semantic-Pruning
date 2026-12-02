# Benchmark RENUVER — restaurant_1555_3, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1555_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1555_3.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1555_3_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 844 | -418 (33.1%) |
| Precision | 0.6760 | 0.6648 | -0.0112 |
| Recall | 0.1556 | 0.1518 | -0.0039 |
| F1-Score | 0.2530 | 0.2471 | -0.0059 |
| Tempo (s) | 1163.22 | 821.73 | -29.4% |
| Speedup | — | +29.4% | — |
| Pruning Ratio | — | 33.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1555 | 1555 |
| Celle imputate | 358 | 355 |
| Celle corrette | 242 | 236 |

## Lettura del risultato

A soglia 12 il pruning elimina 418 regole su 1262 (33.1%). La Precision passa da 0.6760 a 0.6648, la Recall da 0.1556 a 0.1518, l'F1 da 0.2530 a 0.2471. Il tempo passa da 1163.22 s a 821.73 s (Speedup +29.4%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
