# Benchmark RENUVER — bridges_56_2, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_56_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_56_2.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_9_bridges.csv`
- RFD potate: `rfd_potate_bridges_56_2_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 8961 | 6054 | -2907 (32.4%) |
| Precision | 0.9167 | 0.9167 | +0.0000 |
| Recall | 0.5893 | 0.5893 | +0.0000 |
| F1-Score | 0.7174 | 0.7174 | +0.0000 |
| Tempo (s) | 82.84 | 58.20 | -29.7% |
| Speedup | — | +29.7% | — |
| Pruning Ratio | — | 32.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 56 | 56 |
| Celle imputate | 36 | 36 |
| Celle corrette | 33 | 33 |

## Lettura del risultato

A soglia 9 il pruning elimina 2907 regole su 8961 (32.4%). La Precision passa da 0.9167 a 0.9167, la Recall da 0.5893 a 0.5893, l'F1 da 0.7174 a 0.7174. Il tempo passa da 82.84 s a 58.20 s (Speedup +29.7%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
