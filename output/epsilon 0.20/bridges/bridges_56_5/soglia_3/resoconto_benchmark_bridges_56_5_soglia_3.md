# Benchmark RENUVER — bridges_56_5, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_56_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_56_5.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_3_bridges.csv`
- RFD potate: `rfd_potate_bridges_56_5_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1830 | 1483 | -347 (19.0%) |
| Precision | 0.9412 | 0.9394 | -0.0018 |
| Recall | 0.5714 | 0.5536 | -0.0179 |
| F1-Score | 0.7111 | 0.6966 | -0.0145 |
| Tempo (s) | 13.44 | 11.49 | -14.5% |
| Speedup | — | +14.5% | — |
| Pruning Ratio | — | 19.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 56 | 56 |
| Celle imputate | 34 | 33 |
| Celle corrette | 32 | 31 |

## Lettura del risultato

A soglia 3 il pruning elimina 347 regole su 1830 (19.0%). La Precision passa da 0.9412 a 0.9394, la Recall da 0.5714 a 0.5536, l'F1 da 0.7111 a 0.6966. Il tempo passa da 13.44 s a 11.49 s (Speedup +14.5%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
