# Benchmark RENUVER — bridges_70_5, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_70_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_70_5.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_15_bridges.csv`
- RFD potate: `rfd_potate_bridges_70_5_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18844 | 12486 | -6358 (33.7%) |
| Precision | 0.9070 | 0.9302 | +0.0233 |
| Recall | 0.5571 | 0.5714 | +0.0143 |
| F1-Score | 0.6903 | 0.7080 | +0.0177 |
| Tempo (s) | 232.65 | 156.36 | -32.8% |
| Speedup | — | +32.8% | — |
| Pruning Ratio | — | 33.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 70 | 70 |
| Celle imputate | 43 | 43 |
| Celle corrette | 39 | 40 |

## Lettura del risultato

A soglia 15 il pruning elimina 6358 regole su 18844 (33.7%). La Precision passa da 0.9070 a 0.9302, la Recall da 0.5571 a 0.5714, l'F1 da 0.6903 a 0.7080. Il tempo passa da 232.65 s a 156.36 s (Speedup +32.8%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
