# Benchmark RENUVER — restaurant_518_1, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_518_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_518_1.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_518_1_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 847 | -415 (32.9%) |
| Precision | 0.7357 | 0.7338 | -0.0019 |
| Recall | 0.1988 | 0.1969 | -0.0019 |
| F1-Score | 0.3131 | 0.3105 | -0.0026 |
| Tempo (s) | 1166.14 | 864.34 | -25.9% |
| Speedup | — | +25.9% | — |
| Pruning Ratio | — | 32.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 518 | 518 |
| Celle imputate | 140 | 139 |
| Celle corrette | 103 | 102 |

## Lettura del risultato

A soglia 12 il pruning elimina 415 regole su 1262 (32.9%). La Precision passa da 0.7357 a 0.7338, la Recall da 0.1988 a 0.1969, l'F1 da 0.3131 a 0.3105. Il tempo passa da 1166.14 s a 864.34 s (Speedup +25.9%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
