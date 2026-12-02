# Benchmark RENUVER — bridges_14_4, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_14_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_14_4.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_15_bridges.csv`
- RFD potate: `rfd_potate_bridges_14_4_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18844 | 15968 | -2876 (15.3%) |
| Precision | 0.8889 | 0.9000 | +0.0111 |
| Recall | 0.5714 | 0.6429 | +0.0714 |
| F1-Score | 0.6957 | 0.7500 | +0.0543 |
| Tempo (s) | 130.64 | 114.89 | -12.1% |
| Speedup | — | +12.1% | — |
| Pruning Ratio | — | 15.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 14 | 14 |
| Celle imputate | 9 | 10 |
| Celle corrette | 8 | 9 |

## Lettura del risultato

A soglia 15 il pruning elimina 2876 regole su 18844 (15.3%). La Precision passa da 0.8889 a 0.9000, la Recall da 0.5714 a 0.6429, l'F1 da 0.6957 a 0.7500. Il tempo passa da 130.64 s a 114.89 s (Speedup +12.1%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
