# Benchmark RENUVER — bridges_28_5, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_28_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_28_5.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_6_bridges.csv`
- RFD potate: `rfd_potate_bridges_28_5_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5381 | 4645 | -736 (13.7%) |
| Precision | 1.0000 | 1.0000 | +0.0000 |
| Recall | 0.5714 | 0.5714 | +0.0000 |
| F1-Score | 0.7273 | 0.7273 | +0.0000 |
| Tempo (s) | 28.13 | 23.50 | -16.5% |
| Speedup | — | +16.5% | — |
| Pruning Ratio | — | 13.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 28 | 28 |
| Celle imputate | 16 | 16 |
| Celle corrette | 16 | 16 |

## Lettura del risultato

A soglia 6 il pruning elimina 736 regole su 5381 (13.7%). La Precision passa da 1.0000 a 1.0000, la Recall da 0.5714 a 0.5714, l'F1 da 0.7273 a 0.7273. Il tempo passa da 28.13 s a 23.50 s (Speedup +16.5%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
