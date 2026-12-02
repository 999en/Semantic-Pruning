# Benchmark RENUVER — glass_22_1, soglia X=3

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_22_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_22_1.csv`
- Soglia di scoperta: 3
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_3_glass.csv`
- RFD potate: `rfd_potate_glass_22_1_soglia_3.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 1511 | 1410 | -101 (6.7%) |
| Precision | 1.0000 | 1.0000 | +0.0000 |
| Recall | 0.2727 | 0.2727 | +0.0000 |
| F1-Score | 0.4286 | 0.4286 | +0.0000 |
| Tempo (s) | 3.39 | 2.96 | -12.5% |
| Speedup | — | +12.5% | — |
| Pruning Ratio | — | 6.7% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 22 | 22 |
| Celle imputate | 6 | 6 |
| Celle corrette | 6 | 6 |

## Lettura del risultato

A soglia 3 il pruning elimina 101 regole su 1511 (6.7%). La Precision passa da 1.0000 a 1.0000, la Recall da 0.2727 a 0.2727, l'F1 da 0.4286 a 0.4286. Il tempo passa da 3.39 s a 2.96 s (Speedup +12.5%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
