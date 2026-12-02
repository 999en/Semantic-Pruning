# Benchmark RENUVER — bridges_28_5, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_28_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_28_5.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_9_bridges.csv`
- RFD potate: `rfd_potate_bridges_28_5_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 8961 | 7791 | -1170 (13.1%) |
| Precision | 0.9412 | 0.8824 | -0.0588 |
| Recall | 0.5714 | 0.5357 | -0.0357 |
| F1-Score | 0.7111 | 0.6667 | -0.0444 |
| Tempo (s) | 46.14 | 39.18 | -15.1% |
| Speedup | — | +15.1% | — |
| Pruning Ratio | — | 13.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 28 | 28 |
| Celle imputate | 17 | 17 |
| Celle corrette | 16 | 15 |

## Lettura del risultato

A soglia 9 il pruning elimina 1170 regole su 8961 (13.1%). La Precision passa da 0.9412 a 0.8824, la Recall da 0.5714 a 0.5357, l'F1 da 0.7111 a 0.6667. Il tempo passa da 46.14 s a 39.18 s (Speedup +15.1%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
