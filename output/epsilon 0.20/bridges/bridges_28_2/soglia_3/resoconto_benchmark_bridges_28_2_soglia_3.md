# Benchmark RENUVER — bridges_28_2, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_28_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_28_2.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_3_bridges.csv`
- RFD potate: `rfd_potate_bridges_28_2_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1830 | 1633 | -197 (10.8%) |
| Precision | 1.0000 | 1.0000 | +0.0000 |
| Recall | 0.4286 | 0.4286 | +0.0000 |
| F1-Score | 0.6000 | 0.6000 | +0.0000 |
| Tempo (s) | 9.39 | 9.14 | -2.7% |
| Speedup | — | +2.7% | — |
| Pruning Ratio | — | 10.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 28 | 28 |
| Celle imputate | 12 | 12 |
| Celle corrette | 12 | 12 |

## Lettura del risultato

A soglia 3 il pruning elimina 197 regole su 1830 (10.8%). La Precision passa da 1.0000 a 1.0000, la Recall da 0.4286 a 0.4286, l'F1 da 0.6000 a 0.6000. Il tempo passa da 9.39 s a 9.14 s (Speedup +2.7%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
