# Benchmark RENUVER — glass_107_4, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_107_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_107_4.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_15_glass.csv`
- RFD potate: `rfd_potate_glass_107_4_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 27445 | 10446 | -16999 (61.9%) |
| Precision | 0.6786 | 0.6429 | -0.0357 |
| Recall | 0.1776 | 0.1682 | -0.0093 |
| F1-Score | 0.2815 | 0.2667 | -0.0148 |
| Tempo (s) | 23.94 | 14.43 | -39.7% |
| Speedup | — | +39.7% | — |
| Pruning Ratio | — | 61.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 107 | 107 |
| Celle imputate | 28 | 28 |
| Celle corrette | 19 | 18 |

## Lettura del risultato

A soglia 15 il pruning elimina 16999 regole su 27445 (61.9%). La Precision passa da 0.6786 a 0.6429, la Recall da 0.1776 a 0.1682, l'F1 da 0.2815 a 0.2667. Il tempo passa da 23.94 s a 14.43 s (Speedup +39.7%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
