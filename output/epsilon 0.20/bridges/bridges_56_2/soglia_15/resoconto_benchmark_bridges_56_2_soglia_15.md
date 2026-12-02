# Benchmark RENUVER — bridges_56_2, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_56_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_56_2.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_15_bridges.csv`
- RFD potate: `rfd_potate_bridges_56_2_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18844 | 12385 | -6459 (34.3%) |
| Precision | 0.9730 | 0.9722 | -0.0008 |
| Recall | 0.6429 | 0.6250 | -0.0179 |
| F1-Score | 0.7742 | 0.7609 | -0.0133 |
| Tempo (s) | 191.88 | 135.27 | -29.5% |
| Speedup | — | +29.5% | — |
| Pruning Ratio | — | 34.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 56 | 56 |
| Celle imputate | 37 | 36 |
| Celle corrette | 36 | 35 |

## Lettura del risultato

A soglia 15 il pruning elimina 6459 regole su 18844 (34.3%). La Precision passa da 0.9730 a 0.9722, la Recall da 0.6429 a 0.6250, l'F1 da 0.7742 a 0.7609. Il tempo passa da 191.88 s a 135.27 s (Speedup +29.5%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
