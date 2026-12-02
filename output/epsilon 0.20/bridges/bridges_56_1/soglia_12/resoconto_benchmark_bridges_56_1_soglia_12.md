# Benchmark RENUVER — bridges_56_1, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_56_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_56_1.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_12_bridges.csv`
- RFD potate: `rfd_potate_bridges_56_1_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 14711 | 9021 | -5690 (38.7%) |
| Precision | 0.8286 | 0.8571 | +0.0286 |
| Recall | 0.5179 | 0.5357 | +0.0179 |
| F1-Score | 0.6374 | 0.6593 | +0.0220 |
| Tempo (s) | 149.91 | 101.37 | -32.4% |
| Speedup | — | +32.4% | — |
| Pruning Ratio | — | 38.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 56 | 56 |
| Celle imputate | 35 | 35 |
| Celle corrette | 29 | 30 |

## Lettura del risultato

A soglia 12 il pruning elimina 5690 regole su 14711 (38.7%). La Precision passa da 0.8286 a 0.8571, la Recall da 0.5179 a 0.5357, l'F1 da 0.6374 a 0.6593. Il tempo passa da 149.91 s a 101.37 s (Speedup +32.4%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
