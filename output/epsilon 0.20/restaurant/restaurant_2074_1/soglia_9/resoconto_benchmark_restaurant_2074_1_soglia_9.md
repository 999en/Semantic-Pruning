# Benchmark RENUVER — restaurant_2074_1, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_2074_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_2074_1.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_2074_1_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 329 | -116 (26.1%) |
| Precision | 0.5781 | 0.5703 | -0.0078 |
| Recall | 0.0357 | 0.0352 | -0.0005 |
| F1-Score | 0.0672 | 0.0663 | -0.0009 |
| Tempo (s) | 98.32 | 56.80 | -42.2% |
| Speedup | — | +42.2% | — |
| Pruning Ratio | — | 26.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 2074 | 2074 |
| Celle imputate | 128 | 128 |
| Celle corrette | 74 | 73 |

## Lettura del risultato

A soglia 9 il pruning elimina 116 regole su 445 (26.1%). La Precision passa da 0.5781 a 0.5703, la Recall da 0.0357 a 0.0352, l'F1 da 0.0672 a 0.0663. Il tempo passa da 98.32 s a 56.80 s (Speedup +42.2%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
