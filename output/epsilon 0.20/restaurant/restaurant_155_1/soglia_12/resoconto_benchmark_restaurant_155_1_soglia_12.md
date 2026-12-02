# Benchmark RENUVER — restaurant_155_1, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_1.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_1_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 759 | -503 (39.9%) |
| Precision | 0.7727 | 0.7111 | -0.0616 |
| Recall | 0.2194 | 0.2065 | -0.0129 |
| F1-Score | 0.3417 | 0.3200 | -0.0217 |
| Tempo (s) | 419.97 | 294.08 | -30.0% |
| Speedup | — | +30.0% | — |
| Pruning Ratio | — | 39.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 44 | 45 |
| Celle corrette | 34 | 32 |

## Lettura del risultato

A soglia 12 il pruning elimina 503 regole su 1262 (39.9%). La Precision passa da 0.7727 a 0.7111, la Recall da 0.2194 a 0.2065, l'F1 da 0.3417 a 0.3200. Il tempo passa da 419.97 s a 294.08 s (Speedup +30.0%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
