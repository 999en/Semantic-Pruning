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
| N. regole | 8961 | 7400 | -1561 (17.4%) |
| Precision | 0.9000 | 0.8889 | -0.0111 |
| Recall | 0.6429 | 0.5714 | -0.0714 |
| F1-Score | 0.7500 | 0.6957 | -0.0543 |
| Tempo (s) | 79.69 | 80.09 | +0.5% |
| Speedup | — | -0.5% | — |
| Pruning Ratio | — | 17.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 28 | 28 |
| Celle imputate | 20 | 18 |
| Celle corrette | 18 | 16 |

## Lettura del risultato

A soglia 9 il pruning elimina 1561 regole su 8961 (17.4%). La Precision passa da 0.9000 a 0.8889, la Recall da 0.6429 a 0.5714, l'F1 da 0.7500 a 0.6957. Il tempo passa da 79.69 s a 80.09 s (Speedup -0.5%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
