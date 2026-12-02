# Benchmark RENUVER — restaurant_259_5, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_259_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_259_5.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_15_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_259_5_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1961 | 1385 | -576 (29.4%) |
| Precision | 0.4352 | 0.4220 | -0.0132 |
| Recall | 0.1815 | 0.1776 | -0.0039 |
| F1-Score | 0.2561 | 0.2500 | -0.0061 |
| Tempo (s) | 1348.78 | 922.99 | -31.6% |
| Speedup | — | +31.6% | — |
| Pruning Ratio | — | 29.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 259 | 259 |
| Celle imputate | 108 | 109 |
| Celle corrette | 47 | 46 |

## Lettura del risultato

A soglia 15 il pruning elimina 576 regole su 1961 (29.4%). La Precision passa da 0.4352 a 0.4220, la Recall da 0.1815 a 0.1776, l'F1 da 0.2561 a 0.2500. Il tempo passa da 1348.78 s a 922.99 s (Speedup +31.6%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
