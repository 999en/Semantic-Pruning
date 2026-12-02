# Benchmark RENUVER — bridges_70_5, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_70_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_70_5.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_6_bridges.csv`
- RFD potate: `rfd_potate_bridges_70_5_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5381 | 4177 | -1204 (22.4%) |
| Precision | 0.9500 | 0.9268 | -0.0232 |
| Recall | 0.5429 | 0.5429 | +0.0000 |
| F1-Score | 0.6909 | 0.6847 | -0.0062 |
| Tempo (s) | 47.63 | 35.08 | -26.3% |
| Speedup | — | +26.3% | — |
| Pruning Ratio | — | 22.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 70 | 70 |
| Celle imputate | 40 | 41 |
| Celle corrette | 38 | 38 |

## Lettura del risultato

A soglia 6 il pruning elimina 1204 regole su 5381 (22.4%). La Precision passa da 0.9500 a 0.9268, la Recall da 0.5429 a 0.5429, l'F1 da 0.6909 a 0.6847. Il tempo passa da 47.63 s a 35.08 s (Speedup +26.3%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
