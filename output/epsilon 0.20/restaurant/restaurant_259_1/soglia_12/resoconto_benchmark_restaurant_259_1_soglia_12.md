# Benchmark RENUVER — restaurant_259_1, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_259_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_259_1.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_12_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_259_1_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1262 | 796 | -466 (36.9%) |
| Precision | 0.6628 | 0.6395 | -0.0233 |
| Recall | 0.2201 | 0.2124 | -0.0077 |
| F1-Score | 0.3304 | 0.3188 | -0.0116 |
| Tempo (s) | 727.91 | 482.72 | -33.7% |
| Speedup | — | +33.7% | — |
| Pruning Ratio | — | 36.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 259 | 259 |
| Celle imputate | 86 | 86 |
| Celle corrette | 57 | 55 |

## Lettura del risultato

A soglia 12 il pruning elimina 466 regole su 1262 (36.9%). La Precision passa da 0.6628 a 0.6395, la Recall da 0.2201 a 0.2124, l'F1 da 0.3304 a 0.3188. Il tempo passa da 727.91 s a 482.72 s (Speedup +33.7%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
