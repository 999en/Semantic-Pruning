# Benchmark RENUVER — bridges_70_4, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_70_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_70_4.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_15_bridges.csv`
- RFD potate: `rfd_potate_bridges_70_4_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18844 | 14490 | -4354 (23.1%) |
| Precision | 0.8095 | 0.8605 | +0.0509 |
| Recall | 0.4857 | 0.5286 | +0.0429 |
| F1-Score | 0.6071 | 0.6549 | +0.0477 |
| Tempo (s) | 279.86 | 237.76 | -15.0% |
| Speedup | — | +15.0% | — |
| Pruning Ratio | — | 23.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 70 | 70 |
| Celle imputate | 42 | 43 |
| Celle corrette | 34 | 37 |

## Lettura del risultato

A soglia 15 il pruning elimina 4354 regole su 18844 (23.1%). La Precision passa da 0.8095 a 0.8605, la Recall da 0.4857 a 0.5286, l'F1 da 0.6071 a 0.6549. Il tempo passa da 279.86 s a 237.76 s (Speedup +15.0%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
