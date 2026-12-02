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
| N. regole | 1961 | 1246 | -715 (36.5%) |
| Precision | 0.3188 | 0.3030 | -0.0158 |
| Recall | 0.1419 | 0.1290 | -0.0129 |
| F1-Score | 0.1964 | 0.1810 | -0.0154 |
| Tempo (s) | 842.42 | 488.89 | -42.0% |
| Speedup | — | +42.0% | — |
| Pruning Ratio | — | 36.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 69 | 66 |
| Celle corrette | 22 | 20 |

## Lettura del risultato

A soglia 15 il pruning elimina 715 regole su 1961 (36.5%). La Precision passa da 0.3188 a 0.3030, la Recall da 0.1419 a 0.1290, l'F1 da 0.1964 a 0.1810. Il tempo passa da 842.42 s a 488.89 s (Speedup +42.0%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
