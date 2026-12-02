# Benchmark RENUVER — bridges_70_5, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_70_5.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_70_5.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_3_bridges.csv`
- RFD potate: `rfd_potate_bridges_70_5_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1830 | 1577 | -253 (13.8%) |
| Precision | 1.0000 | 1.0000 | +0.0000 |
| Recall | 0.4000 | 0.3857 | -0.0143 |
| F1-Score | 0.5714 | 0.5567 | -0.0147 |
| Tempo (s) | 11.39 | 9.95 | -12.6% |
| Speedup | — | +12.6% | — |
| Pruning Ratio | — | 13.8% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 70 | 70 |
| Celle imputate | 28 | 27 |
| Celle corrette | 28 | 27 |

## Lettura del risultato

A soglia 3 il pruning elimina 253 regole su 1830 (13.8%). La Precision passa da 1.0000 a 1.0000, la Recall da 0.4000 a 0.3857, l'F1 da 0.5714 a 0.5567. Il tempo passa da 11.39 s a 9.95 s (Speedup +12.6%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
