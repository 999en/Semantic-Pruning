# Benchmark RENUVER — bridges_70_3, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_70_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_70_3.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_6_bridges.csv`
- RFD potate: `rfd_potate_bridges_70_3_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5381 | 4105 | -1276 (23.7%) |
| Precision | 0.8636 | 0.8636 | +0.0000 |
| Recall | 0.5429 | 0.5429 | +0.0000 |
| F1-Score | 0.6667 | 0.6667 | +0.0000 |
| Tempo (s) | 53.17 | 39.85 | -25.1% |
| Speedup | — | +25.1% | — |
| Pruning Ratio | — | 23.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 70 | 70 |
| Celle imputate | 44 | 44 |
| Celle corrette | 38 | 38 |

## Lettura del risultato

A soglia 6 il pruning elimina 1276 regole su 5381 (23.7%). La Precision passa da 0.8636 a 0.8636, la Recall da 0.5429 a 0.5429, l'F1 da 0.6667 a 0.6667. Il tempo passa da 53.17 s a 39.85 s (Speedup +25.1%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
