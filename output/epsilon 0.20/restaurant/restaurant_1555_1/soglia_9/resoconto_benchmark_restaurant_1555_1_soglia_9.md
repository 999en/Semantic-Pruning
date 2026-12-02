# Benchmark RENUVER — restaurant_1555_1, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1555_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1555_1.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1555_1_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 278 | -167 (37.5%) |
| Precision | 0.7015 | 0.6767 | -0.0248 |
| Recall | 0.0605 | 0.0579 | -0.0026 |
| F1-Score | 0.1113 | 0.1066 | -0.0047 |
| Tempo (s) | 129.66 | 53.39 | -58.8% |
| Speedup | — | +58.8% | — |
| Pruning Ratio | — | 37.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1555 | 1555 |
| Celle imputate | 134 | 133 |
| Celle corrette | 94 | 90 |

## Lettura del risultato

A soglia 9 il pruning elimina 167 regole su 445 (37.5%). La Precision passa da 0.7015 a 0.6767, la Recall da 0.0605 a 0.0579, l'F1 da 0.1113 a 0.1066. Il tempo passa da 129.66 s a 53.39 s (Speedup +58.8%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
