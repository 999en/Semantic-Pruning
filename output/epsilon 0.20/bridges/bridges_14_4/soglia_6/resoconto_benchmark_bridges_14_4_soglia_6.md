# Benchmark RENUVER — bridges_14_4, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_14_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_14_4.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_6_bridges.csv`
- RFD potate: `rfd_potate_bridges_14_4_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5381 | 4795 | -586 (10.9%) |
| Precision | 0.8750 | 0.8750 | +0.0000 |
| Recall | 0.5000 | 0.5000 | +0.0000 |
| F1-Score | 0.6364 | 0.6364 | +0.0000 |
| Tempo (s) | 25.35 | 23.01 | -9.2% |
| Speedup | — | +9.2% | — |
| Pruning Ratio | — | 10.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 14 | 14 |
| Celle imputate | 8 | 8 |
| Celle corrette | 7 | 7 |

## Lettura del risultato

A soglia 6 il pruning elimina 586 regole su 5381 (10.9%). La Precision passa da 0.8750 a 0.8750, la Recall da 0.5000 a 0.5000, l'F1 da 0.6364 a 0.6364. Il tempo passa da 25.35 s a 23.01 s (Speedup +9.2%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
