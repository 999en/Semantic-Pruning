# Benchmark RENUVER — bridges_28_1, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_28_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_28_1.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_9_bridges.csv`
- RFD potate: `rfd_potate_bridges_28_1_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 8961 | 7663 | -1298 (14.5%) |
| Precision | 0.9000 | 0.9000 | +0.0000 |
| Recall | 0.6429 | 0.6429 | +0.0000 |
| F1-Score | 0.7500 | 0.7500 | +0.0000 |
| Tempo (s) | 128.18 | 119.33 | -6.9% |
| Speedup | — | +6.9% | — |
| Pruning Ratio | — | 14.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 28 | 28 |
| Celle imputate | 20 | 20 |
| Celle corrette | 18 | 18 |

## Lettura del risultato

A soglia 9 il pruning elimina 1298 regole su 8961 (14.5%). La Precision passa da 0.9000 a 0.9000, la Recall da 0.6429 a 0.6429, l'F1 da 0.7500 a 0.7500. Il tempo passa da 128.18 s a 119.33 s (Speedup +6.9%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
