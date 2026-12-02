# Benchmark RENUVER — restaurant_155_3, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_155_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_155_3.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_155_3_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 302 | -143 (32.1%) |
| Precision | 0.9444 | 0.9189 | -0.0255 |
| Recall | 0.2194 | 0.2194 | +0.0000 |
| F1-Score | 0.3560 | 0.3542 | -0.0019 |
| Tempo (s) | 96.01 | 43.97 | -54.2% |
| Speedup | — | +54.2% | — |
| Pruning Ratio | — | 32.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 155 | 155 |
| Celle imputate | 36 | 37 |
| Celle corrette | 34 | 34 |

## Lettura del risultato

A soglia 9 il pruning elimina 143 regole su 445 (32.1%). La Precision passa da 0.9444 a 0.9189, la Recall da 0.2194 a 0.2194, l'F1 da 0.3560 a 0.3542. Il tempo passa da 96.01 s a 43.97 s (Speedup +54.2%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
