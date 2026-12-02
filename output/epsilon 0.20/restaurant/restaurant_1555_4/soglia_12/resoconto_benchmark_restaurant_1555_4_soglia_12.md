# Benchmark RENUVER — restaurant_1555_4, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1555_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1555_4.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1555_4_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 753 | -509 (40.3%) |
| Precision | 0.6523 | 0.6694 | +0.0171 |
| Recall | 0.1556 | 0.1576 | +0.0019 |
| F1-Score | 0.2513 | 0.2551 | +0.0038 |
| Tempo (s) | 1153.70 | 730.86 | -36.7% |
| Speedup | — | +36.7% | — |
| Pruning Ratio | — | 40.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1555 | 1555 |
| Celle imputate | 371 | 366 |
| Celle corrette | 242 | 245 |

## Lettura del risultato

A soglia 12 il pruning elimina 509 regole su 1262 (40.3%). La Precision passa da 0.6523 a 0.6694, la Recall da 0.1556 a 0.1576, l'F1 da 0.2513 a 0.2551. Il tempo passa da 1153.70 s a 730.86 s (Speedup +36.7%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
