# Benchmark RENUVER — bridges_42_5, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_42_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_42_5.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_6_bridges.csv`
- RFD potate: `rfd_potate_bridges_42_5_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5381 | 4603 | -778 (14.5%) |
| Precision | 0.9545 | 0.9500 | -0.0045 |
| Recall | 0.5000 | 0.4524 | -0.0476 |
| F1-Score | 0.6562 | 0.6129 | -0.0433 |
| Tempo (s) | 32.08 | 27.54 | -14.1% |
| Speedup | — | +14.1% | — |
| Pruning Ratio | — | 14.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 42 | 42 |
| Celle imputate | 22 | 20 |
| Celle corrette | 21 | 19 |

## Lettura del risultato

A soglia 6 il pruning elimina 778 regole su 5381 (14.5%). La Precision passa da 0.9545 a 0.9500, la Recall da 0.5000 a 0.4524, l'F1 da 0.6562 a 0.6129. Il tempo passa da 32.08 s a 27.54 s (Speedup +14.1%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
