# Benchmark RENUVER — bridges_42_3, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_42_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_42_3.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_9_bridges.csv`
- RFD potate: `rfd_potate_bridges_42_3_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 8961 | 5934 | -3027 (33.8%) |
| Precision | 0.8966 | 0.9310 | +0.0345 |
| Recall | 0.6190 | 0.6429 | +0.0238 |
| F1-Score | 0.7324 | 0.7606 | +0.0282 |
| Tempo (s) | 66.72 | 44.17 | -33.8% |
| Speedup | — | +33.8% | — |
| Pruning Ratio | — | 33.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 42 | 42 |
| Celle imputate | 29 | 29 |
| Celle corrette | 26 | 27 |

## Lettura del risultato

A soglia 9 il pruning elimina 3027 regole su 8961 (33.8%). La Precision passa da 0.8966 a 0.9310, la Recall da 0.6190 a 0.6429, l'F1 da 0.7324 a 0.7606. Il tempo passa da 66.72 s a 44.17 s (Speedup +33.8%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
