# Benchmark RENUVER — bridges_28_2, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_28_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_28_2.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_15_bridges.csv`
- RFD potate: `rfd_potate_bridges_28_2_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18844 | 16086 | -2758 (14.6%) |
| Precision | 0.8947 | 1.0000 | +0.1053 |
| Recall | 0.6071 | 0.6786 | +0.0714 |
| F1-Score | 0.7234 | 0.8085 | +0.0851 |
| Tempo (s) | 145.25 | 124.71 | -14.1% |
| Speedup | — | +14.1% | — |
| Pruning Ratio | — | 14.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 28 | 28 |
| Celle imputate | 19 | 19 |
| Celle corrette | 17 | 19 |

## Lettura del risultato

A soglia 15 il pruning elimina 2758 regole su 18844 (14.6%). La Precision passa da 0.8947 a 1.0000, la Recall da 0.6071 a 0.6786, l'F1 da 0.7234 a 0.8085. Il tempo passa da 145.25 s a 124.71 s (Speedup +14.1%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
