# Benchmark RENUVER — bridges_28_1, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_28_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_28_1.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_15_bridges.csv`
- RFD potate: `rfd_potate_bridges_28_1_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18844 | 16063 | -2781 (14.8%) |
| Precision | 0.8421 | 0.8889 | +0.0468 |
| Recall | 0.5714 | 0.5714 | +0.0000 |
| F1-Score | 0.6809 | 0.6957 | +0.0148 |
| Tempo (s) | 160.02 | 140.51 | -12.2% |
| Speedup | — | +12.2% | — |
| Pruning Ratio | — | 14.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 28 | 28 |
| Celle imputate | 19 | 18 |
| Celle corrette | 16 | 16 |

## Lettura del risultato

A soglia 15 il pruning elimina 2781 regole su 18844 (14.8%). La Precision passa da 0.8421 a 0.8889, la Recall da 0.5714 a 0.5714, l'F1 da 0.6809 a 0.6957. Il tempo passa da 160.02 s a 140.51 s (Speedup +12.2%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
