# Benchmark RENUVER — glass_22_1, soglia X=15

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_22_1.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_22_1.csv`
- Soglia di scoperta: 15
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_15_glass.csv`
- RFD potate: `rfd_potate_glass_22_1_soglia_15.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 27445 | 21305 | -6140 (22.4%) |
| Precision | 1.0000 | 1.0000 | +0.0000 |
| Recall | 0.2727 | 0.2727 | +0.0000 |
| F1-Score | 0.4286 | 0.4286 | +0.0000 |
| Tempo (s) | 15.29 | 13.04 | -14.7% |
| Speedup | — | +14.7% | — |
| Pruning Ratio | — | 22.4% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 22 | 22 |
| Celle imputate | 6 | 6 |
| Celle corrette | 6 | 6 |

## Lettura del risultato

A soglia 15 il pruning elimina 6140 regole su 27445 (22.4%). La Precision passa da 1.0000 a 1.0000, la Recall da 0.2727 a 0.2727, l'F1 da 0.4286 a 0.4286. Il tempo passa da 15.29 s a 13.04 s (Speedup +14.7%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
