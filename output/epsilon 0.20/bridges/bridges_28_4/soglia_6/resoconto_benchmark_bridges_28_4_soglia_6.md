# Benchmark RENUVER — bridges_28_4, soglia X=6

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/bridges_28_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `bridges_28_4.csv`
- Soglia di scoperta: 6
- Tipi degli attributi: `D,C,D,D,D,D,D,B,B,D,D,D,D`
- RFD originali: `output_false_6_bridges.csv`
- RFD potate: `rfd_potate_bridges_28_4_soglia_6.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 5381 | 4633 | -748 (13.9%) |
| Precision | 0.9231 | 0.9231 | +0.0000 |
| Recall | 0.4286 | 0.4286 | +0.0000 |
| F1-Score | 0.5854 | 0.5854 | +0.0000 |
| Tempo (s) | 26.14 | 22.07 | -15.6% |
| Speedup | — | +15.6% | — |
| Pruning Ratio | — | 13.9% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 28 | 28 |
| Celle imputate | 13 | 13 |
| Celle corrette | 12 | 12 |

## Lettura del risultato

A soglia 6 il pruning elimina 748 regole su 5381 (13.9%). La Precision passa da 0.9231 a 0.9231, la Recall da 0.4286 a 0.4286, l'F1 da 0.5854 a 0.5854. Il tempo passa da 26.14 s a 22.07 s (Speedup +15.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
