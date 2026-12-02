# Benchmark RENUVER — restaurant_155_5, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_5.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_5_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1052 | -909 (46.4%) |
| Precision | 0.3188 | 0.3030 | -0.0158 |
| Recall | 0.1419 | 0.1290 | -0.0129 |
| F1-Score | 0.1964 | 0.1810 | -0.0154 |
| Tempo (s) | 1464.61 | 693.58 | -52.6% |
| Speedup | — | +52.6% | — |
| Pruning Ratio | — | 46.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 69 | 66 |
| Celle corrette | 22 | 20 |

## Lettura del risultato

A soglia 15 il pruning elimina 909 regole su 1961 (46.4%). La Precision passa da 0.3188 a 0.3030, la Recall da 0.1419 a 0.1290, l'F1 da 0.1964 a 0.1810. Il tempo passa da 1464.61 s a 693.58 s (Speedup +52.6%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
