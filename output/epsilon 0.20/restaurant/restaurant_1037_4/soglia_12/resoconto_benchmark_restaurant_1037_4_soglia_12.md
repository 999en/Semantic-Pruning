# Benchmark RENUVER — restaurant_1037_4, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_1037_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_1037_4.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_1037_4_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 855 | -407 (32.3%) |
| Precision | 0.6593 | 0.6484 | -0.0110 |
| Recall | 0.1736 | 0.1707 | -0.0029 |
| F1-Score | 0.2748 | 0.2702 | -0.0046 |
| Tempo (s) | 1178.90 | 839.56 | -28.8% |
| Speedup | — | +28.8% | — |
| Pruning Ratio | — | 32.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 1037 | 1037 |
| Celle imputate | 273 | 273 |
| Celle corrette | 180 | 177 |

## Lettura del risultato

A soglia 12 il pruning elimina 407 regole su 1262 (32.3%). La Precision passa da 0.6593 a 0.6484, la Recall da 0.1736 a 0.1707, l'F1 da 0.2748 a 0.2702. Il tempo passa da 1178.90 s a 839.56 s (Speedup +28.8%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
