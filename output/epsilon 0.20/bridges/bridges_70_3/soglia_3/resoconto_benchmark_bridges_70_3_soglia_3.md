# Benchmark RENUVER — bridges_70_3, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_70_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_70_3.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_3_bridges.csv`
- RFD potate: `rfd_potate_bridges_70_3_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1830 | 1438 | -392 (21.4%) |
| Precision | 0.9706 | 0.9667 | -0.0039 |
| Recall | 0.4714 | 0.4143 | -0.0571 |
| F1-Score | 0.6346 | 0.5800 | -0.0546 |
| Tempo (s) | 14.82 | 10.89 | -26.5% |
| Speedup | — | +26.5% | — |
| Pruning Ratio | — | 21.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 70 | 70 |
| Celle imputate | 34 | 30 |
| Celle corrette | 33 | 29 |

## Lettura del risultato

A soglia 3 il pruning elimina 392 regole su 1830 (21.4%). La Precision passa da 0.9706 a 0.9667, la Recall da 0.4714 a 0.4143, l'F1 da 0.6346 a 0.5800. Il tempo passa da 14.82 s a 10.89 s (Speedup +26.5%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
