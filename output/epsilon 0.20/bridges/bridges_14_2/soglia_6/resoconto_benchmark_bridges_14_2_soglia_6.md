# Benchmark RENUVER — bridges_14_2, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_14_2.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_14_2.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_6_bridges.csv`
- RFD potate: `rfd_potate_bridges_14_2_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5381 | 4957 | -424 (7.9%) |
| Precision | 1.0000 | 1.0000 | +0.0000 |
| Recall | 0.5000 | 0.5000 | +0.0000 |
| F1-Score | 0.6667 | 0.6667 | +0.0000 |
| Tempo (s) | 22.48 | 21.32 | -5.1% |
| Speedup | — | +5.1% | — |
| Pruning Ratio | — | 7.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 14 | 14 |
| Celle imputate | 7 | 7 |
| Celle corrette | 7 | 7 |

## Lettura del risultato

A soglia 6 il pruning elimina 424 regole su 5381 (7.9%). La Precision passa da 1.0000 a 1.0000, la Recall da 0.5000 a 0.5000, l'F1 da 0.6667 a 0.6667. Il tempo passa da 22.48 s a 21.32 s (Speedup +5.1%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
