# Benchmark RENUVER — bridges_42_1, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_42_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_42_1.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_15_bridges.csv`
- RFD potate: `rfd_potate_bridges_42_1_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 18844 | 12921 | -5923 (31.4%) |
| Precision | 0.8750 | 0.8800 | +0.0050 |
| Recall | 0.5000 | 0.5238 | +0.0238 |
| F1-Score | 0.6364 | 0.6567 | +0.0204 |
| Tempo (s) | 136.88 | 87.23 | -36.3% |
| Speedup | — | +36.3% | — |
| Pruning Ratio | — | 31.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 42 | 42 |
| Celle imputate | 24 | 25 |
| Celle corrette | 21 | 22 |

## Lettura del risultato

A soglia 15 il pruning elimina 5923 regole su 18844 (31.4%). La Precision passa da 0.8750 a 0.8800, la Recall da 0.5000 a 0.5238, l'F1 da 0.6364 a 0.6567. Il tempo passa da 136.88 s a 87.23 s (Speedup +36.3%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
