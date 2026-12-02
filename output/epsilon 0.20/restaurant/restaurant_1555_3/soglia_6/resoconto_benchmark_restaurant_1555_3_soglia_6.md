# Benchmark RENUVER — restaurant_1555_3, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1555_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1555_3.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1555_3_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 82 | -42 (33.9%) |
| Precision | 0.6875 | 0.6739 | -0.0136 |
| Recall | 0.0424 | 0.0399 | -0.0026 |
| F1-Score | 0.0800 | 0.0753 | -0.0047 |
| Tempo (s) | 39.52 | 25.20 | -36.2% |
| Speedup | — | +36.2% | — |
| Pruning Ratio | — | 33.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1555 | 1555 |
| Celle imputate | 96 | 92 |
| Celle corrette | 66 | 62 |

## Lettura del risultato

A soglia 6 il pruning elimina 42 regole su 124 (33.9%). La Precision passa da 0.6875 a 0.6739, la Recall da 0.0424 a 0.0399, l'F1 da 0.0800 a 0.0753. Il tempo passa da 39.52 s a 25.20 s (Speedup +36.2%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
