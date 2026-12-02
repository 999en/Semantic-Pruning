# Benchmark RENUVER — bridges_70_2, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_70_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_70_2.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_6_bridges.csv`
- RFD potate: `rfd_potate_bridges_70_2_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5381 | 4323 | -1058 (19.7%) |
| Precision | 0.8286 | 0.8571 | +0.0286 |
| Recall | 0.4143 | 0.4286 | +0.0143 |
| F1-Score | 0.5524 | 0.5714 | +0.0190 |
| Tempo (s) | 43.36 | 36.06 | -16.8% |
| Speedup | — | +16.8% | — |
| Pruning Ratio | — | 19.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 70 | 70 |
| Celle imputate | 35 | 35 |
| Celle corrette | 29 | 30 |

## Lettura del risultato

A soglia 6 il pruning elimina 1058 regole su 5381 (19.7%). La Precision passa da 0.8286 a 0.8571, la Recall da 0.4143 a 0.4286, l'F1 da 0.5524 a 0.5714. Il tempo passa da 43.36 s a 36.06 s (Speedup +16.8%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
