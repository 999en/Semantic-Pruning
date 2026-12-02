# Benchmark RENUVER — glass_107_4, soglia X=9

Confronto tra l'insieme RFD originale (Σ) e l'insieme potato (Σ') sullo stesso dataset e con lo stesso JAR. Le celle mancanti sono quelle elencate in `TupleIniziali/glass_107_4.csv`; il valore imputato è confrontato in modo esatto con il valore originale. Una cella con `?` nel file `Populated` non è considerata imputata.

## Impostazione

- Dataset: `glass_107_4.csv`
- Soglia di scoperta: 9
- Tipi degli attributi: `D,D,D,D,D,D,D,D,D,D,D`
- RFD originali: `output_false_9_glass.csv`
- RFD potate: `rfd_potate_glass_107_4_soglia_9.csv`
- Esecuzione: una per Σ e una per Σ', in una copia temporanea

## Confronto

| Metrica | Σ (originale) | Σ' (potato) | Δ |
|---|---:|---:|---:|
| N. regole | 11648 | 5408 | -6240 (53.6%) |
| Precision | 0.6429 | 0.6429 | +0.0000 |
| Recall | 0.1682 | 0.1682 | +0.0000 |
| F1-Score | 0.2667 | 0.2667 | +0.0000 |
| Tempo (s) | 13.95 | 9.82 | -29.6% |
| Speedup | — | +29.6% | — |
| Pruning Ratio | — | 53.6% | — |

## Dettaglio delle celle

| Dettaglio | Σ | Σ' |
|---|---:|---:|
| Celle mancanti | 107 | 107 |
| Celle imputate | 28 | 28 |
| Celle corrette | 18 | 18 |

## Lettura del risultato

A soglia 9 il pruning elimina 6240 regole su 11648 (53.6%). La Precision passa da 0.6429 a 0.6429, la Recall da 0.1682 a 0.1682, l'F1 da 0.2667 a 0.2667. Il tempo passa da 13.95 s a 9.82 s (Speedup +29.6%).

Le due esecuzioni hanno imputato lo stesso numero di celle e hanno ottenuto lo stesso numero di valori corretti.

## Nota sul tempo

Il tempo è il tempo di parete dell'intero processo Java, misurato in una copia temporanea del laboratorio. Ogni esecuzione parte da un processo Java nuovo; non è una misura di microbenchmark.
