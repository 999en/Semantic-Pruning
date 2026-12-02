# Benchmark RENUVER — bridges_56_3, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_56_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_56_3.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_9_bridges.csv`
- RFD potate: `rfd_potate_bridges_56_3_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 8961 | 6622 | -2339 (26.1%) |
| Precision | 0.8485 | 0.8529 | +0.0045 |
| Recall | 0.5000 | 0.5179 | +0.0179 |
| F1-Score | 0.6292 | 0.6444 | +0.0152 |
| Tempo (s) | 73.59 | 60.45 | -17.9% |
| Speedup | — | +17.9% | — |
| Pruning Ratio | — | 26.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 56 | 56 |
| Celle imputate | 33 | 34 |
| Celle corrette | 28 | 29 |

## Lettura del risultato

A soglia 9 il pruning elimina 2339 regole su 8961 (26.1%). La Precision passa da 0.8485 a 0.8529, la Recall da 0.5000 a 0.5179, l'F1 da 0.6292 a 0.6444. Il tempo passa da 73.59 s a 60.45 s (Speedup +17.9%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
