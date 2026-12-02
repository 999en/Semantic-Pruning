# Benchmark RENUVER — bridges_70_1, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_70_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_70_1.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_6_bridges.csv`
- RFD potate: `rfd_potate_bridges_70_1_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5381 | 4175 | -1206 (22.4%) |
| Precision | 0.9032 | 0.9000 | -0.0032 |
| Recall | 0.4000 | 0.3857 | -0.0143 |
| F1-Score | 0.5545 | 0.5400 | -0.0145 |
| Tempo (s) | 46.05 | 46.08 | +0.1% |
| Speedup | — | -0.1% | — |
| Pruning Ratio | — | 22.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 70 | 70 |
| Celle imputate | 31 | 30 |
| Celle corrette | 28 | 27 |

## Lettura del risultato

A soglia 6 il pruning elimina 1206 regole su 5381 (22.4%). La Precision passa da 0.9032 a 0.9000, la Recall da 0.4000 a 0.3857, l'F1 da 0.5545 a 0.5400. Il tempo passa da 46.05 s a 46.08 s (Speedup -0.1%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
