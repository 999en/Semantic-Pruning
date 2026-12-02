# Benchmark RENUVER — bridges_42_3, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_42_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_42_3.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_15_bridges.csv`
- RFD potate: `rfd_potate_bridges_42_3_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18844 | 11952 | -6892 (36.6%) |
| Precision | 0.9333 | 0.9667 | +0.0333 |
| Recall | 0.6667 | 0.6905 | +0.0238 |
| F1-Score | 0.7778 | 0.8056 | +0.0278 |
| Tempo (s) | 214.87 | 156.01 | -27.4% |
| Speedup | — | +27.4% | — |
| Pruning Ratio | — | 36.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 42 | 42 |
| Celle imputate | 30 | 30 |
| Celle corrette | 28 | 29 |

## Lettura del risultato

A soglia 15 il pruning elimina 6892 regole su 18844 (36.6%). La Precision passa da 0.9333 a 0.9667, la Recall da 0.6667 a 0.6905, l'F1 da 0.7778 a 0.8056. Il tempo passa da 214.87 s a 156.01 s (Speedup +27.4%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
