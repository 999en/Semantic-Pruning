# Benchmark RENUVER — glass_107_4, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_107_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_107_4.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_3_glass.csv`
- RFD potate: `rfd_potate_glass_107_4_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1511 | 1018 | -493 (32.6%) |
| Precision | 0.7037 | 0.6667 | -0.0370 |
| Recall | 0.1776 | 0.1682 | -0.0093 |
| F1-Score | 0.2836 | 0.2687 | -0.0149 |
| Tempo (s) | 3.82 | 2.91 | -23.9% |
| Speedup | — | +23.9% | — |
| Pruning Ratio | — | 32.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 107 | 107 |
| Celle imputate | 27 | 27 |
| Celle corrette | 19 | 18 |

## Lettura del risultato

A soglia 3 il pruning elimina 493 regole su 1511 (32.6%). La Precision passa da 0.7037 a 0.6667, la Recall da 0.1776 a 0.1682, l'F1 da 0.2836 a 0.2687. Il tempo passa da 3.82 s a 2.91 s (Speedup +23.9%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
