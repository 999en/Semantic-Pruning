# Benchmark RENUVER — glass_86_2, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_86_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_86_2.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_3_glass.csv`
- RFD potate: `rfd_potate_glass_86_2_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1511 | 1202 | -309 (20.5%) |
| Precision | 0.5652 | 0.5217 | -0.0435 |
| Recall | 0.1512 | 0.1395 | -0.0116 |
| F1-Score | 0.2385 | 0.2202 | -0.0183 |
| Tempo (s) | 3.89 | 3.32 | -14.7% |
| Speedup | — | +14.7% | — |
| Pruning Ratio | — | 20.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 86 | 86 |
| Celle imputate | 23 | 23 |
| Celle corrette | 13 | 12 |

## Lettura del risultato

A soglia 3 il pruning elimina 309 regole su 1511 (20.5%). La Precision passa da 0.5652 a 0.5217, la Recall da 0.1512 a 0.1395, l'F1 da 0.2385 a 0.2202. Il tempo passa da 3.89 s a 3.32 s (Speedup +14.7%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
