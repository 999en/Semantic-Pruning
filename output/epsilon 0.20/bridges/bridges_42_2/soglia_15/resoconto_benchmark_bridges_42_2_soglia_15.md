# Benchmark RENUVER — bridges_42_2, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_42_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_42_2.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_15_bridges.csv`
- RFD potate: `rfd_potate_bridges_42_2_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18844 | 13128 | -5716 (30.3%) |
| Precision | 0.8333 | 0.8846 | +0.0513 |
| Recall | 0.4762 | 0.5476 | +0.0714 |
| F1-Score | 0.6061 | 0.6765 | +0.0704 |
| Tempo (s) | 167.01 | 123.39 | -26.1% |
| Speedup | — | +26.1% | — |
| Pruning Ratio | — | 30.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 42 | 42 |
| Celle imputate | 24 | 26 |
| Celle corrette | 20 | 23 |

## Lettura del risultato

A soglia 15 il pruning elimina 5716 regole su 18844 (30.3%). La Precision passa da 0.8333 a 0.8846, la Recall da 0.4762 a 0.5476, l'F1 da 0.6061 a 0.6765. Il tempo passa da 167.01 s a 123.39 s (Speedup +26.1%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
