# Benchmark RENUVER — bridges_56_4, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_56_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_56_4.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_12_bridges.csv`
- RFD potate: `rfd_potate_bridges_56_4_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 14711 | 11294 | -3417 (23.2%) |
| Precision | 0.8824 | 0.8857 | +0.0034 |
| Recall | 0.5357 | 0.5536 | +0.0179 |
| F1-Score | 0.6667 | 0.6813 | +0.0147 |
| Tempo (s) | 118.78 | 92.49 | -22.1% |
| Speedup | — | +22.1% | — |
| Pruning Ratio | — | 23.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 56 | 56 |
| Celle imputate | 34 | 35 |
| Celle corrette | 30 | 31 |

## Lettura del risultato

A soglia 12 il pruning elimina 3417 regole su 14711 (23.2%). La Precision passa da 0.8824 a 0.8857, la Recall da 0.5357 a 0.5536, l'F1 da 0.6667 a 0.6813. Il tempo passa da 118.78 s a 92.49 s (Speedup +22.1%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
