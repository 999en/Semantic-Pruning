# Benchmark RENUVER — bridges_70_1, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_70_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_70_1.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_15_bridges.csv`
- RFD potate: `rfd_potate_bridges_70_1_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18844 | 13369 | -5475 (29.1%) |
| Precision | 0.8919 | 0.8718 | -0.0201 |
| Recall | 0.4714 | 0.4857 | +0.0143 |
| F1-Score | 0.6168 | 0.6239 | +0.0070 |
| Tempo (s) | 201.06 | 149.19 | -25.8% |
| Speedup | — | +25.8% | — |
| Pruning Ratio | — | 29.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 70 | 70 |
| Celle imputate | 37 | 39 |
| Celle corrette | 33 | 34 |

## Lettura del risultato

A soglia 15 il pruning elimina 5475 regole su 18844 (29.1%). La Precision passa da 0.8919 a 0.8718, la Recall da 0.4714 a 0.4857, l'F1 da 0.6168 a 0.6239. Il tempo passa da 201.06 s a 149.19 s (Speedup +25.8%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
