# Benchmark RENUVER — bridges_70_1, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_70_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_70_1.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_3_bridges.csv`
- RFD potate: `rfd_potate_bridges_70_1_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1830 | 1506 | -324 (17.7%) |
| Precision | 0.9600 | 0.9565 | -0.0035 |
| Recall | 0.3429 | 0.3143 | -0.0286 |
| F1-Score | 0.5053 | 0.4731 | -0.0321 |
| Tempo (s) | 13.15 | 10.88 | -17.3% |
| Speedup | — | +17.3% | — |
| Pruning Ratio | — | 17.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 70 | 70 |
| Celle imputate | 25 | 23 |
| Celle corrette | 24 | 22 |

## Lettura del risultato

A soglia 3 il pruning elimina 324 regole su 1830 (17.7%). La Precision passa da 0.9600 a 0.9565, la Recall da 0.3429 a 0.3143, l'F1 da 0.5053 a 0.4731. Il tempo passa da 13.15 s a 10.88 s (Speedup +17.3%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
