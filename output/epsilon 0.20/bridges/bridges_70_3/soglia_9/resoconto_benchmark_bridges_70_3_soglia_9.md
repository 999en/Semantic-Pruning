# Benchmark RENUVER — bridges_70_3, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_70_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_70_3.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_9_bridges.csv`
- RFD potate: `rfd_potate_bridges_70_3_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 8961 | 6667 | -2294 (25.6%) |
| Precision | 0.8298 | 0.8511 | +0.0213 |
| Recall | 0.5571 | 0.5714 | +0.0143 |
| F1-Score | 0.6667 | 0.6838 | +0.0171 |
| Tempo (s) | 93.23 | 72.69 | -22.0% |
| Speedup | — | +22.0% | — |
| Pruning Ratio | — | 25.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 70 | 70 |
| Celle imputate | 47 | 47 |
| Celle corrette | 39 | 40 |

## Lettura del risultato

A soglia 9 il pruning elimina 2294 regole su 8961 (25.6%). La Precision passa da 0.8298 a 0.8511, la Recall da 0.5571 a 0.5714, l'F1 da 0.6667 a 0.6838. Il tempo passa da 93.23 s a 72.69 s (Speedup +22.0%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
