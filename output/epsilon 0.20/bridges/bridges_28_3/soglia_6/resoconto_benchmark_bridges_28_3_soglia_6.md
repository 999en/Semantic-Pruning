# Benchmark RENUVER — bridges_28_3, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_28_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_28_3.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_6_bridges.csv`
- RFD potate: `rfd_potate_bridges_28_3_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5381 | 4547 | -834 (15.5%) |
| Precision | 0.9375 | 0.9333 | -0.0042 |
| Recall | 0.5357 | 0.5000 | -0.0357 |
| F1-Score | 0.6818 | 0.6512 | -0.0307 |
| Tempo (s) | 25.21 | 22.97 | -8.9% |
| Speedup | — | +8.9% | — |
| Pruning Ratio | — | 15.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 28 | 28 |
| Celle imputate | 16 | 15 |
| Celle corrette | 15 | 14 |

## Lettura del risultato

A soglia 6 il pruning elimina 834 regole su 5381 (15.5%). La Precision passa da 0.9375 a 0.9333, la Recall da 0.5357 a 0.5000, l'F1 da 0.6818 a 0.6512. Il tempo passa da 25.21 s a 22.97 s (Speedup +8.9%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
