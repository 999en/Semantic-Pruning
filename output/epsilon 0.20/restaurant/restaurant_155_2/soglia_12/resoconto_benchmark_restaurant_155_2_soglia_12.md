# Benchmark RENUVER — restaurant_155_2, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_2.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_2_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 724 | -538 (42.6%) |
| Precision | 0.7021 | 0.6383 | -0.0638 |
| Recall | 0.2129 | 0.1935 | -0.0194 |
| F1-Score | 0.3267 | 0.2970 | -0.0297 |
| Tempo (s) | 369.05 | 212.62 | -42.4% |
| Speedup | — | +42.4% | — |
| Pruning Ratio | — | 42.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 47 | 47 |
| Celle corrette | 33 | 30 |

## Lettura del risultato

A soglia 12 il pruning elimina 538 regole su 1262 (42.6%). La Precision passa da 0.7021 a 0.6383, la Recall da 0.2129 a 0.1935, l'F1 da 0.3267 a 0.2970. Il tempo passa da 369.05 s a 212.62 s (Speedup +42.4%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
