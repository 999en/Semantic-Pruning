# Benchmark RENUVER — bridges_28_4, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_28_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_28_4.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_9_bridges.csv`
- RFD potate: `rfd_potate_bridges_28_4_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 8961 | 7756 | -1205 (13.4%) |
| Precision | 0.9444 | 0.8333 | -0.1111 |
| Recall | 0.6071 | 0.5357 | -0.0714 |
| F1-Score | 0.7391 | 0.6522 | -0.0870 |
| Tempo (s) | 49.14 | 43.40 | -11.7% |
| Speedup | — | +11.7% | — |
| Pruning Ratio | — | 13.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 28 | 28 |
| Celle imputate | 18 | 18 |
| Celle corrette | 17 | 15 |

## Lettura del risultato

A soglia 9 il pruning elimina 1205 regole su 8961 (13.4%). La Precision passa da 0.9444 a 0.8333, la Recall da 0.6071 a 0.5357, l'F1 da 0.7391 a 0.6522. Il tempo passa da 49.14 s a 43.40 s (Speedup +11.7%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
