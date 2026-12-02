# Benchmark RENUVER — bridges_28_3, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_28_3.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_28_3.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_9_bridges.csv`
- RFD potate: `rfd_potate_bridges_28_3_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 8961 | 7424 | -1537 (17.2%) |
| Precision | 0.9000 | 0.8947 | -0.0053 |
| Recall | 0.6429 | 0.6071 | -0.0357 |
| F1-Score | 0.7500 | 0.7234 | -0.0266 |
| Tempo (s) | 45.66 | 39.24 | -14.1% |
| Speedup | — | +14.1% | — |
| Pruning Ratio | — | 17.2% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 28 | 28 |
| Celle imputate | 20 | 19 |
| Celle corrette | 18 | 17 |

## Lettura del risultato

A soglia 9 il pruning elimina 1537 regole su 8961 (17.2%). La Precision passa da 0.9000 a 0.8947, la Recall da 0.6429 a 0.6071, l'F1 da 0.7500 a 0.7234. Il tempo passa da 45.66 s a 39.24 s (Speedup +14.1%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
