# Benchmark RENUVER — glass_107_2, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_107_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_107_2.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_3_glass.csv`
- RFD potate: `rfd_potate_glass_107_2_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1511 | 1177 | -334 (22.1%) |
| Precision | 0.6296 | 0.5926 | -0.0370 |
| Recall | 0.1589 | 0.1495 | -0.0093 |
| F1-Score | 0.2537 | 0.2388 | -0.0149 |
| Tempo (s) | 3.86 | 2.98 | -22.8% |
| Speedup | — | +22.8% | — |
| Pruning Ratio | — | 22.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 107 | 107 |
| Celle imputate | 27 | 27 |
| Celle corrette | 17 | 16 |

## Lettura del risultato

A soglia 3 il pruning elimina 334 regole su 1511 (22.1%). La Precision passa da 0.6296 a 0.5926, la Recall da 0.1589 a 0.1495, l'F1 da 0.2537 a 0.2388. Il tempo passa da 3.86 s a 2.98 s (Speedup +22.8%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
