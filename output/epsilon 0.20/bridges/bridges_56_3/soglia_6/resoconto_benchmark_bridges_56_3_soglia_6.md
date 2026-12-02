# Benchmark RENUVER — bridges_56_3, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_56_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_56_3.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_6_bridges.csv`
- RFD potate: `rfd_potate_bridges_56_3_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5381 | 4058 | -1323 (24.6%) |
| Precision | 0.9677 | 0.9667 | -0.0011 |
| Recall | 0.5357 | 0.5179 | -0.0179 |
| F1-Score | 0.6897 | 0.6744 | -0.0152 |
| Tempo (s) | 38.84 | 30.11 | -22.5% |
| Speedup | — | +22.5% | — |
| Pruning Ratio | — | 24.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 56 | 56 |
| Celle imputate | 31 | 30 |
| Celle corrette | 30 | 29 |

## Lettura del risultato

A soglia 6 il pruning elimina 1323 regole su 5381 (24.6%). La Precision passa da 0.9677 a 0.9667, la Recall da 0.5357 a 0.5179, l'F1 da 0.6897 a 0.6744. Il tempo passa da 38.84 s a 30.11 s (Speedup +22.5%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
