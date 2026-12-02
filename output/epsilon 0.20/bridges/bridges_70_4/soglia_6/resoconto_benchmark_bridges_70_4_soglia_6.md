# Benchmark RENUVER — bridges_70_4, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_70_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_70_4.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_6_bridges.csv`
- RFD potate: `rfd_potate_bridges_70_4_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5381 | 4059 | -1322 (24.6%) |
| Precision | 0.9167 | 0.9167 | +0.0000 |
| Recall | 0.4714 | 0.4714 | +0.0000 |
| F1-Score | 0.6226 | 0.6226 | +0.0000 |
| Tempo (s) | 44.02 | 34.64 | -21.3% |
| Speedup | — | +21.3% | — |
| Pruning Ratio | — | 24.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 70 | 70 |
| Celle imputate | 36 | 36 |
| Celle corrette | 33 | 33 |

## Lettura del risultato

A soglia 6 il pruning elimina 1322 regole su 5381 (24.6%). La Precision passa da 0.9167 a 0.9167, la Recall da 0.4714 a 0.4714, l'F1 da 0.6226 a 0.6226. Il tempo passa da 44.02 s a 34.64 s (Speedup +21.3%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
