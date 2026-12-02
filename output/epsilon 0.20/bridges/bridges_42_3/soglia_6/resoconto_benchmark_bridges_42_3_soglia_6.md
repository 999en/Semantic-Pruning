# Benchmark RENUVER — bridges_42_3, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_42_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_42_3.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_6_bridges.csv`
- RFD potate: `rfd_potate_bridges_42_3_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5381 | 3688 | -1693 (31.5%) |
| Precision | 0.9231 | 0.9231 | +0.0000 |
| Recall | 0.5714 | 0.5714 | +0.0000 |
| F1-Score | 0.7059 | 0.7059 | +0.0000 |
| Tempo (s) | 33.57 | 22.43 | -33.2% |
| Speedup | — | +33.2% | — |
| Pruning Ratio | — | 31.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 42 | 42 |
| Celle imputate | 26 | 26 |
| Celle corrette | 24 | 24 |

## Lettura del risultato

A soglia 6 il pruning elimina 1693 regole su 5381 (31.5%). La Precision passa da 0.9231 a 0.9231, la Recall da 0.5714 a 0.5714, l'F1 da 0.7059 a 0.7059. Il tempo passa da 33.57 s a 22.43 s (Speedup +33.2%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
