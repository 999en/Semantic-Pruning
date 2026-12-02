# Benchmark RENUVER — bridges_56_5, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_56_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_56_5.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_15_bridges.csv`
- RFD potate: `rfd_potate_bridges_56_5_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18844 | 13227 | -5617 (29.8%) |
| Precision | 0.8537 | 0.8372 | -0.0164 |
| Recall | 0.6250 | 0.6429 | +0.0179 |
| F1-Score | 0.7216 | 0.7273 | +0.0056 |
| Tempo (s) | 211.74 | 162.65 | -23.2% |
| Speedup | — | +23.2% | — |
| Pruning Ratio | — | 29.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 56 | 56 |
| Celle imputate | 41 | 43 |
| Celle corrette | 35 | 36 |

## Lettura del risultato

A soglia 15 il pruning elimina 5617 regole su 18844 (29.8%). La Precision passa da 0.8537 a 0.8372, la Recall da 0.6250 a 0.6429, l'F1 da 0.7216 a 0.7273. Il tempo passa da 211.74 s a 162.65 s (Speedup +23.2%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
