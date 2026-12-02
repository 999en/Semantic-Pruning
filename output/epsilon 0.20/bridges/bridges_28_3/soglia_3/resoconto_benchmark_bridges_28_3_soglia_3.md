# Benchmark RENUVER — bridges_28_3, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_28_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_28_3.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_3_bridges.csv`
- RFD potate: `rfd_potate_bridges_28_3_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1830 | 1632 | -198 (10.8%) |
| Precision | 1.0000 | 0.9167 | -0.0833 |
| Recall | 0.4643 | 0.3929 | -0.0714 |
| F1-Score | 0.6341 | 0.5500 | -0.0841 |
| Tempo (s) | 9.40 | 8.33 | -11.4% |
| Speedup | — | +11.4% | — |
| Pruning Ratio | — | 10.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 28 | 28 |
| Celle imputate | 13 | 12 |
| Celle corrette | 13 | 11 |

## Lettura del risultato

A soglia 3 il pruning elimina 198 regole su 1830 (10.8%). La Precision passa da 1.0000 a 0.9167, la Recall da 0.4643 a 0.3929, l'F1 da 0.6341 a 0.5500. Il tempo passa da 9.40 s a 8.33 s (Speedup +11.4%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
