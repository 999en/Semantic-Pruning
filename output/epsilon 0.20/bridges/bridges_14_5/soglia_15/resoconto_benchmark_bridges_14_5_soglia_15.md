# Benchmark RENUVER — bridges_14_5, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_14_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_14_5.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_15_bridges.csv`
- RFD potate: `rfd_potate_bridges_14_5_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18844 | 16902 | -1942 (10.3%) |
| Precision | 1.0000 | 1.0000 | +0.0000 |
| Recall | 0.5714 | 0.5714 | +0.0000 |
| F1-Score | 0.7273 | 0.7273 | +0.0000 |
| Tempo (s) | 81.31 | 79.30 | -2.5% |
| Speedup | — | +2.5% | — |
| Pruning Ratio | — | 10.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 14 | 14 |
| Celle imputate | 8 | 8 |
| Celle corrette | 8 | 8 |

## Lettura del risultato

A soglia 15 il pruning elimina 1942 regole su 18844 (10.3%). La Precision passa da 1.0000 a 1.0000, la Recall da 0.5714 a 0.5714, l'F1 da 0.7273 a 0.7273. Il tempo passa da 81.31 s a 79.30 s (Speedup +2.5%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
