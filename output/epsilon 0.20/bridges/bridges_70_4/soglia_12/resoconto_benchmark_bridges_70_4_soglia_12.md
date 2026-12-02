# Benchmark RENUVER — bridges_70_4, soglia X=12

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_70_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_70_4.csv`
- Soglia di scoperta: 12
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_12_bridges.csv`
- RFD potate: `rfd_potate_bridges_70_4_soglia_12.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 14711 | 11167 | -3544 (24.1%) |
| Precision | 0.8049 | 0.8333 | +0.0285 |
| Recall | 0.4714 | 0.5000 | +0.0286 |
| F1-Score | 0.5946 | 0.6250 | +0.0304 |
| Tempo (s) | 181.03 | 142.76 | -21.1% |
| Speedup | — | +21.1% | — |
| Pruning Ratio | — | 24.1% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 70 | 70 |
| Celle imputate | 41 | 42 |
| Celle corrette | 33 | 35 |

## Lettura del risultato

A soglia 12 il pruning elimina 3544 regole su 14711 (24.1%). La Precision passa da 0.8049 a 0.8333, la Recall da 0.4714 a 0.5000, l'F1 da 0.5946 a 0.6250. Il tempo passa da 181.03 s a 142.76 s (Speedup +21.1%).

Le due esecuzioni differiscono nel numero di celle imputate e/o nel numero di valori corretti: la differenza è riportata nella tabella qui sopra.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
