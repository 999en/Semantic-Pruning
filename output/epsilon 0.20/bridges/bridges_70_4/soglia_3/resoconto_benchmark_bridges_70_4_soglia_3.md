# Benchmark RENUVER — bridges_70_4, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_70_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_70_4.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_3_bridges.csv`
- RFD potate: `rfd_potate_bridges_70_4_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1830 | 1438 | -392 (21.4%) |
| Precision | 1.0000 | 0.9677 | -0.0323 |
| Recall | 0.4429 | 0.4286 | -0.0143 |
| F1-Score | 0.6139 | 0.5941 | -0.0198 |
| Tempo (s) | 12.26 | 9.48 | -22.7% |
| Speedup | — | +22.7% | — |
| Pruning Ratio | — | 21.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 70 | 70 |
| Celle imputate | 31 | 31 |
| Celle corrette | 31 | 30 |

## Lettura del risultato

A soglia 3 il pruning elimina 392 regole su 1830 (21.4%). La Precision passa da 1.0000 a 0.9677, la Recall da 0.4429 a 0.4286, l'F1 da 0.6139 a 0.5941. Il tempo passa da 12.26 s a 9.48 s (Speedup +22.7%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
