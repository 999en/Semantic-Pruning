# Benchmark RENUVER — restaurant_518_4, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/restaurant_518_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `restaurant_518_4.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,D,D,D,D,D`
- RFD originali: `output_false_6_restaurant.csv`
- RFD potate: `rfd_potate_restaurant_518_4_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 124 | 91 | -33 (26.6%) |
| Precision | 0.8125 | 0.8197 | +0.0072 |
| Recall | 0.1004 | 0.0965 | -0.0039 |
| F1-Score | 0.1787 | 0.1727 | -0.0060 |
| Tempo (s) | 45.68 | 21.59 | -52.7% |
| Speedup | — | +52.7% | — |
| Pruning Ratio | — | 26.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 518 | 518 |
| Celle imputate | 64 | 61 |
| Celle corrette | 52 | 50 |

## Lettura del risultato

A soglia 6 il pruning elimina 33 regole su 124 (26.6%). La Precision passa da 0.8125 a 0.8197, la Recall da 0.1004 a 0.0965, l'F1 da 0.1787 a 0.1727. Il tempo passa da 45.68 s a 21.59 s (Speedup +52.7%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
