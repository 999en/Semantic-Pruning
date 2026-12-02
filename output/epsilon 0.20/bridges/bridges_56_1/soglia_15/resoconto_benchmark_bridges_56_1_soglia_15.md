# Benchmark RENUVER — bridges_56_1, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_56_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_56_1.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_15_bridges.csv`
- RFD potate: `rfd_potate_bridges_56_1_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18844 | 11651 | -7193 (38.2%) |
| Precision | 0.8286 | 0.8684 | +0.0398 |
| Recall | 0.5179 | 0.5893 | +0.0714 |
| F1-Score | 0.6374 | 0.7021 | +0.0648 |
| Tempo (s) | 239.46 | 175.79 | -26.6% |
| Speedup | — | +26.6% | — |
| Pruning Ratio | — | 38.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 56 | 56 |
| Celle imputate | 35 | 38 |
| Celle corrette | 29 | 33 |

## Lettura del risultato

A soglia 15 il pruning elimina 7193 regole su 18844 (38.2%). La Precision passa da 0.8286 a 0.8684, la Recall da 0.5179 a 0.5893, l'F1 da 0.6374 a 0.7021. Il tempo passa da 239.46 s a 175.79 s (Speedup +26.6%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
