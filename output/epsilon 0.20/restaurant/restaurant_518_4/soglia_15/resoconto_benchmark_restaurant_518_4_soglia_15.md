# Benchmark RENUVER — restaurant_518_4, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_518_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_518_4.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_518_4_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1394 | -567 (28.9%) |
| Precision | 0.4213 | 0.4068 | -0.0146 |
| Recall | 0.1448 | 0.1390 | -0.0058 |
| F1-Score | 0.2155 | 0.2072 | -0.0083 |
| Tempo (s) | 1571.95 | 1106.36 | -29.6% |
| Speedup | — | +29.6% | — |
| Pruning Ratio | — | 28.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 518 | 518 |
| Celle imputate | 178 | 177 |
| Celle corrette | 75 | 72 |

## Lettura del risultato

A soglia 15 il pruning elimina 567 regole su 1961 (28.9%). La Precision passa da 0.4213 a 0.4068, la Recall da 0.1448 a 0.1390, l'F1 da 0.2155 a 0.2072. Il tempo passa da 1571.95 s a 1106.36 s (Speedup +29.6%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
