# Benchmark RENUVER — bridges_14_1, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_14_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_14_1.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_15_bridges.csv`
- RFD potate: `rfd_potate_bridges_14_1_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18844 | 15859 | -2985 (15.8%) |
| Precision | 0.8889 | 0.8889 | +0.0000 |
| Recall | 0.5714 | 0.5714 | +0.0000 |
| F1-Score | 0.6957 | 0.6957 | +0.0000 |
| Tempo (s) | 73.79 | 50.99 | -30.9% |
| Speedup | — | +30.9% | — |
| Pruning Ratio | — | 15.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 14 | 14 |
| Celle imputate | 9 | 9 |
| Celle corrette | 8 | 8 |

## Lettura del risultato

A soglia 15 il pruning elimina 2985 regole su 18844 (15.8%). La Precision passa da 0.8889 a 0.8889, la Recall da 0.5714 a 0.5714, l'F1 da 0.6957 a 0.6957. Il tempo passa da 73.79 s a 50.99 s (Speedup +30.9%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
