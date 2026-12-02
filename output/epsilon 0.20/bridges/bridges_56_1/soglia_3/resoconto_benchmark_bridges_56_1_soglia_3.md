# Benchmark RENUVER — bridges_56_1, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_56_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_56_1.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_3_bridges.csv`
- RFD potate: `rfd_potate_bridges_56_1_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1830 | 1475 | -355 (19.4%) |
| Precision | 0.9630 | 1.0000 | +0.0370 |
| Recall | 0.4643 | 0.4643 | +0.0000 |
| F1-Score | 0.6265 | 0.6341 | +0.0076 |
| Tempo (s) | 10.90 | 9.13 | -16.2% |
| Speedup | — | +16.2% | — |
| Pruning Ratio | — | 19.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 56 | 56 |
| Celle imputate | 27 | 26 |
| Celle corrette | 26 | 26 |

## Lettura del risultato

A soglia 3 il pruning elimina 355 regole su 1830 (19.4%). La Precision passa da 0.9630 a 1.0000, la Recall da 0.4643 a 0.4643, l'F1 da 0.6265 a 0.6341. Il tempo passa da 10.90 s a 9.13 s (Speedup +16.2%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
