# Benchmark RENUVER — bridges_14_2, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_14_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_14_2.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_3_bridges.csv`
- RFD potate: `rfd_potate_bridges_14_2_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1830 | 1748 | -82 (4.5%) |
| Precision | 1.0000 | 1.0000 | +0.0000 |
| Recall | 0.5000 | 0.5000 | +0.0000 |
| F1-Score | 0.6667 | 0.6667 | +0.0000 |
| Tempo (s) | 8.13 | 8.25 | +1.5% |
| Speedup | — | -1.5% | — |
| Pruning Ratio | — | 4.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 14 | 14 |
| Celle imputate | 7 | 7 |
| Celle corrette | 7 | 7 |

## Lettura del risultato

A soglia 3 il pruning elimina 82 regole su 1830 (4.5%). La Precision passa da 1.0000 a 1.0000, la Recall da 0.5000 a 0.5000, l'F1 da 0.6667 a 0.6667. Il tempo passa da 8.13 s a 8.25 s (Speedup -1.5%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
