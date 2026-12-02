# Benchmark RENUVER — bridges_28_2, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_28_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_28_2.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_9_bridges.csv`
- RFD potate: `rfd_potate_bridges_28_2_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 8961 | 7653 | -1308 (14.6%) |
| Precision | 0.9500 | 1.0000 | +0.0500 |
| Recall | 0.6786 | 0.7143 | +0.0357 |
| F1-Score | 0.7917 | 0.8333 | +0.0417 |
| Tempo (s) | 53.12 | 58.55 | +10.2% |
| Speedup | — | -10.2% | — |
| Pruning Ratio | — | 14.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 28 | 28 |
| Celle imputate | 20 | 20 |
| Celle corrette | 19 | 20 |

## Lettura del risultato

A soglia 9 il pruning elimina 1308 regole su 8961 (14.6%). La Precision passa da 0.9500 a 1.0000, la Recall da 0.6786 a 0.7143, l'F1 da 0.7917 a 0.8333. Il tempo passa da 53.12 s a 58.55 s (Speedup -10.2%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
