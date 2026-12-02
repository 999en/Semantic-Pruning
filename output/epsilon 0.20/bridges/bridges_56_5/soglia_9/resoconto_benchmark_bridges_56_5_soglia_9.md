# Benchmark RENUVER — bridges_56_5, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_56_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_56_5.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_9_bridges.csv`
- RFD potate: `rfd_potate_bridges_56_5_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 8961 | 6244 | -2717 (30.3%) |
| Precision | 0.8293 | 0.8250 | -0.0043 |
| Recall | 0.6071 | 0.5893 | -0.0179 |
| F1-Score | 0.7010 | 0.6875 | -0.0135 |
| Tempo (s) | 86.34 | 65.30 | -24.4% |
| Speedup | — | +24.4% | — |
| Pruning Ratio | — | 30.3% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 56 | 56 |
| Celle imputate | 41 | 40 |
| Celle corrette | 34 | 33 |

## Lettura del risultato

A soglia 9 il pruning elimina 2717 regole su 8961 (30.3%). La Precision passa da 0.8293 a 0.8250, la Recall da 0.6071 a 0.5893, l'F1 da 0.7010 a 0.6875. Il tempo passa da 86.34 s a 65.30 s (Speedup +24.4%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
