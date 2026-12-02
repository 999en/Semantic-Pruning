# Benchmark RENUVER — bridges_42_1, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_42_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_42_1.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_9_bridges.csv`
- RFD potate: `rfd_potate_bridges_42_1_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 8961 | 6736 | -2225 (24.8%) |
| Precision | 0.8800 | 0.9167 | +0.0367 |
| Recall | 0.5238 | 0.5238 | +0.0000 |
| F1-Score | 0.6567 | 0.6667 | +0.0100 |
| Tempo (s) | 61.24 | 44.29 | -27.7% |
| Speedup | — | +27.7% | — |
| Pruning Ratio | — | 24.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 42 | 42 |
| Celle imputate | 25 | 24 |
| Celle corrette | 22 | 22 |

## Lettura del risultato

A soglia 9 il pruning elimina 2225 regole su 8961 (24.8%). La Precision passa da 0.8800 a 0.9167, la Recall da 0.5238 a 0.5238, l'F1 da 0.6567 a 0.6667. Il tempo passa da 61.24 s a 44.29 s (Speedup +27.7%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
