# Benchmark RENUVER — bridges_70_5, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_70_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_70_5.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_9_bridges.csv`
- RFD potate: `rfd_potate_bridges_70_5_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 8961 | 6352 | -2609 (29.1%) |
| Precision | 0.8780 | 0.8750 | -0.0030 |
| Recall | 0.5143 | 0.5000 | -0.0143 |
| F1-Score | 0.6486 | 0.6364 | -0.0123 |
| Tempo (s) | 87.96 | 59.52 | -32.3% |
| Speedup | — | +32.3% | — |
| Pruning Ratio | — | 29.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 70 | 70 |
| Celle imputate | 41 | 40 |
| Celle corrette | 36 | 35 |

## Lettura del risultato

A soglia 9 il pruning elimina 2609 regole su 8961 (29.1%). La Precision passa da 0.8780 a 0.8750, la Recall da 0.5143 a 0.5000, l'F1 da 0.6486 a 0.6364. Il tempo passa da 87.96 s a 59.52 s (Speedup +32.3%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
