# Benchmark RENUVER — bridges_70_2, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_70_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_70_2.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_15_bridges.csv`
- RFD potate: `rfd_potate_bridges_70_2_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18844 | 15010 | -3834 (20.3%) |
| Precision | 0.8919 | 0.8947 | +0.0028 |
| Recall | 0.4714 | 0.4857 | +0.0143 |
| F1-Score | 0.6168 | 0.6296 | +0.0128 |
| Tempo (s) | 252.73 | 229.46 | -9.2% |
| Speedup | — | +9.2% | — |
| Pruning Ratio | — | 20.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 70 | 70 |
| Celle imputate | 37 | 38 |
| Celle corrette | 33 | 34 |

## Lettura del risultato

A soglia 15 il pruning elimina 3834 regole su 18844 (20.3%). La Precision passa da 0.8919 a 0.8947, la Recall da 0.4714 a 0.4857, l'F1 da 0.6168 a 0.6296. Il tempo passa da 252.73 s a 229.46 s (Speedup +9.2%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
