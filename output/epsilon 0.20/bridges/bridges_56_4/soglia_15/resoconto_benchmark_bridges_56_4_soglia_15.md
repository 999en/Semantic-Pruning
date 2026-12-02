# Benchmark RENUVER — bridges_56_4, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_56_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_56_4.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_15_bridges.csv`
- RFD potate: `rfd_potate_bridges_56_4_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18844 | 14282 | -4562 (24.2%) |
| Precision | 0.8788 | 0.8485 | -0.0303 |
| Recall | 0.5179 | 0.5000 | -0.0179 |
| F1-Score | 0.6517 | 0.6292 | -0.0225 |
| Tempo (s) | 173.48 | 136.27 | -21.4% |
| Speedup | — | +21.4% | — |
| Pruning Ratio | — | 24.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 56 | 56 |
| Celle imputate | 33 | 33 |
| Celle corrette | 29 | 28 |

## Lettura del risultato

A soglia 15 il pruning elimina 4562 regole su 18844 (24.2%). La Precision passa da 0.8788 a 0.8485, la Recall da 0.5179 a 0.5000, l'F1 da 0.6517 a 0.6292. Il tempo passa da 173.48 s a 136.27 s (Speedup +21.4%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
