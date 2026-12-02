# Benchmark RENUVER — bridges_56_4, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_56_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_56_4.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_9_bridges.csv`
- RFD potate: `rfd_potate_bridges_56_4_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 8961 | 6925 | -2036 (22.7%) |
| Precision | 0.8824 | 0.8824 | +0.0000 |
| Recall | 0.5357 | 0.5357 | +0.0000 |
| F1-Score | 0.6667 | 0.6667 | +0.0000 |
| Tempo (s) | 67.59 | 55.79 | -17.5% |
| Speedup | — | +17.5% | — |
| Pruning Ratio | — | 22.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 56 | 56 |
| Celle imputate | 34 | 34 |
| Celle corrette | 30 | 30 |

## Lettura del risultato

A soglia 9 il pruning elimina 2036 regole su 8961 (22.7%). La Precision passa da 0.8824 a 0.8824, la Recall da 0.5357 a 0.5357, l'F1 da 0.6667 a 0.6667. Il tempo passa da 67.59 s a 55.79 s (Speedup +17.5%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
