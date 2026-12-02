# Benchmark RENUVER — bridges_56_1, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_56_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_56_1.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_9_bridges.csv`
- RFD potate: `rfd_potate_bridges_56_1_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 8961 | 5598 | -3363 (37.5%) |
| Precision | 0.8684 | 0.8378 | -0.0306 |
| Recall | 0.5893 | 0.5536 | -0.0357 |
| F1-Score | 0.7021 | 0.6667 | -0.0355 |
| Tempo (s) | 81.59 | 53.30 | -34.7% |
| Speedup | — | +34.7% | — |
| Pruning Ratio | — | 37.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 56 | 56 |
| Celle imputate | 38 | 37 |
| Celle corrette | 33 | 31 |

## Lettura del risultato

A soglia 9 il pruning elimina 3363 regole su 8961 (37.5%). La Precision passa da 0.8684 a 0.8378, la Recall da 0.5893 a 0.5536, l'F1 da 0.7021 a 0.6667. Il tempo passa da 81.59 s a 53.30 s (Speedup +34.7%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
