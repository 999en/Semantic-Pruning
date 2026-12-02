# Benchmark RENUVER — bridges_56_1, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_56_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_56_1.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_6_bridges.csv`
- RFD potate: `rfd_potate_bridges_56_1_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5381 | 3753 | -1628 (30.3%) |
| Precision | 0.8824 | 0.8750 | -0.0074 |
| Recall | 0.5357 | 0.5000 | -0.0357 |
| F1-Score | 0.6667 | 0.6364 | -0.0303 |
| Tempo (s) | 40.09 | 29.17 | -27.3% |
| Speedup | — | +27.3% | — |
| Pruning Ratio | — | 30.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 56 | 56 |
| Celle imputate | 34 | 32 |
| Celle corrette | 30 | 28 |

## Lettura del risultato

A soglia 6 il pruning elimina 1628 regole su 5381 (30.3%). La Precision passa da 0.8824 a 0.8750, la Recall da 0.5357 a 0.5000, l'F1 da 0.6667 a 0.6364. Il tempo passa da 40.09 s a 29.17 s (Speedup +27.3%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
