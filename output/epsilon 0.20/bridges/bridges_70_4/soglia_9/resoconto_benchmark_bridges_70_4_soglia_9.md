# Benchmark RENUVER — bridges_70_4, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_70_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_70_4.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_9_bridges.csv`
- RFD potate: `rfd_potate_bridges_70_4_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 8961 | 6679 | -2282 (25.5%) |
| Precision | 0.8095 | 0.8372 | +0.0277 |
| Recall | 0.4857 | 0.5143 | +0.0286 |
| F1-Score | 0.6071 | 0.6372 | +0.0300 |
| Tempo (s) | 92.40 | 70.30 | -23.9% |
| Speedup | — | +23.9% | — |
| Pruning Ratio | — | 25.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 70 | 70 |
| Celle imputate | 42 | 43 |
| Celle corrette | 34 | 36 |

## Lettura del risultato

A soglia 9 il pruning elimina 2282 regole su 8961 (25.5%). La Precision passa da 0.8095 a 0.8372, la Recall da 0.4857 a 0.5143, l'F1 da 0.6071 a 0.6372. Il tempo passa da 92.40 s a 70.30 s (Speedup +23.9%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
