# Benchmark RENUVER — bridges_70_1, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_70_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_70_1.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_9_bridges.csv`
- RFD potate: `rfd_potate_bridges_70_1_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 8961 | 6630 | -2331 (26.0%) |
| Precision | 0.8649 | 0.8919 | +0.0270 |
| Recall | 0.4571 | 0.4714 | +0.0143 |
| F1-Score | 0.5981 | 0.6168 | +0.0187 |
| Tempo (s) | 91.91 | 70.00 | -23.8% |
| Speedup | — | +23.8% | — |
| Pruning Ratio | — | 26.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 70 | 70 |
| Celle imputate | 37 | 37 |
| Celle corrette | 32 | 33 |

## Lettura del risultato

A soglia 9 il pruning elimina 2331 regole su 8961 (26.0%). La Precision passa da 0.8649 a 0.8919, la Recall da 0.4571 a 0.4714, l'F1 da 0.5981 a 0.6168. Il tempo passa da 91.91 s a 70.00 s (Speedup +23.8%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
