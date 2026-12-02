# Benchmark RENUVER — bridges_42_1, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_42_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_42_1.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_3_bridges.csv`
- RFD potate: `rfd_potate_bridges_42_1_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1830 | 1538 | -292 (16.0%) |
| Precision | 1.0000 | 1.0000 | +0.0000 |
| Recall | 0.5000 | 0.4524 | -0.0476 |
| F1-Score | 0.6667 | 0.6230 | -0.0437 |
| Tempo (s) | 9.57 | 7.85 | -17.9% |
| Speedup | — | +17.9% | — |
| Pruning Ratio | — | 16.0% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 42 | 42 |
| Celle imputate | 21 | 19 |
| Celle corrette | 21 | 19 |

## Lettura del risultato

A soglia 3 il pruning elimina 292 regole su 1830 (16.0%). La Precision passa da 1.0000 a 1.0000, la Recall da 0.5000 a 0.4524, l'F1 da 0.6667 a 0.6230. Il tempo passa da 9.57 s a 7.85 s (Speedup +17.9%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
