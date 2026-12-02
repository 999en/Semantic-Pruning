# Benchmark RENUVER — bridges_42_4, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_42_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_42_4.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_9_bridges.csv`
- RFD potate: `rfd_potate_bridges_42_4_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 8961 | 6587 | -2374 (26.5%) |
| Precision | 0.7586 | 0.7931 | +0.0345 |
| Recall | 0.5238 | 0.5476 | +0.0238 |
| F1-Score | 0.6197 | 0.6479 | +0.0282 |
| Tempo (s) | 57.03 | 38.04 | -33.3% |
| Speedup | — | +33.3% | — |
| Pruning Ratio | — | 26.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 42 | 42 |
| Celle imputate | 29 | 29 |
| Celle corrette | 22 | 23 |

## Lettura del risultato

A soglia 9 il pruning elimina 2374 regole su 8961 (26.5%). La Precision passa da 0.7586 a 0.7931, la Recall da 0.5238 a 0.5476, l'F1 da 0.6197 a 0.6479. Il tempo passa da 57.03 s a 38.04 s (Speedup +33.3%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
