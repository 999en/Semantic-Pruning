# Benchmark RENUVER — bridges_56_2, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_56_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_56_2.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_3_bridges.csv`
- RFD potate: `rfd_potate_bridges_56_2_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1830 | 1473 | -357 (19.5%) |
| Precision | 0.9500 | 1.0000 | +0.0500 |
| Recall | 0.3393 | 0.3214 | -0.0179 |
| F1-Score | 0.5000 | 0.4865 | -0.0135 |
| Tempo (s) | 10.10 | 8.34 | -17.5% |
| Speedup | — | +17.5% | — |
| Pruning Ratio | — | 19.5% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 56 | 56 |
| Celle imputate | 20 | 18 |
| Celle corrette | 19 | 18 |

## Lettura del risultato

A soglia 3 il pruning elimina 357 regole su 1830 (19.5%). La Precision passa da 0.9500 a 1.0000, la Recall da 0.3393 a 0.3214, l'F1 da 0.5000 a 0.4865. Il tempo passa da 10.10 s a 8.34 s (Speedup +17.5%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
