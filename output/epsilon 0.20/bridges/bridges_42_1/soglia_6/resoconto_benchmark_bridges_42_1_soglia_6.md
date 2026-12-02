# Benchmark RENUVER — bridges_42_1, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_42_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_42_1.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_6_bridges.csv`
- RFD potate: `rfd_potate_bridges_42_1_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5381 | 4172 | -1209 (22.5%) |
| Precision | 0.9167 | 0.9130 | -0.0036 |
| Recall | 0.5238 | 0.5000 | -0.0238 |
| F1-Score | 0.6667 | 0.6462 | -0.0205 |
| Tempo (s) | 29.88 | 22.60 | -24.4% |
| Speedup | — | +24.4% | — |
| Pruning Ratio | — | 22.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 42 | 42 |
| Celle imputate | 24 | 23 |
| Celle corrette | 22 | 21 |

## Lettura del risultato

A soglia 6 il pruning elimina 1209 regole su 5381 (22.5%). La Precision passa da 0.9167 a 0.9130, la Recall da 0.5238 a 0.5000, l'F1 da 0.6667 a 0.6462. Il tempo passa da 29.88 s a 22.60 s (Speedup +24.4%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
