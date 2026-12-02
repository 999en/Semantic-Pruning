# Benchmark RENUVER — restaurant_2074_4, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_2074_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_2074_4.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_9_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_2074_4_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 445 | 304 | -141 (31.7%) |
| Precision | 0.2138 | 0.2148 | +0.0010 |
| Recall | 0.0284 | 0.0280 | -0.0005 |
| F1-Score | 0.0502 | 0.0495 | -0.0007 |
| Tempo (s) | 141.31 | 115.88 | -18.0% |
| Speedup | — | +18.0% | — |
| Pruning Ratio | — | 31.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 2074 | 2074 |
| Celle imputate | 276 | 270 |
| Celle corrette | 59 | 58 |

## Lettura del risultato

A soglia 9 il pruning elimina 141 regole su 445 (31.7%). La Precision passa da 0.2138 a 0.2148, la Recall da 0.0284 a 0.0280, l'F1 da 0.0502 a 0.0495. Il tempo passa da 141.31 s a 115.88 s (Speedup +18.0%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
