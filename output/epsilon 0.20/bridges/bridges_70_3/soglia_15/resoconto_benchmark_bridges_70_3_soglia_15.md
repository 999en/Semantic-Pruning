# Benchmark RENUVER — bridges_70_3, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_70_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_70_3.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_15_bridges.csv`
- RFD potate: `rfd_potate_bridges_70_3_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18844 | 14478 | -4366 (23.2%) |
| Precision | 0.8222 | 0.8444 | +0.0222 |
| Recall | 0.5286 | 0.5429 | +0.0143 |
| F1-Score | 0.6435 | 0.6609 | +0.0174 |
| Tempo (s) | 214.12 | 176.69 | -17.5% |
| Speedup | — | +17.5% | — |
| Pruning Ratio | — | 23.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 70 | 70 |
| Celle imputate | 45 | 45 |
| Celle corrette | 37 | 38 |

## Lettura del risultato

A soglia 15 il pruning elimina 4366 regole su 18844 (23.2%). La Precision passa da 0.8222 a 0.8444, la Recall da 0.5286 a 0.5429, l'F1 da 0.6435 a 0.6609. Il tempo passa da 214.12 s a 176.69 s (Speedup +17.5%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
