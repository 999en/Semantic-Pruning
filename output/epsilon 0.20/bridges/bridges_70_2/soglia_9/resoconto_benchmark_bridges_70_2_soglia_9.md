# Benchmark RENUVER — bridges_70_2, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_70_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_70_2.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_9_bridges.csv`
- RFD potate: `rfd_potate_bridges_70_2_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 8961 | 7132 | -1829 (20.4%) |
| Precision | 0.7500 | 0.7632 | +0.0132 |
| Recall | 0.3857 | 0.4143 | +0.0286 |
| F1-Score | 0.5094 | 0.5370 | +0.0276 |
| Tempo (s) | 86.24 | 72.02 | -16.5% |
| Speedup | — | +16.5% | — |
| Pruning Ratio | — | 20.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 70 | 70 |
| Celle imputate | 36 | 38 |
| Celle corrette | 27 | 29 |

## Lettura del risultato

A soglia 9 il pruning elimina 1829 regole su 8961 (20.4%). La Precision passa da 0.7500 a 0.7632, la Recall da 0.3857 a 0.4143, l'F1 da 0.5094 a 0.5370. Il tempo passa da 86.24 s a 72.02 s (Speedup +16.5%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
